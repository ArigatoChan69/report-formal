#!/usr/bin/env python3
"""Programmatic financial, statistical, and energy engineering calculations for PROJECT ATLAS."""

import json
from pathlib import Path
import pandas as pd
import yaml

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
CLEAN_DIR = DATA_DIR / "cleaned"
PROC_DIR = DATA_DIR / "processed"


def pct_change(old_val: float, new_val: float) -> float:
    return ((new_val - old_val) / old_val) * 100.0


def cagr(start_val: float, end_val: float, years: float) -> float:
    return ((end_val / start_val) ** (1.0 / years) - 1.0) * 100.0


def calculate_all() -> None:
    cfg = yaml.safe_load((BASE_DIR / "config.yaml").read_text(encoding="utf-8"))
    PROC_DIR.mkdir(parents=True, exist_ok=True)

    fx = float(cfg["currency"]["usd_to_myr"])
    pricing = pd.read_csv(DATA_DIR / "pricing.csv", keep_default_na=False)
    energy_series = pd.read_csv(CLEAN_DIR / "energy_series.csv")

    # 1. Workload Cost Scenarios (USD and MYR, uncached vs cached)
    selected_models = [
        "claude-opus-5-6", "claude-sonnet-5-6", "claude-haiku-5-5",
        "gpt-6.3-astra", "gpt-5-2025-08-07", "o4-mini-2025-04-16",
        "gemini-3-pro", "gemini-3-flash",
        "deepseek-v4-pro-0813", "deepseek-v4.1-flash",
        "qwen3.8-max", "mistral-large-3", "grok-4.6", "llama-4-maverick-17b-128e",
    ]
    sub_p = pricing[pricing["model_id"].isin(selected_models)].copy()
    scenario_rows = []
    for sc_key, sc in cfg["workloads"].items():
        in_tok = sc["monthly_input_tokens"]
        out_tok = sc["monthly_output_tokens"]
        cache_ratio = sc["cache_hit_ratio"]
        for _, m in sub_p.iterrows():
            in_price = float(m["input_usd_1m"])
            out_price = float(m["output_usd_1m"])
            try:
                cache_price = float(m["cached_input_usd_1m"])
            except ValueError:
                cache_price = in_price

            uncached_in_cost = (in_tok / 1e6) * in_price
            out_cost = (out_tok / 1e6) * out_price
            total_usd_no_cache = uncached_in_cost + out_cost

            cached_in_cost = ((in_tok * (1.0 - cache_ratio)) / 1e6) * in_price + ((in_tok * cache_ratio) / 1e6) * cache_price
            total_usd_cached = cached_in_cost + out_cost

            scenario_rows.append({
                "scenario_key": sc_key,
                "scenario_label": sc["label"],
                "monthly_input_tokens": in_tok,
                "monthly_output_tokens": out_tok,
                "cache_hit_ratio": cache_ratio,
                "model_id": m["model_id"],
                "model_name": m["model_name"],
                "developer": m["developer"],
                "monthly_usd_standard": round(total_usd_no_cache, 2),
                "monthly_myr_standard": round(total_usd_no_cache * fx, 2),
                "monthly_usd_cached": round(total_usd_cached, 2),
                "monthly_myr_cached": round(total_usd_cached * fx, 2),
                "annual_usd_standard": round(total_usd_no_cache * 12, 2),
                "annual_myr_standard": round(total_usd_no_cache * 12 * fx, 2),
            })
    pd.DataFrame(scenario_rows).to_csv(PROC_DIR / "workload_scenarios.csv", index=False)

    # 2. Historical API Price Decline Metrics
    gpt4_2023_in = 30.00
    gpt4o_2024_in = 2.50
    gpt5_2025_in = 1.25
    deepseek_flash_in = 0.20
    price_metrics = {
        "gpt4_to_gpt4o_input_pct_change": round(pct_change(gpt4_2023_in, gpt4o_2024_in), 2),
        "gpt4_to_gpt5_input_pct_change": round(pct_change(gpt4_2023_in, gpt5_2025_in), 2),
        "gpt4_to_deepseek_flash_input_pct_change": round(pct_change(gpt4_2023_in, deepseek_flash_in), 2),
        "iea_dc_2024_to_2030_pct_change": round(pct_change(415.0, 945.0), 2),
        "iea_dc_2024_to_2030_cagr_pct": round(cagr(415.0, 945.0, 6.0), 2),
        "usd_to_myr_rate": fx,
        "usd_to_myr_date": cfg["currency"]["exchange_rate_date"],
    }

    # 3. Hypothetical 50 MW IT-Load AI Data Centre Engineering Sensitivity Matrix
    em = cfg["energy_model"]
    it_rated_mw = float(em["hypothetical_it_power_mw"])
    hours = int(em["annual_hours"])
    carbon_kg_mwh = float(em["grid_carbon_intensity_kg_per_mwh"])

    energy_rows = []
    for util in em["utilisation_sensitivity"]:
        avg_it_mw = it_rated_mw * util
        for pue in em["pue_sensitivity"]:
            avg_fac_mw = avg_it_mw * pue
            annual_mwh = avg_fac_mw * hours
            annual_gwh = annual_mwh / 1000.0
            co2_kt = (annual_mwh * carbon_kg_mwh) / 1e6  # kilotonnes CO2e
            energy_rows.append({
                "rated_it_mw": it_rated_mw,
                "utilisation_factor": util,
                "avg_it_power_mw": round(avg_it_mw, 2),
                "pue": pue,
                "avg_facility_power_mw": round(avg_fac_mw, 2),
                "annual_energy_mwh": round(annual_mwh, 1),
                "annual_energy_gwh": round(annual_gwh, 2),
                "est_co2_kilotonnes": round(co2_kt, 1),
                "assumption_flag": "Hypothetical engineering model",
            })
    pd.DataFrame(energy_rows).to_csv(PROC_DIR / "datacentre_energy_sensitivity.csv", index=False)

    # 4. Future Scenarios 2026-2030 (Explicitly marked as illustrative scenario forecasts)
    scenarios_2030 = [
        # year, conservative_twh, moderate_twh, accelerated_twh, cons_swe_live, mod_swe_live, acc_swe_live
        (2026, 555, 555, 555, 52, 52, 52),
        (2027, 610, 640, 710, 58, 64, 72),
        (2028, 665, 735, 895, 64, 74, 84),
        (2029, 720, 835, 1110, 69, 82, 91),
        (2030, 780, 945, 1360, 74, 88, 95),
    ]
    pd.DataFrame(
        scenarios_2030,
        columns=["year", "conservative_dc_twh", "moderate_dc_twh", "accelerated_dc_twh",
                 "conservative_agent_idx", "moderate_agent_idx", "accelerated_agent_idx"],
    ).to_csv(PROC_DIR / "future_scenarios_2030.csv", index=False)

    (PROC_DIR / "calculated_metrics.json").write_text(json.dumps(price_metrics, indent=2), encoding="utf-8")
    print(f"[calculate_metrics] Computed {len(scenario_rows)} workload cost rows, "
          f"{len(energy_rows)} energy sensitivity rows, IEA 2024-2030 CAGR = {price_metrics['iea_dc_2024_to_2030_cagr_pct']}%.")


if __name__ == "__main__":
    calculate_all()

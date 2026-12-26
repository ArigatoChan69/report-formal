#!/usr/bin/env python3
"""Clean raw datasets and publish standardised CSVs to data/cleaned/ and data/."""

from pathlib import Path
import pandas as pd
import yaml

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
CLEAN_DIR = BASE_DIR / "data" / "cleaned"
DATA_DIR = BASE_DIR / "data"


def load_config() -> dict:
    return yaml.safe_load((BASE_DIR / "config.yaml").read_text(encoding="utf-8"))


def clean_all() -> None:
    cfg = load_config()
    fx = float(cfg["currency"]["usd_to_myr"])
    CLEAN_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Models
    models = pd.read_csv(RAW_DIR / "models_raw.csv", keep_default_na=False)
    models = models.sort_values(["release_date", "developer", "model_name"]).reset_index(drop=True)
    models.to_csv(CLEAN_DIR / "models.csv", index=False)
    models.to_csv(DATA_DIR / "models.csv", index=False)

    # 2. Benchmarks
    benches = pd.read_csv(RAW_DIR / "benchmarks_raw.csv", keep_default_na=False)
    benches["score"] = pd.to_numeric(benches["score"], errors="coerce")
    benches = benches.sort_values(["category", "benchmark", "score"], ascending=[True, True, False]).reset_index(drop=True)
    benches.to_csv(CLEAN_DIR / "benchmarks.csv", index=False)
    benches.to_csv(DATA_DIR / "benchmarks.csv", index=False)

    # 3. Pricing (add MYR columns + blended 3:1 input:output reference price)
    pricing = pd.read_csv(RAW_DIR / "pricing_raw.csv", keep_default_na=False)
    pricing["input_usd_1m"] = pd.to_numeric(pricing["input_usd_1m"])
    pricing["output_usd_1m"] = pd.to_numeric(pricing["output_usd_1m"])
    pricing["blended_usd_1m"] = (0.75 * pricing["input_usd_1m"] + 0.25 * pricing["output_usd_1m"]).round(4)
    pricing["input_myr_1m"] = (pricing["input_usd_1m"] * fx).round(4)
    pricing["output_myr_1m"] = (pricing["output_usd_1m"] * fx).round(4)
    pricing["blended_myr_1m"] = (pricing["blended_usd_1m"] * fx).round(4)
    pricing.to_csv(CLEAN_DIR / "pricing.csv", index=False)
    pricing.to_csv(DATA_DIR / "pricing.csv", index=False)

    # 4. Historical progress
    hist = pd.read_csv(RAW_DIR / "historical_progress_raw.csv", keep_default_na=False)
    hist.to_csv(CLEAN_DIR / "historical_progress.csv", index=False)
    hist.to_csv(DATA_DIR / "historical_progress.csv", index=False)

    # 5. Hardware (compute FP8 TFLOPS per Watt where both disclosed)
    hw = pd.read_csv(RAW_DIR / "hardware_raw.csv", keep_default_na=False)
    eff = []
    for _, r in hw.iterrows():
        try:
            fp8 = float(r["fp8_tflops_dense"])
            tdp = float(r["tdp_watts"])
            eff.append(round(fp8 / tdp, 2))
        except (ValueError, ZeroDivisionError):
            eff.append("N/D")
    hw["fp8_tflops_per_watt"] = eff
    hw.to_csv(CLEAN_DIR / "hardware.csv", index=False)
    hw.to_csv(DATA_DIR / "hardware.csv", index=False)

    # 6. Copy auxiliary cleaned series
    for name in ["energy_series_raw.csv", "industry_adoption_raw.csv", "regional_metrics_raw.csv"]:
        df = pd.read_csv(RAW_DIR / name, keep_default_na=False)
        out_name = name.replace("_raw", "")
        df.to_csv(CLEAN_DIR / out_name, index=False)

    print(f"[clean_data] Cleaned {len(models)} models, {len(benches)} benchmarks, "
          f"{len(pricing)} pricing rows (FX={fx} MYR/USD), {len(hw)} hardware rows.")


if __name__ == "__main__":
    clean_all()

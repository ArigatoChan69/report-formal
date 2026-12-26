#!/usr/bin/env python3
"""Analyse benchmark leaderboards, protocol separation, and transparent composite index."""

import json
from pathlib import Path
import numpy as np
import pandas as pd
import yaml

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
PROC_DIR = DATA_DIR / "processed"


def load_config() -> dict:
    return yaml.safe_load((BASE_DIR / "config.yaml").read_text(encoding="utf-8"))


def analyse() -> None:
    cfg = load_config()
    PROC_DIR.mkdir(parents=True, exist_ok=True)

    benches = pd.read_csv(DATA_DIR / "benchmarks.csv")
    pricing = pd.read_csv(DATA_DIR / "pricing.csv")
    models = pd.read_csv(DATA_DIR / "models.csv")

    # 1. Category-specific leaderboards (strictly separated by benchmark + version)
    summary_rows = []
    for (cat, bname, ver), grp in benches.groupby(["category", "benchmark", "version"]):
        grp_s = grp.sort_values("score", ascending=False)
        top = grp_s.iloc[0]
        summary_rows.append({
            "category": cat,
            "benchmark": bname,
            "version": ver,
            "models_evaluated": len(grp_s),
            "leader_model": top["model_name"],
            "leader_score": top["score"],
            "metric": top["metric"],
            "median_score": round(float(grp_s["score"].median()), 2),
            "min_score": float(grp_s["score"].min()),
        })
    pd.DataFrame(summary_rows).to_csv(PROC_DIR / "benchmark_summary.csv", index=False)

    # 2. Cost-performance dataset (Artificial Analysis Index v5.1 paired with current API pricing)
    aa = benches[benches["benchmark"] == "Artificial Analysis Index"][["model_id", "model_name", "score"]].rename(
        columns={"score": "aa_index"}
    )
    cp = pd.merge(aa, pricing, on="model_id", suffixes=("", "_p"))
    cp["value_score_per_usd"] = (cp["aa_index"] / cp["blended_usd_1m"]).round(2)

    # Identify Pareto frontier (maximise aa_index, minimise blended_usd_1m)
    cp = cp.sort_values("blended_usd_1m", ascending=True).reset_index(drop=True)
    pareto = []
    max_so_far = -1.0
    for _, row in cp.iterrows():
        if row["aa_index"] > max_so_far:
            pareto.append(True)
            max_so_far = row["aa_index"]
        else:
            pareto.append(False)
    cp["is_pareto_optimal"] = pareto
    cp.to_csv(PROC_DIR / "cost_performance.csv", index=False)

    # 3. Transparent Composite Performance Index (with explicit coverage & sensitivity testing)
    # Use verified comparable categories per model where available; NEVER substitute missing with 0.
    weights = cfg["composite_index_weights"]
    cat_map = {
        "General Reasoning": "general_reasoning",
        "Software Engineering": "software_engineering",
        "Mathematics": "mathematics",
        "Scientific Reasoning": "scientific_reasoning",
        "Multimodal": "multimodal_understanding",
        "Agentic Capabilities": "agentic_capabilities",
        "Long-Context": "long_context",
        "Factual Reliability": "factual_reliability",
    }
    # Normalise within each percentage benchmark (already 0-100) using max score per model per category
    pct_b = benches[benches["metric"].str.contains("%", na=False) & (~benches["version"].str.contains("Tool-Assisted", na=False))].copy()
    pct_b["weight_key"] = pct_b["category"].map(cat_map)
    pct_b = pct_b.dropna(subset=["weight_key"])

    pivot = pct_b.pivot_table(index="model_name", columns="weight_key", values="score", aggfunc="max")
    # Also attach Artificial Analysis Index & LMArena Elo for reference
    aa_map = benches[benches["benchmark"] == "Artificial Analysis Index"].set_index("model_name")["score"].to_dict()
    elo_map = benches[benches["benchmark"] == "LMArena Chatbot Arena"].set_index("model_name")["score"].to_dict()

    comp_rows = []
    alt_weights_equal = {k: 1.0 / len(weights) for k in weights}
    alt_weights_coding = {
        "general_reasoning": 0.15, "software_engineering": 0.35, "mathematics": 0.15,
        "scientific_reasoning": 0.10, "multimodal_understanding": 0.05,
        "agentic_capabilities": 0.10, "long_context": 0.05, "factual_reliability": 0.05,
    }

    for mname, row in pivot.iterrows():
        avail_keys = [k for k in weights if k in row.index and pd.notna(row[k])]
        cov_pct = round(100.0 * sum(weights[k] for k in avail_keys), 1)
        if cov_pct < 30.0:
            # Exclude sparse models from composite ranking to prevent distortion
            continue
        # Weighted mean over AVAILABLE categories only (never imputing 0)
        w_sum = sum(weights[k] for k in avail_keys)
        base_score = sum(row[k] * weights[k] for k in avail_keys) / w_sum
        eq_score = sum(row[k] * alt_weights_equal[k] for k in avail_keys) / sum(alt_weights_equal[k] for k in avail_keys)
        cod_score = sum(row[k] * alt_weights_coding[k] for k in avail_keys) / sum(alt_weights_coding[k] for k in avail_keys)
        rec = {
            "model_name": mname,
            "categories_covered": len(avail_keys),
            "weight_coverage_pct": cov_pct,
            "composite_base_score": round(base_score, 1),
            "composite_equal_weights": round(eq_score, 1),
            "composite_coding_heavy": round(cod_score, 1),
            "aa_intelligence_index": aa_map.get(mname, "N/V"),
            "lmarena_elo": elo_map.get(mname, "N/V"),
        }
        for k in weights:
            rec[k] = round(float(row[k]), 1) if (k in row.index and pd.notna(row[k])) else "N/V"
        comp_rows.append(rec)

    comp_df = pd.DataFrame(comp_rows).sort_values("composite_base_score", ascending=False).reset_index(drop=True)
    comp_df.insert(0, "rank_base", range(1, len(comp_df) + 1))
    comp_df["rank_equal_weights"] = comp_df["composite_equal_weights"].rank(ascending=False, method="min").astype(int)
    comp_df["rank_coding_heavy"] = comp_df["composite_coding_heavy"].rank(ascending=False, method="min").astype(int)
    comp_df.to_csv(PROC_DIR / "composite_index.csv", index=False)

    # Save key stats JSON
    stats = {
        "total_models": len(models),
        "open_weight_models": int((models["open_weight"] == "Yes").sum()),
        "proprietary_models": int((models["open_weight"] == "No").sum()),
        "total_benchmark_obs": len(benches),
        "benchmark_suites": int(benches["benchmark"].nunique()),
        "pareto_models": cp[cp["is_pareto_optimal"]]["model_name"].tolist(),
        "composite_ranked_models": len(comp_df),
    }
    (PROC_DIR / "analysis_summary.json").write_text(json.dumps(stats, indent=2), encoding="utf-8")
    print(f"[analyse_benchmarks] Analysed {len(benches)} observations across {stats['benchmark_suites']} suites; "
          f"Pareto models: {', '.join(stats['pareto_models'])}")


if __name__ == "__main__":
    analyse()

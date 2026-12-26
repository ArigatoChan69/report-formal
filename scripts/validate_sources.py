#!/usr/bin/env python3
"""Validate source integrity, date bounds, uniqueness, and cross-file references."""

import json
import sys
from datetime import date
from pathlib import Path

import pandas as pd
import yaml

BASE_DIR = Path(__file__).resolve().parent.parent
RESEARCH_DIR = BASE_DIR / "research"
RAW_DIR = BASE_DIR / "data" / "raw"
LOGS_DIR = BASE_DIR / "logs"


def load_config() -> dict:
    return yaml.safe_load((BASE_DIR / "config.yaml").read_text(encoding="utf-8"))


def validate_all() -> dict:
    cfg = load_config()
    cutoff = date.fromisoformat(cfg["project"]["cutoff_date"])
    issues = []

    sources = pd.read_csv(RESEARCH_DIR / "sources.csv")
    if sources["source_id"].duplicated().any():
        issues.append("Duplicate source_id detected in research/sources.csv")
    if len(sources) < 40:
        issues.append(f"Source count {len(sources)} is below target minimum of 40")

    valid_sids = set(sources["source_id"])

    # Check publication dates <= cutoff
    for _, row in sources.iterrows():
        try:
            d = date.fromisoformat(str(row["publication_date"]))
            if d > cutoff:
                issues.append(f"Future publication date in {row['source_id']}: {d}")
        except ValueError:
            issues.append(f"Invalid date format in {row['source_id']}: {row['publication_date']}")
        if not str(row["url"]).startswith("http"):
            issues.append(f"Invalid URL in {row['source_id']}: {row['url']}")

    # Validate raw data files
    datasets = {
        "models_raw.csv": ("model_id", "release_date"),
        "benchmarks_raw.csv": ("obs_id", "eval_date"),
        "pricing_raw.csv": ("model_id", "effective_date"),
        "hardware_raw.csv": ("accelerator", None),
        "historical_progress_raw.csv": ("year", None),
    }
    stats = {"sources_count": len(sources)}
    for fname, (id_col, date_col) in datasets.items():
        df = pd.read_csv(RAW_DIR / fname)
        stats[fname] = len(df)
        if df[id_col].duplicated().any():
            issues.append(f"Duplicate {id_col} in {fname}")
        if "source_id" in df.columns:
            missing_sids = set(df["source_id"]) - valid_sids
            if missing_sids:
                issues.append(f"Unresolved source_ids in {fname}: {sorted(missing_sids)}")
        if date_col and date_col in df.columns:
            for val in df[date_col]:
                try:
                    d = date.fromisoformat(str(val))
                    if d > cutoff:
                        issues.append(f"Future date in {fname}: {d}")
                except ValueError:
                    issues.append(f"Invalid date in {fname}: {val}")

    # Validate pricing non-negativity
    pricing = pd.read_csv(RAW_DIR / "pricing_raw.csv")
    if (pricing["input_usd_1m"] < 0).any() or (pricing["output_usd_1m"] < 0).any():
        issues.append("Negative token price detected in pricing_raw.csv")

    # Validate benchmark score ranges
    benches = pd.read_csv(RAW_DIR / "benchmarks_raw.csv")
    pct_rows = benches[benches["metric"].str.contains("%", na=False)]
    if ((pct_rows["score"] < 0) | (pct_rows["score"] > 100)).any():
        issues.append("Percentage benchmark score out of [0, 100] range")

    report = {
        "status": "PASS" if not issues else "FAIL",
        "cutoff_date": str(cutoff),
        "stats": stats,
        "issues_count": len(issues),
        "issues": issues,
    }
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    (LOGS_DIR / "source_validation.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"[validate_sources] Status: {report['status']} | Sources: {len(sources)} | Issues: {len(issues)}")
    for iss in issues:
        print(f"  - {iss}")
    return report


def main() -> None:
    rep = validate_all()
    if rep["status"] != "PASS":
        sys.exit(1)


if __name__ == "__main__":
    main()

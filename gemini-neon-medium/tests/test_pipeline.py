"""Automated pytest validation suite for PROJECT ATLAS."""

import json
from pathlib import Path
import openpyxl
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
PROC_DIR = DATA_DIR / "processed"
RESEARCH_DIR = BASE_DIR / "research"
OUTPUT_DIR = BASE_DIR / "output"
LOGS_DIR = BASE_DIR / "logs"


def test_source_register_integrity():
    df = pd.read_csv(RESEARCH_DIR / "sources.csv")
    assert len(df) >= 40
    assert not df["source_id"].duplicated().any()
    assert (df["url"].str.startswith("http")).all()


def test_model_and_benchmark_datasets():
    models = pd.read_csv(DATA_DIR / "models.csv")
    benches = pd.read_csv(DATA_DIR / "benchmarks.csv")
    pricing = pd.read_csv(DATA_DIR / "pricing.csv")
    assert len(models) >= 30
    assert not models["model_id"].duplicated().any()
    assert len(benches) >= 50
    assert (pricing["input_usd_1m"] >= 0).all()
    assert (pricing["output_usd_1m"] >= 0).all()


def test_energy_and_financial_calculations():
    metrics = json.loads((PROC_DIR / "calculated_metrics.json").read_text(encoding="utf-8"))
    assert abs(metrics["iea_dc_2024_to_2030_cagr_pct"] - 14.70) < 0.1
    assert metrics["usd_to_myr_rate"] == 4.1515
    energy = pd.read_csv(PROC_DIR / "datacentre_energy_sensitivity.csv")
    base = energy[(energy["utilisation_factor"] == 0.75) & (energy["pue"] == 1.25)].iloc[0]
    assert round(base["annual_energy_mwh"]) == 410625


def test_all_deliverables_exist_and_nonempty():
    expected = [
        "AI_Research_Report.pdf",
        "AI_Research_Report.odt",
        "AI_Research_Report.docx",
        "AI_Benchmark_Database.ods",
        "AI_Benchmark_Database.xlsx",
        "AI_Benchmark_Database.csv",
        "Research_Sources.csv",
        "Quality_Assurance_Report.md",
        "PROJECT_ATLAS_Source_Code.zip",
        "Report_Preview.pdf",
        "SHA256SUMS.txt",
    ]
    for fname in expected:
        p = OUTPUT_DIR / fname
        assert p.exists(), f"Missing deliverable: {fname}"
        assert p.stat().st_size > 500, f"Deliverable unexpectedly small: {fname}"


def test_workbook_has_18_sheets_and_zero_formula_errors():
    wb = openpyxl.load_workbook(str(OUTPUT_DIR / "AI_Benchmark_Database.xlsx"), data_only=True)
    assert len(wb.sheetnames) == 18
    excel_errs = ("#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A", "Err:")
    for name in wb.sheetnames:
        ws = wb[name]
        for row in ws.iter_rows(values_only=True):
            for val in row:
                if isinstance(val, str):
                    assert not any(val.startswith(e) for e in excel_errs), f"Formula error in {name}: {val}"
    wb.close()

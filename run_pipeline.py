#!/usr/bin/env python3
"""
PROJECT ATLAS — Master Reproducible Pipeline Runner.

Supported execution modes:
  python3 run_pipeline.py --all
  python3 run_pipeline.py --all --offline
  python3 run_pipeline.py --research
  python3 run_pipeline.py --validate-data
  python3 run_pipeline.py --charts
  python3 run_pipeline.py --report
  python3 run_pipeline.py --workbook
  python3 run_pipeline.py --export
  python3 run_pipeline.py --qa
"""

import argparse
import subprocess
import sys
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SCRIPTS_DIR = BASE_DIR / "scripts"


def run_step(script_name: str, extra_args: list[str] | None = None) -> None:
    cmd = [sys.executable, str(SCRIPTS_DIR / script_name)] + (extra_args or [])
    print(f"\n=== Running {script_name} {' '.join(extra_args or [])} ===")
    res = subprocess.run(cmd, cwd=str(BASE_DIR))
    if res.returncode != 0:
        raise SystemExit(f"Step failed: {script_name} (exit {res.returncode})")


def main() -> None:
    parser = argparse.ArgumentParser(description="PROJECT ATLAS Reproducible Build Pipeline")
    parser.add_argument("--all", action="store_true", help="Run the complete pipeline end-to-end")
    parser.add_argument("--offline", action="store_true", help="Use verified local research snapshot")
    parser.add_argument("--research", action="store_true", help="Build research snapshot & raw CSVs")
    parser.add_argument("--validate-data", action="store_true", help="Validate sources, clean data, compute metrics")
    parser.add_argument("--charts", action="store_true", help="Generate charts, diagrams, cover & tables")
    parser.add_argument("--report", action="store_true", help="Build native ODT report")
    parser.add_argument("--workbook", action="store_true", help="Build 18-worksheet Excel workbook")
    parser.add_argument("--export", action="store_true", help="Export PDF/DOCX/ODS/CSV/ZIP via LibreOffice")
    parser.add_argument("--qa", action="store_true", help="Run PDF inspection, QA report & checksums")
    args = parser.parse_args()

    t0 = time.time()
    do_all = args.all or not any([
        args.research, args.validate_data, args.charts,
        args.report, args.workbook, args.export, args.qa,
    ])

    if do_all or args.research:
        run_step("environment_check.py")
        run_step("research_collection.py", ["--offline"] if args.offline else [])
    if do_all or args.validate_data:
        run_step("validate_sources.py")
        run_step("clean_data.py")
        run_step("analyse_benchmarks.py")
        run_step("calculate_metrics.py")
    if do_all or args.charts:
        run_step("generate_charts.py")
        run_step("generate_tables.py")
    if do_all or args.report:
        run_step("generate_report.py")
    if do_all or args.workbook:
        run_step("generate_workbook.py")
    if do_all or args.export:
        run_step("export_documents.py")
    if do_all or args.qa:
        run_step("inspect_pdf.py")
        run_step("quality_assurance.py")
        # Refresh ZIP and SHA256SUMS so Quality_Assurance_Report.md is included
        run_step("export_documents.py")

    elapsed = time.time() - t0
    print(f"\n[run_pipeline] Completed cleanly in {elapsed:.1f}s.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
PROJECT ATLAS — LibreOffice Headless Export, Recalculation & Packaging Pipeline.

Uses an isolated LibreOffice user profile to export:
  - AI_Research_Report.pdf
  - AI_Research_Report.docx (verified by reopening through LibreOffice)
  - AI_Benchmark_Database.ods & recalculated AI_Benchmark_Database.xlsx
  - AI_Benchmark_Database.csv & Research_Sources.csv
  - Report_Preview.pdf (representative pages)
  - PROJECT_ATLAS_Source_Code.zip
  - SHA256SUMS.txt
"""

import hashlib
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path
from pypdf import PdfReader, PdfWriter

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"
DATA_DIR = BASE_DIR / "data"
RESEARCH_DIR = BASE_DIR / "research"
LOGS_DIR = BASE_DIR / "logs"
PROFILE_DIR = LOGS_DIR / "lo_profile"


def run_soffice(args: list[str], timeout: int = 180) -> None:
    PROFILE_DIR.mkdir(parents=True, exist_ok=True)
    profile_uri = PROFILE_DIR.resolve().as_uri()
    cmd = ["soffice", f"-env:UserInstallation={profile_uri}", "--headless", "--norestore"] + args
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    if res.returncode != 0:
        raise RuntimeError(f"soffice failed ({res.returncode}): {res.stderr or res.stdout}")


def export_all() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    odt_path = OUTPUT_DIR / "AI_Research_Report.odt"
    xlsx_path = OUTPUT_DIR / "AI_Benchmark_Database.xlsx"

    if not odt_path.exists():
        raise FileNotFoundError(f"Missing {odt_path}; run generate_report.py first.")
    if not xlsx_path.exists():
        raise FileNotFoundError(f"Missing {xlsx_path}; run generate_workbook.py first.")

    # 1. Export ODT -> PDF & DOCX
    print("[export_documents] Exporting AI_Research_Report.odt -> PDF...")
    run_soffice(["--convert-to", "pdf:writer_pdf_Export", "--outdir", str(OUTPUT_DIR), str(odt_path)])

    print("[export_documents] Exporting AI_Research_Report.odt -> DOCX...")
    run_soffice(["--convert-to", "docx", "--outdir", str(OUTPUT_DIR), str(odt_path)])

    # Verify exported DOCX can be reopened cleanly by LibreOffice
    verify_dir = LOGS_DIR / "verify_exports"
    verify_dir.mkdir(parents=True, exist_ok=True)
    docx_path = OUTPUT_DIR / "AI_Research_Report.docx"
    run_soffice(["--convert-to", "txt:Text", "--outdir", str(verify_dir), str(docx_path)])
    if not (verify_dir / "AI_Research_Report.txt").exists():
        raise RuntimeError("Exported DOCX failed LibreOffice reopen verification.")

    # 2. Convert/recalculate XLSX -> ODS via LibreOffice Calc if available; else retain native ODFPy ODS
    ods_path = OUTPUT_DIR / "AI_Benchmark_Database.ods"
    try:
        print("[export_documents] Attempting LibreOffice Calc recalculation (XLSX -> ODS)...")
        run_soffice(["--convert-to", "ods", "--outdir", str(OUTPUT_DIR), str(xlsx_path)])
        recalc_dir = verify_dir / "recalc"
        recalc_dir.mkdir(parents=True, exist_ok=True)
        run_soffice(["--convert-to", "xlsx", "--outdir", str(recalc_dir), str(ods_path)])
        recalc_xlsx = recalc_dir / "AI_Benchmark_Database.xlsx"
        if recalc_xlsx.exists() and recalc_xlsx.stat().st_size > 10000:
            shutil.copy2(recalc_xlsx, xlsx_path)
    except Exception as exc:
        print(f"[export_documents] LibreOffice Calc unavailable ({exc}); retaining native ODFPy ODS fallback: {ods_path.name}")
        if not ods_path.exists():
            raise RuntimeError("Neither LibreOffice Calc nor native ODS fallback produced AI_Benchmark_Database.ods")

    # 3. Copy machine-readable CSV deliverables
    shutil.copy2(DATA_DIR / "benchmarks.csv", OUTPUT_DIR / "AI_Benchmark_Database.csv")
    shutil.copy2(RESEARCH_DIR / "sources.csv", OUTPUT_DIR / "Research_Sources.csv")

    # 4. Generate Report_Preview.pdf (Cover + Exec Summary + Key Chart Pages + Conclusions)
    pdf_path = OUTPUT_DIR / "AI_Research_Report.pdf"
    reader = PdfReader(str(pdf_path))
    n_pages = len(reader.pages)
    # Pick representative pages spread across the publication (1-indexed -> 0-indexed)
    pick_indices = sorted({
        0, 1, 2,
        min(5, n_pages - 1),
        min(int(n_pages * 0.35), n_pages - 1),
        min(int(n_pages * 0.55), n_pages - 1),
        min(int(n_pages * 0.72), n_pages - 1),
        max(n_pages - 4, 0),
    })
    writer = PdfWriter()
    for idx in pick_indices:
        writer.add_page(reader.pages[idx])
    preview_pdf = OUTPUT_DIR / "Report_Preview.pdf"
    with preview_pdf.open("wb") as f:
        writer.write(f)
    print(f"[export_documents] Created {preview_pdf} ({len(pick_indices)} representative pages from {n_pages} total).")


def package_source_and_checksums() -> None:
    # 5. Package PROJECT_ATLAS_Source_Code.zip
    zip_path = OUTPUT_DIR / "PROJECT_ATLAS_Source_Code.zip"
    exclude_dirs = {".venv", "__pycache__", "lo_profile", "verify_exports", "previews", ".pytest_cache"}
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(BASE_DIR.rglob("*")):
            if any(part in exclude_dirs for part in path.parts):
                continue
            if path.is_file():
                # Avoid nesting the zip inside itself or duplicating large binary outputs inside source archive
                if path.parent == OUTPUT_DIR and path.suffix in (".zip", ".pdf", ".docx", ".odt", ".xlsx", ".ods"):
                    continue
                zf.write(path, arcname=str(path.relative_to(BASE_DIR.parent)))
    print(f"[export_documents] Packaged {zip_path} ({zip_path.stat().st_size / 1024:.1f} KB).")

    # 6. Generate SHA-256 checksums for all final deliverables
    deliverables = [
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
    ]
    lines = []
    for fname in deliverables:
        p = OUTPUT_DIR / fname
        if p.exists():
            h = hashlib.sha256(p.read_bytes()).hexdigest()
            lines.append(f"{h}  {fname}")
    (OUTPUT_DIR / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[export_documents] Wrote SHA-256 checksums for {len(lines)} deliverables.")


def main() -> None:
    export_all()
    package_source_and_checksums()


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Environment inspection utility for PROJECT ATLAS."""

import json
import os
import platform
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
LOGS_DIR = BASE_DIR / "logs"


def run_cmd(cmd: list[str]) -> str:
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
        return (res.stdout or res.stderr).strip()
    except Exception as exc:
        return f"ERROR: {exc}"


def inspect_environment() -> dict:
    info = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "os": platform.platform(),
        "kernel": platform.release(),
        "architecture": platform.machine(),
        "cpu_threads": os.cpu_count(),
        "python_version": sys.version.split()[0],
        "python_executable": sys.executable,
        "libreoffice_path": shutil.which("soffice") or shutil.which("libreoffice"),
        "libreoffice_version": run_cmd(["libreoffice", "--version"]) if shutil.which("libreoffice") else "Unavailable",
        "pdftoppm_available": shutil.which("pdftoppm") is not None,
        "pdfinfo_available": shutil.which("pdfinfo") is not None,
        "pdftotext_available": shutil.which("pdftotext") is not None,
        "imagemagick_convert": shutil.which("convert") is not None,
    }

    # Check key Python libraries
    packages = [
        "pandas", "numpy", "scipy", "matplotlib", "seaborn",
        "odf", "docx", "openpyxl", "pymupdf", "pypdf", "cairosvg",
        "requests", "bs4", "yaml", "pytest", "PIL",
    ]
    pkg_status = {}
    for pkg in packages:
        try:
            mod = __import__(pkg)
            pkg_status[pkg] = getattr(mod, "__version__", "installed")
        except Exception:
            pkg_status[pkg] = "missing"
    info["python_packages"] = pkg_status

    # Disk space
    usage = shutil.disk_usage(BASE_DIR)
    info["disk_free_gb"] = round(usage.free / (1024 ** 3), 2)
    info["disk_total_gb"] = round(usage.total / (1024 ** 3), 2)

    # Installed preferred fonts
    fc_out = run_cmd(["fc-list", ":", "family"])
    families = sorted({line.strip() for line in fc_out.splitlines() if line.strip()})
    preferred = ["Inter", "IBM Plex Sans", "Source Sans 3", "Source Serif 4",
                 "Liberation Serif", "DejaVu Serif", "DejaVu Sans", "DejaVu Sans Mono", "Noto Serif"]
    info["preferred_fonts_found"] = [f for f in preferred if any(f.lower() in fam.lower() for fam in families)]
    info["total_font_families"] = len(families)

    return info


def main() -> None:
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    info = inspect_environment()
    out_path = LOGS_DIR / "environment_report.json"
    out_path.write_text(json.dumps(info, indent=2), encoding="utf-8")
    print(f"[environment_check] Saved report to {out_path}")
    print(f"  OS: {info['os']}")
    print(f"  Python: {info['python_version']} | LibreOffice: {info['libreoffice_version']}")
    print(f"  Fonts found: {', '.join(info['preferred_fonts_found'])}")
    print(f"  Disk free: {info['disk_free_gb']} GB")


if __name__ == "__main__":
    main()

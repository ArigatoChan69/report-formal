#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p output assets data/processed previews logs
python3 atlas.py
python3 workbook.py
python3 visuals.py
python3 report.py
bash render.sh | tee logs/office.log
python3 inspect_pages.py
python3 qa.py
python3 package.py
(cd output && sha256sum -c SHA256SUMS.txt)

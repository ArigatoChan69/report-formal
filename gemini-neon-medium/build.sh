#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

if [ -x ".venv/bin/python" ]; then
    PYTHON=".venv/bin/python"
else
    PYTHON="python3"
fi

echo "[build.sh] Running PROJECT ATLAS full offline build using $PYTHON..."
"$PYTHON" run_pipeline.py --all --offline
"$PYTHON" -m pytest -q tests/
echo "[build.sh] Build and test suite completed successfully."

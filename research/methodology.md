# PROJECT ATLAS — Research Methodology

**Research Cut-off Date:** 2026-12-26

## 1. Evidence Hierarchy
Primary peer-reviewed papers, official model technical reports, central bank exchange-rate tables, hardware datasheets and independent third-party evaluation platforms (Stanford HAI, Epoch AI, Artificial Analysis, LMArena, SWE-bench, ARC Prize, CAIS/Scale AI, IEA, OECD, IMF) take precedence over secondary commentary.

## 2. Protocol Compatibility Rules
- Different benchmark versions (e.g. SWE-bench Verified standard scaffold vs. Mini-SWE-agent) are tracked separately.
- Tool-assisted evaluations (e.g. AIME 2025 with Python interpreter) are explicitly flagged and excluded from tool-free comparisons.
- Missing data are never imputed as zero; they are coded as `N/A` (Not applicable), `N/D` (Not disclosed), or `N/V` (Not verified).

## 3. Reproducibility & Offline Snapshot
All verified observations are stored in `data/raw/` and processed deterministically by `scripts/clean_data.py` and `scripts/calculate_metrics.py`, enabling full offline rebuilds via `python3 run_pipeline.py --all --offline`.

# Appendix A — Calculation Methodology

All numerical derivations in this publication are implemented deterministically in `scripts/calculate_metrics.py` and `scripts/analyse_benchmarks.py`, and mirrored via native spreadsheet formulas in `AI_Benchmark_Database.ods` and `AI_Benchmark_Database.xlsx`.

1. **Percentage Change**: `((New Value - Previous Value) / Previous Value) × 100`.
2. **Compound Annual Growth Rate (CAGR)**: `((Ending Value / Beginning Value) ^ (1 / Years) - 1) × 100`. Applied to IEA global data centre electricity demand from 2024 (415 TWh) to 2030 (945 TWh) over 6 years, yielding **14.70%**.
3. **API Inference Cost**: `Input Cost = (Input Tokens / 1,000,000) × Input Price`; `Output Cost = (Output Tokens / 1,000,000) × Output Price`; `Cached Input Cost = (Cached Tokens / 1,000,000) × Cached Price`; `Total USD = Uncached Input Cost + Cached Input Cost + Output Cost`; `Total MYR = Total USD × 4.1515` (Bank Negara Malaysia official reference rate on 24 December 2026 [43]).
4. **Blended Reference Price**: `0.75 × Input Price + 0.25 × Output Price`, reflecting a standard 3:1 input-to-output token workload ratio for Pareto frontier plotting.
5. **Data Centre Energy Engineering**: `PUE = Total Facility Energy / IT Equipment Energy`; `Average IT Power = Rated IT Capacity × Utilisation Factor`; `Average Facility Power = Average IT Power × PUE`; `Annual Energy (MWh) = Average Facility Power (MW) × 8,760 hours`.
6. **Transparent Composite Index**: Weighted arithmetic mean across *available* verified percentage-based categories only (`sum(score_i * weight_i) / sum(weight_i)`), excluding tool-assisted protocols and never substituting missing observations with zero. Sensitivity testing compares editorial weights against equal weights and coding-heavy weights.

---

# Appendix B — Complete Model Specification Database (42 Verified Models)

The table below summarises all 42 individually identifiable foundation model versions audited up to 26 December 2026. Full metadata including modalities, tool-calling flags and source identifiers are available in `data/models.csv` and worksheet `02_Model_Database`.

[[FULL_MODELS_TABLE]]

---

# Appendix C — Complete Verified Benchmark Observations (66 Entries)

The complete protocol-separated benchmark dataset (66 verified observations across 15 evaluation suites) is provided below and in machine-readable CSV format at `output/AI_Benchmark_Database.csv`.

[[FULL_BENCHMARKS_TABLE]]

---

# Appendix D — Data Dictionary

- `model_uid` / `model_id`: Unique internal record key and official provider API or repository identifier.
- `total_params_b` / `active_params_b`: Total and per-token active parameters in billions (`N/D` where proprietary labs do not disclose).
- `context_k` / `max_output_k`: Maximum supported input context and output generation length in thousands of tokens.
- `input_usd_1m` / `output_usd_1m` / `cached_input_usd_1m`: Verified API token pricing in USD per 1 million tokens.
- `blended_myr_1m`: Blended 3:1 price converted to MYR at BNM 4.1515 MYR/USD (24 December 2026) [43].
- `obs_id`: Unique benchmark observation identifier linked to `source_id` (`S01`–`S45`).
- `evidence_type`: Evidentiary provenance (`Independently measured`, `Developer-reported`, `Third-party estimate`, `Calculated`, `Forecast`).
- `N/A`, `N/D`, `N/V`: Missing-data legend — **N/A** (Not applicable), **N/D** (Not disclosed), **N/V** (Not independently verified).

---

# Appendix E — Research Limitations and Quality Disclosure

1. Proprietary model architectures (OpenAI, Anthropic, Google DeepMind, xAI) rarely disclose exact parameter counts or training FLOPs (`N/D`).
2. Benchmark scores on static public datasets (MMLU, AIME 2025, SWE-bench Verified) exhibit near-saturation and potential contamination; independent live evaluations remain partial.
3. Reasoning models bill internal chain-of-thought tokens at output token rates, meaning effective per-task expenditure varies dynamically with prompt difficulty and reasoning effort.
4. Hardware TDP/TBP specifications reflect maximum thermal design envelopes rather than measured facility average electricity consumption.
5. Microsoft Office desktop rendering compatibility of exported `.docx` and `.xlsx` files was verified via LibreOffice reopening in this Linux environment rather than on a licensed Microsoft Windows Office installation.

---

# Appendix F — Reproducibility Instructions

This entire publication—including data validation, derived metrics, 22 original charts and vector diagrams, the procedural cover illustration, native ODT/DOCX/PDF reports, the 18-sheet Calc/Excel workbook and automated QA—can be reproduced deterministically from the source archive (`PROJECT_ATLAS_Source_Code.zip`) on Linux with Python 3.10+ and LibreOffice installed:

```bash
# 1. Full offline build using verified local snapshot (recommended):
cd PROJECT_ATLAS
bash build.sh

# 2. Granular pipeline execution modes:
python3 run_pipeline.py --all --offline
python3 run_pipeline.py --validate-data
python3 run_pipeline.py --charts
python3 run_pipeline.py --report
python3 run_pipeline.py --workbook
python3 run_pipeline.py --export
python3 run_pipeline.py --qa
```

All raw datasets (`data/raw/`), cleaned datasets (`data/cleaned/`), derived outputs (`data/processed/`), chart source tables (`data/processed/chart_data/`) and SHA-256 checksums (`output/SHA256SUMS.txt`) are preserved separately to guarantee end-to-end auditability.

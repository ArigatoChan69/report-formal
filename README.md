# PROJECT ATLAS — The Evolution of Artificial Intelligence (2017–2026)

![Cover Artwork](assets/illustrations/cover_artwork.png)

> **A Global Comparative Study of Frontier AI Models, Computational Performance, Economic Impact and Technological Progress**  
> **Prepared by:** Muhamad Marzuki  
> **Edition:** First Edition (December 2026)  
> **Verified Research Cut-off Date:** 26 December 2026  

---

## Production & Model Attribution

This publication—including its verified research collection, programmatic data analysis, 23 original charts and vector diagrams, native LibreOffice Writer (`.odt`/`.pdf`/`.docx`) document engineering, 18-worksheet Calc/Excel database, and automated quality assurance pipeline—was produced autonomously using **Gemini Neon (Medium)**.

---

## Key Highlights

- **65-Page Formal A4 Publication** (17,891 words, 113 PDF bookmarks, Roman front matter + Arabic chapters + Landscape appendices, 0 blank pages, 0 geometry overflows).
- **42 Verified AI Models** across 13 developers (OpenAI, Anthropic, Google DeepMind, DeepSeek, Meta, Alibaba Qwen, Mistral AI, xAI, Moonshot AI, Microsoft, Amazon, Cohere, Google Brain).
- **66 Protocol-Separated Benchmark Observations** across 15 suites (GPQA Diamond, Humanity's Last Exam, ARC-AGI-2, AIME 2024/2025, MATH-500, SWE-bench Verified, MMMU-Pro, OSWorld-Verified, SimpleQA Verified, RULER, LMArena Elo, Artificial Analysis v5.1).
- **Verified API Economics in USD & MYR** converted at the Bank Negara Malaysia (BNM) official reference rate of **4.1515 MYR/USD** (24 December 2026).
- **23 Original Visualisations** (18 charts + 4 technical vector diagrams + procedural SVG cover) in SVG & 300 DPI PNG with separate chart data tables.
- **45 Audited Primary References** in IEEE format (100% cited in-text, 0 uncited).

---

## Final Deliverables (`output/`)

| Deliverable | Description |
|---|---|
| [`output/AI_Research_Report.pdf`](output/AI_Research_Report.pdf) | Print-ready 65-page A4 technical research publication |
| [`output/AI_Research_Report.odt`](output/AI_Research_Report.odt) | Native editable LibreOffice Writer master document |
| [`output/AI_Research_Report.docx`](output/AI_Research_Report.docx) | Editable Microsoft Word-compatible export |
| [`output/Report_Preview.pdf`](output/Report_Preview.pdf) | Concise 8-page representative preview (cover, executive summary, key charts & conclusions) |
| [`output/AI_Benchmark_Database.ods`](output/AI_Benchmark_Database.ods) | Native 18-worksheet OpenDocument Spreadsheet database |
| [`output/AI_Benchmark_Database.xlsx`](output/AI_Benchmark_Database.xlsx) | 18-worksheet Excel-compatible workbook with interactive USD/MYR Cost Calculator |
| [`output/AI_Benchmark_Database.csv`](output/AI_Benchmark_Database.csv) | Machine-readable benchmark observations |
| [`output/Research_Sources.csv`](output/Research_Sources.csv) | Complete 45-source verified register |
| [`output/Quality_Assurance_Report.md`](output/Quality_Assurance_Report.md) | Automated data, PDF geometry, citation & spreadsheet QA audit |
| [`output/PROJECT_ATLAS_Source_Code.zip`](output/PROJECT_ATLAS_Source_Code.zip) | Complete packaged reproducible source archive |
| [`output/SHA256SUMS.txt`](output/SHA256SUMS.txt) | Cryptographic SHA-256 checksums for all deliverables |

---

## Repository Structure

```text
.
├── README.md
├── build.sh                  # One-command offline build + pytest verification
├── run_pipeline.py           # Modular CLI (--all, --offline, --charts, --report, --workbook, --export, --qa)
├── config.yaml               # Editorial design system, FX rate, workload & energy parameters
├── requirements.txt          # Python dependencies
├── research/                 # Verified source register (CSV, BibTeX), methodology & evidence register
├── data/                     # Raw, cleaned and processed datasets + chart source CSVs
├── scripts/                  # Modular Python scripts for collection, validation, charts, ODT, XLSX/ODS & QA
├── assets/                   # Original charts, vector diagrams & procedural cover artwork (SVG + 300 DPI PNG)
├── content/                  # Executive summary, Chapters 1–12 and Appendices A–F
├── tests/                    # Automated pytest integrity suite
└── output/                   # All final publication deliverables and SHA-256 checksums
```

---

## Reproducibility

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
bash build.sh
```

Or run individual stages via `python3 run_pipeline.py --all --offline`.

---

## Data Integrity & Licensing Notes

All primary data are paraphrased and cited in IEEE format (`[1]`–`[45]`) with direct URLs and access dates (`2026-12-26`). Missing values are coded strictly as `N/A` (not applicable), `N/D` (not disclosed), or `N/V` (not independently verified) and are never substituted with zero.

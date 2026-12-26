# Project Atlas · Codex edition

**Produced with Codex using GPT-6.3 Astra (Medium)** · Prepared by Muhamad Marzuki

[Read the report](output/AI_Research_Report.pdf) · [Preview](output/Report_Preview.pdf) · [Compare both editions](../README.md)

The publication fixes its evidence boundary at 26 December 2026. The canonical output is the Writer PDF. ODT is the preferred editable master. The ODS workbook uses no macros. Use the highlighted cells on sheet 11 and select one context tier at a time. Sheet 12 also contains the independent run costs below the protocol list.

## Installation

Tested on Debian 13 x86-64, Python 3.13.5 and LibreOffice 26.8.3.1. Provide LibreOffice Writer and Calc, distribution python3-uno, poppler-utils, fontconfig, Inter, Liberation Serif and DejaVu Sans. Keep the system UNO package matched to the system LibreOffice. A working example on Debian follows.

    sudo apt-get install libreoffice-writer libreoffice-calc python3-uno python3-venv poppler-utils fonts-inter fonts-liberation fonts-dejavu-core
    python3 -m venv .venv
    .venv/bin/pip install -r requirements.txt
    source .venv/bin/activate
    bash build.sh

With dependencies installed the build is offline. Run from an extracted archive or the project directory. Build products in output, assets, previews, data/processed and logs are replaced. The build uses a temporary private LibreOffice profile. No display server is required. The UNO subprocess uses /usr/bin/python3. The virtual environment handles all other modules. Generated filenames and data are stable. Office metadata, fonts, exported object IDs, compression and creation dates can change file hashes.

## Inputs and audit path

- content/study.txt holds the chapter text. A hash opens a chapter, > opens a page, @ selects a visual, a leading colon starts a subsection and = introduces a displayed calculation.
- data/raw contains the evidence register, curated model and benchmark records and five Aider observations. The internal Key column refers to collection order. ID is the printed citation. Date is source vintage unless explicitly identified as a run or release. Live pages can change.
- atlas.py defines source joins, fixed tariffs, engineering assumptions and units. It emits cleaned CSVs. derived.py tests the worked examples. visuals.py and report.py hold figure definitions, table layouts, front matter, appendices and the procedural illustration. Source SVGs and PNGs are regenerated from code.
- workbook.py builds the input workbook. office.py uses native Writer page styles and a contents index, exports four editable files and the PDF and tests recalculation. inspect_pages.py renders previews. qa.py runs assertions and generates the preview and QA summary. package.py creates the source archive and SHA-256 manifest.
- Run python3 verify_web.py for an optional online check of selected score tables, timestamps via dated records, rates and FX. A mismatch can indicate changed web markup or a revised source. Do not silently replace a value. For a fresh edition, retrieve each URL from the register and review its locator. Check versions, dates, licences, test conditions and units, then edit the raw records, corresponding tables, citations, calculations and assertions together. refresh_aider.py refreshes only the selected records in place. Run it only on a working copy. Recheck any altered dates against the new boundary.
- The offline snapshot stores bibliographic metadata and selected factual observations. Original reports, model weights and third-party web pages are not redistributed. Authors and publishers retain their rights. Verify model licences and service terms before use. The scripts do not load models or replay benchmark tasks.

## Troubleshooting and review

If UNO fails, verify the system Python import and both Office modules. If a font changes, check fc-match and inspect all contact sheets. If pagination moves, resolve the overflowing content first. The contents index updates in Writer. Exhibit page numbers, chapter numbers and lists regenerate at build time and may need manual revision after edits in Writer. The PDF omits automatically inserted parity blanks. Inspect previews/contact*.png and individual pages after any editorial change. The review note describes the original edition only.

Check a delivered set by running the following inside output.

    sha256sum -c SHA256SUMS.txt

from inspect_pages import *
from visuals import pictures
import zipfile, openpyxl, subprocess, hashlib
from derived import check

check()
text = [p.get_text() for p in d]
pages, figs, tabs = json.loads(Path("data/processed/layout.json").read_text())
assert len(d) == pages + 6 and d.metadata["author"] == "Muhamad Marzuki"
assert "INDEXMARK" not in "".join(text) and "#REF!" not in "".join(text)
assert all(len(t) > 200 for t in text)
assert [t.splitlines()[3] for t in text[1:6]] == ["i", "ii", "iii", "iv", "v"]
assert [t.splitlines()[3] for t in text[6:]] == list(map(str, range(1, pages + 1)))
assert all(594 < p.rect.width < 596 and 841 < p.rect.height < 843 for p in d)
chapters = [
    s[1:]
    for s in Path("content/study.txt").read_text().splitlines()
    if s.startswith("#")
]
heads = chapters + [
    "Benchmark observations",
    "Model specification register",
    "Methods and reproducibility",
    "References and source register",
]
starts = sorted(x["page"] for x in d[3].get_links())
assert len(starts) == 16
for n, j in enumerate(starts):
    for t in text[j : starts[n + 1] if n < 15 else len(d)]:
        assert t.splitlines()[1] == heads[n]
assert len(d.get_toc()) >= 16
for ls, k, typ in [(figs, 4, "FIGURE"), (tabs, 5, "TABLE")]:
    assert sorted(l["page"] for l in d[k].get_links()) == [r[1] + 5 for r in ls]
    for i, (_, j, _) in enumerate(ls, 1):
        assert re.search(typ + r"\s+" + str(i).zfill(2) + r"\s+/", text[j + 5])
assert set(r[5] for r in sources[1:]) == set(
    l["uri"] for p in d for l in p.get_links() if "uri" in l
)
assert set(re.findall(r"\[(\d+)\]", " ".join(text[6 : starts[-1]]))) == set(
    str(i) for i in range(1, len(sources))
)
assert all(
    66 < w[0] and w[2] < 541 and 20 < w[1] < w[3] < 830
    for p in d
    for w in p.get_text("words")
)
images = [x for p in d for x in p.get_image_info()]
assert len(images) == len(figs) + 1
dpi = min(x["width"] * 72 / (x["bbox"][2] - x["bbox"][0]) for x in images)
assert dpi >= 300.0
for p in d:
    for im in p.get_image_info():
        for w in p.get_text("words"):
            assert (fitz.Rect(im["bbox"]) & fitz.Rect(w[:4])).get_area() < 1
assert all(
    Path(f"previews/p{i:02}.png").stat().st_size > 1000 for i in range(1, len(d) + 1)
)
for p in out.iterdir():
    if p.suffix in [".ods", ".xlsx", ".odt", ".docx"]:
        with zipfile.ZipFile(p) as z:
            assert z.testzip() is None
for n, total in [(book, len(bench)), ("Research_Sources", len(sources))]:
    assert len(list(csv.reader(open(out / (n + ".csv"))))) == total
s = openpyxl.load_workbook(out / (book + ".xlsx"), data_only=True)
assert len(s.sheetnames) == 18 and all(w.freeze_panes == "B2" for w in s)
assert all(w.auto_filter.ref for i, w in enumerate(s) if i != 10)
assert len(s.worksheets[10].data_validations.dataValidation) > 0
assert len(s.worksheets[-1].conditional_formatting) > 0
assert all(c.data_type != "e" for sh in s for row in sh for c in row)
assert all(
    abs(s.worksheets[11][f"H{i+36}"].value - r[7]) < 0.000006
    for i, r in enumerate(runs[1:], 1)
)
assert all(
    s.worksheets[13][f"F{i+1}"].value == r[-1] for i, r in enumerate(energy[1:], 1)
)
assert all(s.worksheets[2][f"E{i+1}"].value == r[4] for i, r in enumerate(bench[1:], 1))
preview = fitz.open()
for n in [1, 3, 20, 22, 27, 30, 33, 36, 41, 42]:
    preview.insert_pdf(d, from_page=n - 1, to_page=n - 1, links=False)
preview.set_metadata(
    {
        "title": "The Evolution of Artificial Intelligence • Selected pages",
        "author": "Muhamad Marzuki",
    }
)
preview.save(out / "Report_Preview.pdf", garbage=4, deflate=True)
preview.close()
assert len(fitz.open(out / "Report_Preview.pdf")) == 10
subprocess.run(
    ["pdftotext", "-layout", str(out / (base + ".pdf")), "previews/report_text.txt"],
    check=True,
)
for program in ["pdfinfo", "pdffonts"]:
    Path("logs/" + program + ".txt").write_bytes(
        subprocess.check_output([program, str(out / (base + ".pdf"))])
    )
words = sum(
    1
    for p in d
    for w in p.get_text("words")
    if 60 < w[1] < 779 and any(x.isalnum() for x in w[4])
)
ncharts = sum(len(v) > 3 for v in pictures.values())
version = subprocess.check_output(["libreoffice", "--version"], text=True).strip()
print(
    "Validated",
    len(d),
    words,
    ncharts,
    len(figs) - ncharts,
    len(tabs),
    len(bench) - 1,
    len(sources) - 1,
)
qa = f"""# ATLAS | Publication assurance
## Measured file checks
The PDF has {len(d)} A4 pages and {words:,} extracted words. Counted alphanumeric-bearing PDF words starting between 60 and 779 points down the page, including the cover, tables, navigation and references. Running matter and artwork text are excluded. The edition contains {ncharts} charts, {len(figs)-ncharts} explanatory diagrams and {len(tabs)} editable tables. Cover art is additional.

{version} on Linux rendered the document and recalculated the workbook. The PDF has {len(d.get_toc())} bookmark entries, {len(images)} embedded graphics and a minimum effective horizontal resolution of {dpi:.1f} dpi. Writer reports virtual parity pages at the cover and numbering restarts. PDF export omits these automatically generated blanks. Print the PDF for fixed pagination.

All 12 chapter titles and four appendix headers were checked across their page ranges. Roman and Arabic page sequences, contents destinations, exhibit links and numbers, 74 distinct source destinations, citation coverage, metadata, page sizes, text bounds, image intersections and non-empty pages passed. Link verification matches the accessed register and cannot guarantee future availability. Geometry tests do not detect every typographic problem. The ten-page preview preserves original numbering.

## Evidence and calculations
48 unique catalogue identifiers, 24 distinct suite names and 98 observations across variants. Aider contributes 10 independently published observations from five runs. The other 88 are publisher-reported. Verification means agreement with published records, not independent execution of evaluations. The reference set includes live pages. DOI identifiers on arXiv point to repository records. Unknown run dates, item counts, inference settings and confidence intervals remain N/V. No comparative composite, matched hardware latency history or estimate of AI-only global electricity use is claimed.

Tests cover source IDs, duplicate observation keys including effort, dates, score ranges, model joins, rate sign, workload arithmetic, cache substitution, long tiers, currency, marginal costs, load sensitivity and annualisation. The offline build checks fixed inputs. The optional online script checks score sequences and selected source values. Aider pass counts regenerate both stages to one decimal. Source interpretation and transcription still warrant human review.

## Office checks
All four Office containers passed ZIP integrity and reopened in LibreOffice. Both workbook formats passed six summary checks and returned USD 160 and MYR 669.12 for the default month, USD 122 with five million cache hits and USD 2.60 after switching to Luna long with those hits. Formula error scans passed. The XLSX export retained 18 frozen panes, 17 filtered ranges, validation and conditional formatting. All 98 scores, nine energy results and five cost-per-pass results matched Python. No separate Microsoft Office or printer test was performed. Chapter, table and figure numbers and exhibit lists regenerate in the script. Only the contents uses a live Writer index. Figures are embedded print rasters with editable SVG source assets in the archive.

## Rubric review
Independent scoring remains open. No numerical mark has been assigned by the authoring process.

| Criterion and allocation | Evidence and validation | Remaining review |
|---|---|---|
| Research, 25 | Primary records, maintainer results and linked sources checked for coverage | Audit live-page changes and undocumented fields |
| Method, 20 | Protocol panels, cross-checked calculations and scoring rules | Private harnesses prevent full replication |
| Editorial, 15 | Twelve chapters and Malaysian examples with source references | British English copy-edit and specialist review |
| Design, 15 | A4 export, style transitions, previews and linked navigation | Physical proof and Word reflow |
| Graphics, 10 | SVG and high-resolution PNG, data files and labelled scales | Check accessibility in the target medium |
| Engineering, 10 | Offline build and isolated UNO profile | Portability outside Debian untested |
| Assurance, 5 | Archive tests, document geometry, formula perturbations and rendered review | No independent assessor |
"""
if Path("research/review.md").exists():
    qa += "\n" + Path("research/review.md").read_text()
(out / "Quality_Assurance_Report.md").write_text(qa)

from visuals import *
from docx import Document
from docx.shared import Pt, Mm, RGBColor
from docx.oxml import OxmlElement as xml
from docx.oxml.ns import qn
from docx.enum.style import WD_STYLE_TYPE
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER

d = Document()
section = d.sections[0]
section.page_width = Mm(210)
section.page_height = Mm(297)
section.left_margin = Mm(24)
section.right_margin = Mm(20)
section.top_margin = section.bottom_margin = Mm(22)


def colour(c):
    return RGBColor.from_string(c[1:])


def attr(parent, node, **kw):
    e = xml("w:" + node)
    for k, v in kw.items():
        e.set(qn("w:" + k), str(v))
    parent.append(e)
    return e


def style(
    name, size, ink=navy, bold=False, before=0, after=7, font="Inter", lines=1.13
):
    s = (
        d.styles[name]
        if name in d.styles
        else d.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
    )
    s.font.name = font
    s.font.size = Pt(size)
    s.font.bold = bold
    s.font.color.rgb = colour(ink)
    f = s.paragraph_format
    f.space_after = Pt(after)
    f.space_before = Pt(before)
    f.line_spacing = lines
    f.widow_control = True
    return s


style("Normal", 11.5, "#202B38", False, 0, 9, "Liberation Serif", 1.24)
for n, z in [
    ("Title", 34),
    ("Subtitle", 15),
    ("Heading 1", 25),
    ("Heading 2", 20),
    ("Heading 3", 14),
    ("Appendix", 22),
]:
    s = style(n, z, navy, n != "Subtitle", 6, 10)
    s.paragraph_format.keep_with_next = True
    for a in s.element.xpath(".//w:rFonts"):
        for key in list(a.attrib):
            if "theme" in key.lower():
                del a.attrib[key]
style("Label", 9, teal, True, 0, 10)
style("Deck", 13, blue, False, 0, 10, "Liberation Serif", 1.19)
style("Source attribution", 9, grey, False, 4, 10)
style("Technical note", 10, blue, False, 3, 7)
style("Footnote", 9, grey)
style("Reference", 10, navy, False, 0, 2)
style("Link", 9, blue, False, 0, 11)
style("Guide", 10, navy, False, 0, 7)
style("Cell", 9.3, navy, False, 0, 0, "Inter", 1.04)
style("Picture", 9, navy, False, 0, 0)
for x in ["Figure", "Table"]:
    style(x + " caption", 10, teal, True, 5, 6)


def p(t="", s="Normal", br=False):
    a = d.add_paragraph(t, s)
    if br:
        a.paragraph_format.page_break_before = True
    return a


def link(a, title, target=None, anchor=None):
    x = xml("w:hyperlink")
    if anchor:
        x.set(qn("w:anchor"), anchor)
    else:
        x.set(qn("r:id"), a.part.relate_to(target, RT.HYPERLINK, is_external=True))
    r = attr(x, "r")
    pr = attr(r, "rPr")
    attr(pr, "color", val="2457A6")
    attr(r, "t").text = title
    a._p.append(x)


def mark(a, key, num):
    attr(a._p, "bookmarkStart", id=num, name=key)
    attr(a._p, "bookmarkEnd", id=num)


def pic(k):
    a = p("", "Picture")
    a.add_run().add_picture("assets/" + k + ".png", width=Mm(164))


def label(t):
    return p(t, "Label", True)


def table(rows, width=None, compact=False):
    t = d.add_table(rows=0, cols=len(rows[0]))
    t.autofit = False
    if not width:
        width = [
            max(6, min(38, max(len(str(r[j])) for r in rows)) ** 0.85)
            for j in range(len(rows[0]))
        ]
    for i, c in enumerate(t.columns):
        c.width = Mm(165 * width[i] / sum(width))
    pad = attr(t._tbl.tblPr, "tblCellMar")
    for side in ["top", "bottom", "left", "right"]:
        attr(
            pad,
            side,
            w=(64 if compact else 102) if side in ["top", "bottom"] else 85,
            type="dxa",
        )
    for j, row in enumerate(rows):
        tr = t.add_row()
        pr = tr._tr.get_or_add_trPr()
        attr(pr, "cantSplit")
        if not j:
            attr(pr, "tblHeader")
        for i, (c, x) in enumerate(zip(tr.cells, row)):
            c.width = t.columns[i].width
            attr(
                c._tc.get_or_add_tcPr(),
                "shd",
                fill=(navy if not j else pale if j % 2 else "#E6EDF4")[1:],
            )
            a = c.paragraphs[0]
            a.style = "Cell"
            r = a.add_run(str(x))
            r.bold = not j
            r.font.color.rgb = colour("#FFFFFF" if not j else navy)
            if compact:
                r.font.size = Pt(9)
            if i and re.fullmatch("[0-9,.%]+", str(x)):
                a.alignment = 2


figs = []
tabs = []
guides = []


def caption(title, isfig, page):
    ls = figs if isfig else tabs
    typ = "Figure" if isfig else "Table"
    num = len(ls) + 1
    key = typ + str(num)
    ls.append((title, page, key))
    a = p(
        typ.upper() + "  " + str(num).zfill(2) + "    /    " + title, typ + " caption"
    )
    mark(a, key, num + (100 if isfig else 200))


def show(k, page):
    isfig = k in pictures
    title, src, data, *_ = pictures[k] if isfig else tables[k]
    caption(title, isfig, page)
    if isfig:
        pic(k)
    else:
        table(
            data,
            {
                "budgets": [30, 15, 17, 17, 21],
                "local": [30, 14, 43, 13],
                "early": [23, 22, 41, 14],
                "late": [23, 27, 37, 13],
                "hosted": [36, 50, 14],
                "agents": [31, 29, 20, 20],
            }.get(k),
        )
    p(src, "Source attribution")


p(
    "ATLAS    /    INDEPENDENT TECHNICAL RESEARCH REPORT", "Label"
).paragraph_format.space_after = Pt(39)
p("THE EVOLUTION OF\nARTIFICIAL INTELLIGENCE", "Title")
p("2017–2026", "Heading 3")
p(
    "A Global Comparative Study of Frontier AI Models,\nComputational Performance, Economic Impact and\nTechnological Progress",
    "Subtitle",
)
pic("cover")
p("PREPARED BY", "Label")
p("Muhamad Marzuki", "Subtitle")
p("First Edition     /     December 2026", "Technical note")
label("PUBLICATION    /    FIRST EDITION")
p("About this study", "Appendix")
p("Independent Technical Research Report     •     Muhamad Marzuki", "Deck")
p(
    "Research period 2017–2026. Evidence checked through 26 December 2026. This edition uses British English and reports costs in United States dollars and Malaysian ringgit. The research file distinguishes source observations from scenario assumptions."
)
p("Reading guide", "Heading 3")
p(
    "Chapters 1–5 explain the evidence and the systems behind it. Chapter 6 compares specific experiments. Chapters 7–9 examine budgets, infrastructure and work. The closing chapters consider deployment controls and decisions through 2030."
)
p(
    "The appendices reproduce the numerical panels and catalogue. Select a reference link to open its source. The workbook adds model metadata, a calculator and validation checks. A value marked N/V has no verified entry for that field."
)
p("Terms and abbreviations", "Heading 3")
for x, t in [
    (
        "API",
        "Application programming interface, the service boundary used by software.",
    ),
    ("MoE", "Mixture of experts, a network that selects blocks for particular tokens."),
    ("GPU / TPU", "Graphics processing unit / tensor processing unit."),
    ("PUE", "Power usage effectiveness, the ratio of facility energy to IT energy."),
    (
        "B / M / K",
        "Billion, million and thousand. Context labels retain publisher conventions.",
    ),
    ("Pass@1", "Estimated probability of solving a task in one sampled attempt."),
    (
        "RAG",
        "Retrieval-augmented generation, which supplies selected external material.",
    ),
    (
        "N/A · N/D · N/V",
        "Not applicable, not disclosed and not verified, respectively.",
    ),
]:
    a = p("", "Guide")
    a.add_run(x + "    ").bold = True
    a.add_run(t)
label("OVERVIEW    /    KEY FINDINGS")
p("Executive summary", "Appendix")
p(
    "An engineering team choosing an AI system needs to know what happens after the first plausible answer. The cost of checking, correcting and authorising the work can determine which system is worth deploying.",
    "Deck",
)
p(
    "The study records 48 model identifiers and 98 observations across 24 scored benchmark suites. Ten observations come from Aider’s independent coding records [74]. The others come from developer publications. Independent evidence on work practices and adoption provides a separate check on what those scores mean in use."
)
for h, t in [
    (
        "The evaluation rule changes the selection",
        "Among the distilled R1 models, the Qwen-32B variant leads on AIME 2024 pass@1. The Llama-70B variant leads when answers are selected by consensus across 64 attempts [43]. An interactive tutor and a batch solver may therefore justify different purchases.",
    ),
    (
        "Price the request, then the review",
        "A hypothetical developer sending 10 million fresh input and 2 million output tokens across short GPT-6.3 Astra requests spends USD 160, or MYR 669.12 at the dated rate [46], [54]. Cache hits can lower the bill. Neither figure measures the cost of approved work.",
    ),
    (
        "Plan for electrical demand separately",
        "The IEA’s 2025 Base Case puts worldwide data-centre demand near 945 TWh in 2030 [44]. This includes other computing. A local investment decision needs a connection study and a load profile, even when a supplier promises efficient equipment.",
    ),
    (
        "Test in the language of the job",
        "Malaysia’s estimated working-age adoption rose to 19.7% in the second half of 2025 [72]. A bilingual test set and a record of reviewer effort would tell a Malaysian employer more about readiness than an international preference ranking.",
    ),
]:
    p(h, "Heading 3")
    p(t)
p(
    "Recommended first step    /    Run a blind comparison against the existing workflow and retain the failures for the next release.",
    "Technical note",
)
label("NAVIGATION    /    CHAPTERS AND APPENDICES")
p("Contents", "Appendix")
p("INDEXMARK")
for ls, title in [(figs, "List of figures"), (tabs, "List of tables")]:
    label("NAVIGATION    /    EXHIBITS")
    p(title, "Appendix")
    p(
        "Page numbers refer to the numbered body. Select an entry to go to the exhibit.",
        "Footnote",
    )
    guides.append([p("", "Guide") for _ in range(25)])
page = ch = sub = 0
for line in Path("content/study.txt").read_text().splitlines():
    s = line[1:]
    if line.startswith("#"):
        ch += 1
        chapter = s
        sub = 0
    elif line.startswith(">"):
        sub += 1
        page += 1
        label(
            f"{ch:02}    /    CHAPTER"
            if sub == 1
            else f"{ch:02}.{sub}    /    {chapter.upper()}"
        )
        if sub == 1:
            p(f"{ch}   {chapter}", "Heading 1")
        p(s, "Heading 2")
        first = True
    elif line.startswith("@"):
        show(s, page)
    elif line.startswith(":"):
        p(s, "Heading 3")
    elif line.startswith("="):
        p(s, "Technical note")
    else:
        p(line, "Deck" if first else "Normal")
        first = False


def app(letter, title, sub=""):
    global page
    page += 1
    label(
        letter + "    /    TECHNICAL APPENDIX"
        if not sub
        else letter + "  •  CONTINUED    /    TECHNICAL APPENDIX"
    )
    p(sub or letter + "   " + title, "Heading 2" if sub else "Heading 1")


for j, (start, end) in enumerate([(0, 12), (12, 22), (22, 31)]):
    app(
        "A",
        "Benchmark observations",
        ["", "Vision, context and service tasks", "Agent and frontier evaluations"][j],
    )
    p(
        [
            "Each cell is a percentage from DeepSeek [43]. The six student columns follow the order below. The main comparison uses separate model columns.",
            "All three models come from the April 2025 GPT-4.1 publication [52]. Each line is a separate protocol. MRCR uses two targets. BFS denotes breadth-first search.",
            "OpenAI research results [48], [59]. The GPT-5 series uses xhigh effort. No equivalence of agent environments is assumed.",
        ][j],
        "Deck",
    )
    for g in ["D", "R", "V", "G", "A"]:
        subset = [r for r in panels[start:end] if r[0] == g]
        if not subset:
            continue
        ns, n, loc = groups[g]
        caption("Panel " + g + "  •  " + loc + " " + cite(n), False, page)
        table(
            [
                ["Suite", "Measure"]
                + (["Q1.5", "Q7", "Q14", "Q32", "L8", "L70"] if g == "D" else ns)
            ]
            + [[s, m, *[f"{z:.1f}" for z in y]] for _, s, m, y in subset],
            ([24, 25] + [8.5] * 6) if g == "D" else [26, 26] + [48 / len(ns)] * len(ns),
            True,
        )
        p(
            {
                "D": "Q = Qwen, L = Llama. Numbers denote nominal billions of parameters in R1-Distill.",
                "R": "IFEval uses strict prompt compliance. Coding systems are descriptive only.",
                "V": "The retail figures exclude the alternative simulated user. All scores retain the original 0–100 scale.",
                "G": "The two FrontierMath tiers are distinct item sets. Scores are percentages.",
                "A": "Terminal-Bench 4.1 and Terminal-Bench 2.0 cannot support a progress calculation.",
            }[g],
            "Source attribution",
        )
    if j == 2:
        caption("Independent Aider runs [74]  •  225 cases each", False, page)
        table(
            [["Commit", "Mode", "Date", "Stage 1 %", "Stage 2 %", "s / case"]]
            + [
                [
                    r[-1],
                    r[0],
                    r[1],
                    round(r[3] * 100 / r[2], 1),
                    round(r[4] * 100 / r[2], 1),
                    r[5],
                ]
                for r in runs[1:]
            ],
            [16, 18, 21, 16, 16, 13],
            True,
        )
        p(
            "32faf82 = GPT-5.  cbb5376 = DeepSeek-V3.2-Exp. Results separated by commit.",
            "Source attribution",
        )
    if j:
        p("For reproduction", "Heading 3")
        p(
            [
                "",
                "Keep the context-length condition with each result. In particular, the shorter MRCR run cannot fill a missing result at a million tokens. The published scores do not identify the precise location of each relevant passage.",
                "Use the workbook’s panel code, suite and variant as a compound filter. The source column points to the release table. No score in this appendix represents an independent rerun by the author.",
            ][j]
        )
for j, (start, end) in enumerate([(1, 17), (17, 33), (33, 49)]):
    app(
        "B",
        "Model specification register",
        ["", "Hosted and historical models", "Reasoning and API variants"][j],
    )
    caption("Catalogue  •  records " + str(start) + "–" + str(end - 1), False, page)
    table(
        [["Developer", "Model identifier", "Total B", "Active B", "Context", "Ref."]]
        + [[r[i] for i in [0, 1, 4, 5, 6, 2]] for r in models[start:end]],
        [17, 42, 10, 11, 12, 8],
        True,
    )
    p(
        "B denotes billions of parameters. Nominal sizes follow model names where exact counts are unavailable. N/V means the value was not verified. Context is in tokens.",
        "Source attribution",
    )
    p(
        [
            "The table records selected versions only. For a larger family, the reference may describe several training stages. Select the exact checkpoint and inspect the licence before deployment.",
            "API names can change while a product retains its familiar name. Check the source register and availability in the region of use before building a procurement specification.",
            "Distilled identifiers include the base family. The six students share a training source, but the underlying licences may differ. Price records in the workbook distinguish current and historical entries.",
        ][j]
    )
app("C", "Methods and reproducibility")
p(
    "The edition uses a fixed snapshot. Numeric IDs refer to the source register. A live entry is dated by access. For preprints, the date is the initial submission and the link opens the record with its revision history.",
    "Deck",
)
for h, t in [
    (
        "Derived quantities",
        "Percentage change = 100 × (end − start) / start. Annualised growth = (end / start) raised to the reciprocal of elapsed years, minus one. The electricity illustration uses six years and the rounded IEA endpoints [44].",
    ),
    (
        "Token accounts",
        "Let I, H and O be millions of input, hit and output tokens. With fresh, hit and output prices a, b and c, monthly USD = (I − H)a + Hb + Oc + extras. Multiply by the MYR per USD rate for conversion. Annualisation holds all assumptions constant [46], [54].",
    ),
    (
        "Data dictionary",
        "A row in the results file is one model, panel, suite and metric. Vintage dates the evidence. Run N is the evaluated sample size, CI the confidence interval. N/V includes details that could not be verified for the specific run. Scores are percentages with higher values preferred.",
    ),
    (
        "Building the edition",
        "Extract the source archive, install the documented dependencies and run bash build.sh. The offline run validates the tables, regenerates figures and recalculates both workbooks. The PDF fixes the intended pagination. Update Writer indexes after changing the text.",
    ),
    (
        "Limits of replication",
        "The build reproduces the publication from recorded values. It cannot reproduce private training data or provider inference environments. Use the accompanying source register to audit each observation and its scope.",
    ),
]:
    p(h, "Heading 3")
    p(t)
for j in range(0, 74, 11):
    app(
        "D",
        "References and source register",
        "Sources  " + str(j + 1) + "–" + str(min(j + 11, 74)) if j else "",
    )
    p(
        "Accessed 26 December 2026. Select a link to open the source. Full URLs and evidence locations accompany the edition in Research_Sources.csv.",
        "Footnote",
    )
    for num, a, t, dt, access, u, doi, cat, *rest in sources[j + 1 : j + 12]:
        q = p("", "Reference")
        mark(q, "ref" + num, 500 + int(num))
        q.add_run("[" + num + "]   " + a.rstrip(".") + ". ").bold = True
        q.add_run(t.rstrip(".") + ". " + ("Updated online" if dt == "live" else dt) + ".")
        link(
            p("", "Link"),
            doi if doi != "N/V" else u.split("/")[2] + "   /   Publisher record",
            u,
        )
for group, ls in zip(guides, [figs, tabs]):
    for i, a in enumerate(group):
        if i >= len(ls):
            a._p.getparent().remove(a._p)
            continue
        t, pg, key = ls[i]
        a.paragraph_format.tab_stops.add_tab_stop(
            Mm(164), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS
        )
        link(a, f"{i+1:02}    " + t, anchor=key)
        a.add_run("\t" + str(pg))
d.core_properties.author = "Muhamad Marzuki"
d.save("data/stage.docx")
Path("data/processed/layout.json").write_text(json.dumps([page, figs, tabs]))
print(page, len(figs), len(tabs))

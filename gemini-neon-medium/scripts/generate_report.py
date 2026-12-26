#!/usr/bin/env python3
"""
PROJECT ATLAS — Native LibreOffice Writer (ODT) Report Builder.

Constructs output/AI_Research_Report.odt using ODFPy with native styles,
page masters (Cover, FrontMatter Roman, MainChapter Arabic, LandscapeAppendix),
headers/footers, Navy-accented tables with repeating header rows, embedded
300 DPI figures, IEEE reference list, and automatic ToC/LoF/LoT entries.
"""

import json
import re
from pathlib import Path
from PIL import Image
import pandas as pd
import yaml

from odf.opendocument import OpenDocumentText
from odf.style import (
    Style, TextProperties, ParagraphProperties, TableProperties,
    TableColumnProperties, TableRowProperties, TableCellProperties,
    PageLayout, PageLayoutProperties, MasterPage, Header, Footer,
    GraphicProperties, HeaderStyle, FooterStyle, HeaderFooterProperties,
)
from odf.text import (
    H, P, Span, A, PageNumber, LineBreak,
    TableOfContent, TableOfContentSource, IndexTitleTemplate,
    TableOfContentEntryTemplate, IndexBody,
)
from odf.table import Table, TableColumn, TableHeaderRows, TableRow, TableCell
from odf.draw import Frame, Image as DrawImage
from odf.dc import Title, Description
from odf.meta import InitialCreator, Keyword

BASE_DIR = Path(__file__).resolve().parent.parent
CONTENT_DIR = BASE_DIR / "content"
DATA_DIR = BASE_DIR / "data"
PROC_DIR = DATA_DIR / "processed"
RESEARCH_DIR = BASE_DIR / "research"
CHARTS_DIR = BASE_DIR / "assets" / "charts"
DIAGRAMS_DIR = BASE_DIR / "assets" / "diagrams"
ILLUS_DIR = BASE_DIR / "assets" / "illustrations"
OUTPUT_DIR = BASE_DIR / "output"

NAVY = "#10243E"
BLUE = "#2457A6"
TEAL = "#087F83"
GOLD = "#B88934"
TEXT_COL = "#202B38"
SUBTEXT = "#526071"
LIGHT_BG = "#F2F5F8"
DIVIDER = "#D6DFE8"
WHITE = "#FFFFFF"


def add_styles(doc: OpenDocumentText) -> None:
    # Page layouts
    pl_cover = PageLayout(name="PL_Cover")
    pl_cover.addElement(PageLayoutProperties(
        pagewidth="210mm", pageheight="297mm", printorientation="portrait",
        margintop="16mm", marginbottom="16mm", marginleft="20mm", marginright="20mm",
    ))
    doc.automaticstyles.addElement(pl_cover)

    pl_front = PageLayout(name="PL_Front")
    pl_front.addElement(PageLayoutProperties(
        pagewidth="210mm", pageheight="297mm", printorientation="portrait",
        margintop="22mm", marginbottom="22mm", marginleft="24mm", marginright="20mm",
        numformat="i",
    ))
    hs_f = HeaderStyle()
    hs_f.addElement(HeaderFooterProperties(minheight="8mm", marginbottom="4mm"))
    pl_front.addElement(hs_f)
    fs_f = FooterStyle()
    fs_f.addElement(HeaderFooterProperties(minheight="8mm", margintop="4mm"))
    pl_front.addElement(fs_f)
    doc.automaticstyles.addElement(pl_front)

    pl_main = PageLayout(name="PL_Main")
    pl_main.addElement(PageLayoutProperties(
        pagewidth="210mm", pageheight="297mm", printorientation="portrait",
        margintop="22mm", marginbottom="22mm", marginleft="24mm", marginright="20mm",
        numformat="1",
    ))
    hs_m = HeaderStyle()
    hs_m.addElement(HeaderFooterProperties(minheight="8mm", marginbottom="4mm"))
    pl_main.addElement(hs_m)
    fs_m = FooterStyle()
    fs_m.addElement(HeaderFooterProperties(minheight="8mm", margintop="4mm"))
    pl_main.addElement(fs_m)
    doc.automaticstyles.addElement(pl_main)

    pl_land = PageLayout(name="PL_Landscape")
    pl_land.addElement(PageLayoutProperties(
        pagewidth="297mm", pageheight="210mm", printorientation="landscape",
        margintop="18mm", marginbottom="18mm", marginleft="18mm", marginright="18mm",
        numformat="1",
    ))
    hs_l = HeaderStyle()
    hs_l.addElement(HeaderFooterProperties(minheight="7mm", marginbottom="3mm"))
    pl_land.addElement(hs_l)
    fs_l = FooterStyle()
    fs_l.addElement(HeaderFooterProperties(minheight="7mm", margintop="3mm"))
    pl_land.addElement(fs_l)
    doc.automaticstyles.addElement(pl_land)

    # Header & Footer paragraph styles
    s_hdr = Style(name="HeaderStyleP", family="paragraph")
    s_hdr.addElement(ParagraphProperties(borderbottom=f"0.6pt solid {DIVIDER}", paddingbottom="2mm", textalign="left"))
    s_hdr.addElement(TextProperties(fontfamily="Inter", fontsize="8.5pt", color=SUBTEXT))
    doc.styles.addElement(s_hdr)

    s_ftr = Style(name="FooterStyleP", family="paragraph")
    s_ftr.addElement(ParagraphProperties(bordertop=f"0.6pt solid {DIVIDER}", paddingtop="2mm", textalign="left"))
    s_ftr.addElement(TextProperties(fontfamily="Inter", fontsize="8.5pt", color=SUBTEXT))
    doc.styles.addElement(s_ftr)

    # Master pages
    mp_cover = MasterPage(name="CoverMaster", pagelayoutname=pl_cover)
    doc.masterstyles.addElement(mp_cover)

    def make_mp(name, pl, hdr_right, num_fmt):
        mp = MasterPage(name=name, pagelayoutname=pl)
        hdr = Header()
        hp = P(stylename="HeaderStyleP")
        hp.addText(f"THE EVOLUTION OF ARTIFICIAL INTELLIGENCE   |   {hdr_right}")
        hdr.addElement(hp)
        mp.addElement(hdr)

        ftr = Footer()
        fp = P(stylename="FooterStyleP")
        fp.addText("Independent Technical Research Report  |  December 2026     —     Page ")
        fp.addElement(PageNumber(selectpage="current", numformat=num_fmt))
        ftr.addElement(fp)
        mp.addElement(ftr)
        doc.masterstyles.addElement(mp)

    make_mp("FrontMatterMaster", pl_front, "Front Matter", "i")
    make_mp("MainMaster", pl_main, "Global Comparative Study (2017–2026)", "1")
    make_mp("LandscapeMaster", pl_land, "Appendices & Complete Datasets", "1")

    # Helper to register paragraph style
    def reg_p(name, font="DejaVu Serif", size="10.5pt", color=TEXT_COL, bold=False, italic=False,
              align="justify", top="0mm", bottom="2.4mm", line="125%", keep_next=False,
              break_before=None, master_page=None, page_num=None, bg=None, border_left=None,
              border_bottom=None, pad=None, left_indent=None):
        st = Style(name=name, family="paragraph")
        if master_page:
            st.setAttribute("masterpagename", master_page)
        pp_kwargs = {
            "textalign": align, "margintop": top, "marginbottom": bottom,
            "lineheight": line, "widows": "2", "orphans": "2",
        }
        if keep_next:
            pp_kwargs["keepwithnext"] = "always"
        if break_before:
            pp_kwargs["breakbefore"] = break_before
        if page_num is not None:
            pp_kwargs["pagenumber"] = str(page_num)
        if bg:
            pp_kwargs["backgroundcolor"] = bg
        if border_left:
            pp_kwargs["borderleft"] = border_left
        if border_bottom:
            pp_kwargs["borderbottom"] = border_bottom
        if pad:
            pp_kwargs["padding"] = pad
        if left_indent:
            pp_kwargs["marginleft"] = left_indent
        st.addElement(ParagraphProperties(**pp_kwargs))
        tp_kwargs = {"fontfamily": font, "fontsize": size, "color": color}
        if bold:
            tp_kwargs["fontweight"] = "bold"
        if italic:
            tp_kwargs["fontstyle"] = "italic"
        st.addElement(TextProperties(**tp_kwargs))
        doc.styles.addElement(st)

    # Cover styles
    reg_p("CoverTag", font="Inter", size="10pt", color=TEAL, bold=True, align="left", top="4mm", bottom="2mm", line="115%")
    reg_p("CoverTitle", font="Inter", size="34pt", color=NAVY, bold=True, align="left", top="2mm", bottom="3mm", line="108%")
    reg_p("CoverPeriod", font="Inter", size="18pt", color=GOLD, bold=True, align="left", top="0mm", bottom="5mm", line="115%")
    reg_p("CoverSubtitle", font="DejaVu Serif", size="13pt", color=SUBTEXT, align="left", top="0mm", bottom="6mm", line="132%")
    reg_p("CoverMeta", font="Inter", size="10.5pt", color=TEXT_COL, align="left", top="1mm", bottom="1.5mm", line="125%")
    reg_p("CoverRule", font="Inter", size="4pt", color=NAVY, align="left", top="2mm", bottom="4mm", border_bottom=f"2.2pt solid {NAVY}")

    # Section / Master transitions
    reg_p("FrontStart", font="Inter", size="18pt", color=NAVY, bold=True, align="left", top="0mm", bottom="4mm",
          keep_next=True, master_page="FrontMatterMaster", page_num=1, border_bottom=f"1.2pt solid {NAVY}", pad="0mm 0mm 2mm 0mm")
    reg_p("FrontHeading", font="Inter", size="16pt", color=NAVY, bold=True, align="left", top="4mm", bottom="3mm",
          keep_next=True, break_before="page", border_bottom=f"1pt solid {DIVIDER}", pad="0mm 0mm 1.5mm 0mm")
    reg_p("Chapter1Start", font="Inter", size="20pt", color=NAVY, bold=True, align="left", top="0mm", bottom="4mm",
          keep_next=True, master_page="MainMaster", page_num=1, border_bottom=f"1.8pt solid {NAVY}", pad="0mm 0mm 2.5mm 0mm")
    reg_p("ChapterHeading", font="Inter", size="20pt", color=NAVY, bold=True, align="left", top="0mm", bottom="4mm",
          keep_next=True, break_before="page", border_bottom=f"1.8pt solid {NAVY}", pad="0mm 0mm 2.5mm 0mm")
    reg_p("LandscapeChapter", font="Inter", size="16pt", color=NAVY, bold=True, align="left", top="0mm", bottom="3mm",
          keep_next=True, master_page="LandscapeMaster", border_bottom=f"1.4pt solid {NAVY}", pad="0mm 0mm 2mm 0mm")
    reg_p("PortraitResume", font="Inter", size="18pt", color=NAVY, bold=True, align="left", top="0mm", bottom="3mm",
          keep_next=True, master_page="MainMaster", border_bottom=f"1.4pt solid {NAVY}", pad="0mm 0mm 2mm 0mm")

    # Body headings & prose
    reg_p("H2Style", font="Inter", size="12.5pt", color=BLUE, bold=True, align="left", top="3.8mm", bottom="1.4mm", keep_next=True)
    reg_p("H3Style", font="Inter", size="10.8pt", color=TEAL, bold=True, align="left", top="2.6mm", bottom="1.2mm", keep_next=True)
    reg_p("BodyText", font="DejaVu Serif", size="9.8pt", color=TEXT_COL, align="justify", top="0mm", bottom="1.9mm", line="120%")
    reg_p("BulletItem", font="DejaVu Serif", size="9.6pt", color=TEXT_COL, align="left", top="0mm", bottom="1.2mm", line="117%", left_indent="5.5mm")
    reg_p("CodeBlock", font="DejaVu Sans Mono", size="8.4pt", color=NAVY, align="left", top="1.2mm", bottom="2.0mm", line="120%",
          bg=LIGHT_BG, border_left=f"2.5pt solid {TEAL}", pad="2.2mm")
    reg_p("CalloutTitle", font="Inter", size="10.2pt", color=NAVY, bold=True, align="left", top="2.5mm", bottom="0mm",
          keep_next=True, bg=LIGHT_BG, border_left=f"3.2pt solid {GOLD}", pad="2.0mm 2.8mm 0.8mm 2.8mm")
    reg_p("CalloutBody", font="DejaVu Serif", size="9.2pt", color=TEXT_COL, align="left", top="0mm", bottom="2.0mm", line="118%",
          bg=LIGHT_BG, border_left=f"3.2pt solid {GOLD}", pad="0.8mm 2.8mm 2.0mm 2.8mm")
    reg_p("FigurePara", font="Inter", size="9pt", color=SUBTEXT, align="center", top="2.0mm", bottom="0.8mm", keep_next=True)
    reg_p("CaptionStyle", font="Inter", size="8.5pt", color=SUBTEXT, italic=True, align="left", top="0.4mm", bottom="2.8mm", line="113%")
    reg_p("TableCaption", font="Inter", size="9.0pt", color=NAVY, bold=True, align="left", top="2.8mm", bottom="1.0mm", keep_next=True)
    reg_p("TableSource", font="Inter", size="8.0pt", color=SUBTEXT, italic=True, align="left", top="0.8mm", bottom="2.8mm", line="110%")
    reg_p("RefItem", font="DejaVu Serif", size="8.4pt", color=TEXT_COL, align="left", top="0mm", bottom="1.1mm", line="113%", left_indent="4.5mm")
    reg_p("TocEntry1", font="Inter", size="9.4pt", color=NAVY, bold=True, align="left", top="0.9mm", bottom="0.4mm", line="110%")
    reg_p("TocEntry2", font="DejaVu Serif", size="8.6pt", color=SUBTEXT, align="left", top="0mm", bottom="0.25mm", line="108%", left_indent="5.5mm")
    reg_p("AppendixFlow", font="Inter", size="15pt", color=NAVY, bold=True, align="left", top="5mm", bottom="2.5mm",
          keep_next=True, border_bottom=f"1.2pt solid {NAVY}", pad="0mm 0mm 1.5mm 0mm")

    # Inline span styles
    s_bold = Style(name="BoldSpan", family="text")
    s_bold.addElement(TextProperties(fontweight="bold"))
    doc.styles.addElement(s_bold)

    s_ital = Style(name="ItalicSpan", family="text")
    s_ital.addElement(TextProperties(fontstyle="italic"))
    doc.styles.addElement(s_ital)

    s_code = Style(name="InlineCode", family="text")
    s_code.addElement(TextProperties(fontfamily="DejaVu Sans Mono", fontsize="9pt", color=BLUE))
    doc.styles.addElement(s_code)

    # Graphic frame style
    s_gfx = Style(name="CenteredGraphic", family="graphic")
    s_gfx.addElement(GraphicProperties(horizontalpos="center", horizontalrel="paragraph", wrap="none"))
    doc.automaticstyles.addElement(s_gfx)

    # Table styles
    s_tbl = Style(name="AtlasTable", family="table")
    s_tbl.addElement(TableProperties(width="166mm", align="margins", margintop="1mm", marginbottom="1mm"))
    doc.automaticstyles.addElement(s_tbl)

    s_tbl_land = Style(name="AtlasTableLand", family="table")
    s_tbl_land.addElement(TableProperties(width="260mm", align="margins", margintop="1mm", marginbottom="1mm"))
    doc.automaticstyles.addElement(s_tbl_land)

    s_row_keep = Style(name="RowKeep", family="table-row")
    s_row_keep.addElement(TableRowProperties(keeptogether="always"))
    doc.automaticstyles.addElement(s_row_keep)

    def reg_cell(name, bg, border_b=f"0.5pt solid {DIVIDER}", border_t=None, pad="1.6mm 1.8mm"):
        sc = Style(name=name, family="table-cell")
        kw = {"backgroundcolor": bg, "padding": pad, "borderbottom": border_b, "verticalalign": "middle"}
        if border_t:
            kw["bordertop"] = border_t
        sc.addElement(TableCellProperties(**kw))
        doc.automaticstyles.addElement(sc)

    reg_cell("CellHeader", NAVY, border_b=f"1.2pt solid {GOLD}", pad="1.6mm 1.5mm")
    reg_cell("CellEven", WHITE, pad="1.1mm 1.5mm")
    reg_cell("CellOdd", LIGHT_BG, pad="1.1mm 1.5mm")

    reg_p("CellHdrP", font="Inter", size="8.1pt", color=WHITE, bold=True, align="left", top="0mm", bottom="0mm", line="108%")
    reg_p("CellBodyP", font="Inter", size="7.9pt", color=TEXT_COL, align="left", top="0mm", bottom="0mm", line="110%")
    reg_p("CellSmallP", font="Inter", size="7.0pt", color=TEXT_COL, align="left", top="0mm", bottom="0mm", line="105%")


def add_rich_text(p_elem, text: str) -> None:
    """Parse **bold**, *italic*, and `code` inline markdown cleanly."""
    pattern = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`|\*[^*]+\*)")
    pos = 0
    for m in pattern.finditer(text):
        if m.start() > pos:
            p_elem.addText(text[pos:m.start()])
        tok = m.group(0)
        if tok.startswith("**"):
            sp = Span(stylename="BoldSpan")
            sp.addText(tok[2:-2])
            p_elem.addElement(sp)
        elif tok.startswith("`"):
            sp = Span(stylename="InlineCode")
            sp.addText(tok[1:-1])
            p_elem.addElement(sp)
        else:
            sp = Span(stylename="ItalicSpan")
            sp.addText(tok[1:-1])
            p_elem.addElement(sp)
        pos = m.end()
    if pos < len(text):
        p_elem.addText(text[pos:])


def embed_image(doc: OpenDocumentText, img_path: Path, max_width_mm: float = 162.0, max_height_mm: float = 105.0) -> P:
    with Image.open(img_path) as im:
        w_px, h_px = im.size
    aspect = h_px / float(w_px)
    w_mm = max_width_mm
    h_mm = w_mm * aspect
    if h_mm > max_height_mm:
        h_mm = max_height_mm
        w_mm = h_mm / aspect

    href = doc.addPicture(str(img_path))
    p = P(stylename="FigurePara")
    frame = Frame(
        width=f"{w_mm:.1f}mm",
        height=f"{h_mm:.1f}mm",
        anchortype="as-char",
    )
    frame.addElement(DrawImage(href=href))
    p.addElement(frame)
    return p


def add_styled_table(doc: OpenDocumentText, caption: str, headers: list[str], rows: list[list[str]],
                     source: str, landscape: bool = False, compact: bool = False) -> None:
    doc.text.addElement(P(stylename="TableCaption", text=caption))
    total_w = 260.0 if landscape else 166.0
    tbl = Table(stylename="AtlasTableLand" if landscape else "AtlasTable")

    # Estimate proportional column widths from header + sample row lengths
    ncols = len(headers)
    max_lens = [max(len(str(headers[j])), *(len(str(r[j])) for r in rows[:20])) if rows else len(str(headers[j])) for j in range(ncols)]
    max_lens = [min(max(l, 6), 34) for l in max_lens]
    s_len = float(sum(max_lens))
    for j, ml in enumerate(max_lens):
        cw = (ml / s_len) * total_w
        cname = f"Col_{'L' if landscape else 'P'}_{ncols}_{j}_{int(cw*10)}"
        st_c = Style(name=cname, family="table-column")
        st_c.addElement(TableColumnProperties(columnwidth=f"{cw:.1f}mm"))
        doc.automaticstyles.addElement(st_c)
        tbl.addElement(TableColumn(stylename=cname))

    # Repeating header row
    thr = TableHeaderRows()
    hr = TableRow(stylename="RowKeep")
    for h_txt in headers:
        tc = TableCell(stylename="CellHeader")
        tc.addElement(P(stylename="CellHdrP", text=str(h_txt)))
        hr.addElement(tc)
    thr.addElement(hr)
    tbl.addElement(thr)

    body_style = "CellSmallP" if compact else "CellBodyP"
    for idx, r in enumerate(rows):
        tr = TableRow(stylename="RowKeep")
        cstyle = "CellEven" if idx % 2 == 0 else "CellOdd"
        for val in r:
            tc = TableCell(stylename=cstyle)
            tc.addElement(P(stylename=body_style, text=str(val)))
            tr.addElement(tc)
        tbl.addElement(tr)

    doc.text.addElement(tbl)
    if source:
        doc.text.addElement(P(stylename="TableSource", text=source))


def build_report() -> None:
    cfg = yaml.safe_load((BASE_DIR / "config.yaml").read_text(encoding="utf-8"))
    tables_data = json.loads((PROC_DIR / "report_tables.json").read_text(encoding="utf-8"))
    sources_df = pd.read_csv(RESEARCH_DIR / "sources.csv", keep_default_na=False)
    models_df = pd.read_csv(DATA_DIR / "models.csv", keep_default_na=False)
    benches_df = pd.read_csv(DATA_DIR / "benchmarks.csv", keep_default_na=False)

    doc = OpenDocumentText()
    doc.meta.addElement(Title(text=cfg["project"]["title"]))
    doc.meta.addElement(Description(text=cfg["project"]["subtitle"]))
    doc.meta.addElement(InitialCreator(text=cfg["project"]["author"]))
    doc.meta.addElement(Keyword(text="Artificial Intelligence, Frontier Models, Benchmarks, API Economics, Data Centre Energy, Malaysia"))
    add_styles(doc)

    # Track figures, tables, and headings for ToC / LoF / LoT
    toc_entries = []
    lof_entries = []
    lot_entries = []

    # Pre-scan markdown chapters to build accurate ToC, LoF, LoT
    md_files = [
        CONTENT_DIR / "chapters" / "ch01_to_ch04.md",
        CONTENT_DIR / "chapters" / "ch05_to_ch08.md",
        CONTENT_DIR / "chapters" / "ch09_to_ch12.md",
        CONTENT_DIR / "appendices" / "appendices.md",
    ]
    for mf in md_files:
        in_code = False
        for line in mf.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            if line.startswith("# "):
                toc_entries.append((1, line[2:].strip()))
            elif line.startswith("## "):
                toc_entries.append((2, line[3:].strip()))
            elif line.startswith("[[FIGURE:"):
                inner = line[9:-2]
                _, cap = inner.split("|", 1)
                lof_entries.append(cap.strip())
            elif line.startswith("[[TABLE:"):
                tkey = line[8:-2].strip()
                if tkey in tables_data:
                    lot_entries.append(tables_data[tkey]["caption"])
    lot_entries.append("Table B.1: Complete Verified AI Model Specification Database (42 Models, 2020–2026)")
    lot_entries.append("Table C.1: Complete Protocol-Separated Benchmark Observations (66 Entries)")

    # ========================================================================
    # 1. COVER PAGE (CoverMaster — no header, no footer, no page number)
    # ========================================================================
    doc.text.addElement(P(stylename="CoverTag", text="PROJECT ATLAS  •  INDEPENDENT TECHNICAL RESEARCH PUBLICATION"))
    doc.text.addElement(P(stylename="CoverRule", text=""))
    doc.text.addElement(P(stylename="CoverTitle", text="THE EVOLUTION OF\nARTIFICIAL INTELLIGENCE"))
    doc.text.addElement(P(stylename="CoverPeriod", text="2017–2026"))
    doc.text.addElement(P(stylename="CoverSubtitle", text=cfg["project"]["subtitle"]))

    cover_img = ILLUS_DIR / "cover_artwork.png"
    if cover_img.exists():
        doc.text.addElement(embed_image(doc, cover_img, max_width_mm=168.0, max_height_mm=78.0))

    doc.text.addElement(P(stylename="CoverRule", text=""))
    doc.text.addElement(P(stylename="CoverMeta", text=f"Prepared by:  {cfg['project']['author']}"))
    doc.text.addElement(P(stylename="CoverMeta", text=f"Publication Type:  {cfg['project']['publication_type']}  |  {cfg['project']['edition']}"))
    doc.text.addElement(P(stylename="CoverMeta", text=f"Research Cut-off Date:  26 December 2026  |  Publication Date:  {cfg['project']['publication_month']}"))
    doc.text.addElement(P(stylename="CoverMeta", text="Coverage:  42 Verified AI Models  •  15 Benchmark Suites  •  45 Audited References"))

    # ========================================================================
    # 2. FRONT MATTER (FrontMatterMaster — Roman numerals i, ii, iii...)
    # ========================================================================
    doc.text.addElement(H(outlinelevel=1, stylename="FrontStart", text="Publication Information & Research Cut-off"))
    pub_info = [
        f"**Title:** {cfg['project']['title']} ({cfg['project']['research_period']})",
        f"**Subtitle:** {cfg['project']['subtitle']}",
        f"**Author:** {cfg['project']['author']}",
        "**Production & AI Model Attribution:** Autonomous research, data analysis, visualisation, document engineering and automated quality assurance for this report were produced using **Gemini Neon (Medium)**.",
        f"**Edition & Language:** {cfg['project']['edition']} — Formal British English",
        "**Verified Research Cut-off Date:** 26 December 2026. No model releases, benchmark entries or regulatory milestones beyond this date are included.",
        f"**Currency & Exchange Rate Basis:** US Dollar (USD) and Malaysian Ringgit (MYR) converted at the verified Bank Negara Malaysia (BNM) official reference rate of **4.1515 MYR per 1 USD** (24 December 2026) [43].",
        "**Missing-Data Legend:** Throughout all tables, figures and spreadsheets, `N/A` = Not applicable, `N/D` = Not disclosed by developer, `N/V` = Not independently verified under a compatible protocol. Missing values are never substituted with zero.",
        "**Reproducibility:** All charts, tables, financial scenarios and energy models are generated programmatically from audited CSV snapshots (`PROJECT_ATLAS_Source_Code.zip`).",
    ]
    for item in pub_info:
        p = P(stylename="BodyText")
        add_rich_text(p, item)
        doc.text.addElement(p)

    # Render Executive Summary + Key Findings + Abbreviations
    def render_markdown_stream(md_text: str, first_h1_style: str = "ChapterHeading", is_front: bool = False) -> None:
        lines = md_text.splitlines()
        i = 0
        used_first_h1 = False
        while i < len(lines):
            line = lines[i].strip()
            if not line or line == "---":
                i += 1
                continue

            # Multi-line CALLOUT directive
            if line.startswith("[[CALLOUT:"):
                buf = line[10:]
                while not buf.endswith("]]") and i + 1 < len(lines):
                    i += 1
                    buf += "\n" + lines[i]
                buf = buf[:-2]
                title_part, body_part = buf.split("|", 1)
                doc.text.addElement(P(stylename="CalloutTitle", text=title_part.strip()))
                for bl in body_part.strip().splitlines():
                    p = P(stylename="CalloutBody")
                    add_rich_text(p, bl.strip())
                    doc.text.addElement(p)
                i += 1
                continue

            # Code block
            if line.startswith("```"):
                code_lines = []
                i += 1
                while i < len(lines) and not lines[i].strip().startswith("```"):
                    code_lines.append(lines[i])
                    i += 1
                p = P(stylename="CodeBlock")
                for idx_cl, cl in enumerate(code_lines):
                    p.addText(cl)
                    if idx_cl < len(code_lines) - 1:
                        p.addElement(LineBreak())
                doc.text.addElement(p)
                i += 1
                continue

            # FIGURE directive
            if line.startswith("[[FIGURE:"):
                inner = line[9:-2]
                stem, cap = inner.split("|", 1)
                stem = stem.strip()
                img_path = CHARTS_DIR / f"{stem}.png"
                if not img_path.exists():
                    img_path = DIAGRAMS_DIR / f"{stem}.png"
                if img_path.exists():
                    doc.text.addElement(embed_image(doc, img_path, max_width_mm=158.0, max_height_mm=92.0))
                doc.text.addElement(P(stylename="CaptionStyle", text=cap.strip()))
                i += 1
                continue

            # TABLE directive
            if line.startswith("[[TABLE:"):
                tkey = line[8:-2].strip()
                td = tables_data[tkey]
                add_styled_table(doc, td["caption"], td["headers"], td["rows"], td["source"], landscape=False)
                i += 1
                continue

            # FULL MODELS TABLE (Landscape)
            if line == "[[FULL_MODELS_TABLE]]":
                m_cols = ["model_name", "developer", "release_date", "architecture", "total_params_b", "active_params_b", "context_k", "reasoning", "open_weight", "licence", "source_id"]
                m_hdrs = ["Model", "Developer", "Release", "Arch.", "Total(B)", "Active(B)", "Ctx(K)", "Reasoning", "Open", "Licence", "Ref"]
                m_rows = models_df[m_cols].values.tolist()
                add_styled_table(doc, "Table B.1: Complete Verified AI Model Specification Database (42 Models, 2020–2026)",
                                 m_hdrs, m_rows, "Sources: Verified primary model cards [S04–S27]. N/D = Not disclosed.", landscape=True, compact=True)
                i += 1
                continue

            # FULL BENCHMARKS TABLE (Landscape)
            if line == "[[FULL_BENCHMARKS_TABLE]]":
                b_cols = ["obs_id", "benchmark", "version", "category", "model_name", "reasoning_effort", "tools_used", "scaffold", "score", "metric", "evidence_type", "source_id"]
                b_hdrs = ["ID", "Benchmark", "Version", "Category", "Model", "Effort", "Tools", "Scaffold", "Score", "Metric", "Provenance", "Ref"]
                b_rows = benches_df[b_cols].values.tolist()
                add_styled_table(doc, "Table C.1: Complete Protocol-Separated Benchmark Observations (66 Entries)",
                                 b_hdrs, b_rows, "Sources: Audited benchmark leaderboards & technical reports [S07–S36].", landscape=True, compact=True)
                i += 1
                continue

            # Headings
            if line.startswith("# "):
                txt = line[2:].strip()
                if not used_first_h1:
                    st_name = first_h1_style
                    used_first_h1 = True
                elif txt.startswith("Appendix B") or txt.startswith("Appendix C"):
                    st_name = "LandscapeChapter"
                elif txt.startswith("Appendix D"):
                    st_name = "PortraitResume"
                elif txt.startswith("Appendix E") or txt.startswith("Appendix F"):
                    st_name = "AppendixFlow"
                else:
                    st_name = "FrontHeading" if is_front else "ChapterHeading"
                doc.text.addElement(H(outlinelevel=1, stylename=st_name, text=txt))
                i += 1
                continue

            if line.startswith("## "):
                doc.text.addElement(H(outlinelevel=2, stylename="H2Style", text=line[3:].strip()))
                i += 1
                continue

            if line.startswith("### "):
                doc.text.addElement(H(outlinelevel=3, stylename="H3Style", text=line[4:].strip()))
                i += 1
                continue

            # Bullet or numbered list
            if line.startswith("- ") or re.match(r"^\d+\.\s", line):
                p = P(stylename="BulletItem")
                prefix = "•  " if line.startswith("- ") else ""
                body_t = line[2:] if line.startswith("- ") else line
                p.addText(prefix)
                add_rich_text(p, body_t)
                doc.text.addElement(p)
                i += 1
                continue

            # Inline equation / standalone backtick line
            if line.startswith("`") and line.endswith("`") and line.count("`") == 2:
                doc.text.addElement(P(stylename="CodeBlock", text=line[1:-1]))
                i += 1
                continue

            # Standard paragraph
            p = P(stylename="BodyText")
            add_rich_text(p, line)
            doc.text.addElement(p)
            i += 1

    exec_md = (CONTENT_DIR / "executive_summary" / "exec_summary.md").read_text(encoding="utf-8")
    render_markdown_stream(exec_md, first_h1_style="FrontHeading", is_front=True)

    # Automatic Table of Contents (native ODF structure + pre-populated index body)
    doc.text.addElement(H(outlinelevel=1, stylename="FrontHeading", text="Table of Contents"))
    toc = TableOfContent(name="TableOfContents1", protected="true")
    toc_src = TableOfContentSource(outlinelevel="2")
    toc_src.addElement(IndexTitleTemplate(text=""))
    toc.addElement(toc_src)
    idx_body = IndexBody()
    for lvl, title_txt in toc_entries:
        idx_body.addElement(P(stylename="TocEntry1" if lvl == 1 else "TocEntry2", text=title_txt))
    toc.addElement(idx_body)
    doc.text.addElement(toc)

    # List of Figures & List of Tables
    doc.text.addElement(H(outlinelevel=1, stylename="FrontHeading", text="List of Figures"))
    for fig_cap in lof_entries:
        doc.text.addElement(P(stylename="TocEntry2", text=fig_cap))

    doc.text.addElement(H(outlinelevel=1, stylename="FrontHeading", text="List of Tables"))
    for tbl_cap in lot_entries:
        doc.text.addElement(P(stylename="TocEntry2", text=tbl_cap))

    # ========================================================================
    # 3. MAIN CHAPTERS 1–12 (MainMaster — Arabic numerals starting at 1)
    # ========================================================================
    ch1_4 = (CONTENT_DIR / "chapters" / "ch01_to_ch04.md").read_text(encoding="utf-8")
    ch5_8 = (CONTENT_DIR / "chapters" / "ch05_to_ch08.md").read_text(encoding="utf-8")
    ch9_12 = (CONTENT_DIR / "chapters" / "ch09_to_ch12.md").read_text(encoding="utf-8")
    render_markdown_stream(ch1_4, first_h1_style="Chapter1Start", is_front=False)
    render_markdown_stream(ch5_8, first_h1_style="ChapterHeading", is_front=False)
    render_markdown_stream(ch9_12, first_h1_style="ChapterHeading", is_front=False)

    # ========================================================================
    # 4. BACK MATTER — IEEE REFERENCES & APPENDICES
    # ========================================================================
    doc.text.addElement(H(outlinelevel=1, stylename="ChapterHeading", text="References (IEEE Format)"))
    doc.text.addElement(P(
        stylename="BodyText",
        text="All 45 references below were audited against primary documentation and independent evaluation platforms up to the research cut-off date of 26 December 2026. Complete provenance metadata are maintained in output/Research_Sources.csv.",
    ))
    for idx, r in sources_df.iterrows():
        num = idx + 1
        p = P(stylename="RefItem")
        doi_str = f" DOI: {r['doi']}." if str(r["doi"]) not in ("N/A", "N/D", "") else ""
        p.addText(f"[{num}] {r['author_org']}, \"{r['title']},\" {r['category']}, {r['publication_date']}.{doi_str} Available: ")
        link = A(href=str(r["url"]), type="simple", text=str(r["url"]))
        p.addElement(link)
        p.addText(f" [Accessed: {r['access_date']}].")
        doc.text.addElement(p)

    app_md = (CONTENT_DIR / "appendices" / "appendices.md").read_text(encoding="utf-8")
    render_markdown_stream(app_md, first_h1_style="ChapterHeading", is_front=False)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out_odt = OUTPUT_DIR / "AI_Research_Report.odt"
    doc.save(str(out_odt))
    print(f"[generate_report] Saved native editable ODT report to {out_odt} ({out_odt.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    build_report()

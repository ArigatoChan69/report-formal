#!/usr/bin/env python3
"""
PROJECT ATLAS — PDF Visual & Geometric Inspection Script.

Uses PyMuPDF (pymupdf) + Pillow to:
  - Extract page count, word count, TOC/bookmarks, fonts, and full text
  - Perform PDF geometry checks for text/image clipping outside page bounds
  - Detect unexpectedly empty pages or visible placeholder strings
  - Render every PDF page to PNG (110 DPI) in previews/
  - Stitch contact sheets covering all report pages for rapid visual review
"""

import json
import math
from pathlib import Path
from PIL import Image
import pymupdf

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"
PREVIEWS_DIR = BASE_DIR / "previews"
LOGS_DIR = BASE_DIR / "logs"


def inspect_pdf() -> dict:
    pdf_path = OUTPUT_DIR / "AI_Research_Report.pdf"
    if not pdf_path.exists():
        raise FileNotFoundError(f"Missing {pdf_path}")

    PREVIEWS_DIR.mkdir(parents=True, exist_ok=True)
    LOGS_DIR.mkdir(parents=True, exist_ok=True)

    doc = pymupdf.open(str(pdf_path))
    n_pages = len(doc)
    full_text_parts = []
    fonts_used = set()
    blank_pages = []
    overflow_warnings = []
    placeholder_hits = []
    page_images = []

    placeholders = ["TODO", "TBD", "FIXME", "LOREM IPSUM", "[[FIGURE", "[[TABLE", "[[CALLOUT"]

    for i, page in enumerate(doc):
        pnum = i + 1
        rect = page.rect
        txt = page.get_text("text")
        full_text_parts.append(f"--- PAGE {pnum} ---\n{txt}")

        if len(txt.strip()) < 25 and len(page.get_images()) == 0:
            blank_pages.append(pnum)

        upper_txt = txt.upper()
        for ph in placeholders:
            if ph in upper_txt:
                placeholder_hits.append({"page": pnum, "token": ph})

        for f in page.get_fonts():
            if len(f) >= 4:
                fonts_used.add(f[3])

        # Geometry check: text blocks extending beyond physical page box
        for b in page.get_text("blocks"):
            x0, y0, x1, y1 = b[:4]
            if x0 < -2 or y0 < -2 or x1 > rect.width + 2 or y1 > rect.height + 2:
                overflow_warnings.append({"page": pnum, "bbox": [round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1)], "page_w": round(rect.width, 1)})

        # Render PNG preview at 110 DPI
        pix = page.get_pixmap(dpi=110)
        img_out = PREVIEWS_DIR / f"page-{pnum:02d}.png"
        pix.save(str(img_out))
        page_images.append(img_out)

    full_text = "\n".join(full_text_parts)
    (PREVIEWS_DIR / "report_text.txt").write_text(full_text, encoding="utf-8")
    word_count = len(full_text.split())
    bookmarks = doc.get_toc()
    doc.close()

    # Build contact sheets (12 pages per sheet, 4x3 grid)
    per_sheet = 12
    n_sheets = math.ceil(len(page_images) / per_sheet)
    for s_idx in range(n_sheets):
        batch = page_images[s_idx * per_sheet:(s_idx + 1) * per_sheet]
        tw, th = 360, 500
        sheet = Image.new("RGB", (tw * 4 + 50, th * 3 + 40), (242, 245, 248))
        for j, p_img in enumerate(batch):
            with Image.open(p_img) as im:
                im.thumbnail((tw - 10, th - 10))
                r, c = divmod(j, 4)
                sheet.paste(im, (15 + c * (tw + 10), 15 + r * (th + 10)))
        sheet.save(str(PREVIEWS_DIR / f"contact_sheet_{s_idx + 1:02d}.png"))

    report = {
        "pdf_path": str(pdf_path),
        "page_count": n_pages,
        "word_count": word_count,
        "bookmarks_count": len(bookmarks),
        "fonts_used": sorted(fonts_used),
        "blank_pages": blank_pages,
        "placeholder_hits": placeholder_hits,
        "overflow_warnings_count": len(overflow_warnings),
        "overflow_warnings_sample": overflow_warnings[:10],
        "contact_sheets": n_sheets,
    }
    (LOGS_DIR / "pdf_inspection.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"[inspect_pdf] Pages: {n_pages} | Words: {word_count:,} | Bookmarks: {len(bookmarks)} | "
          f"Blank pages: {len(blank_pages)} | Overflows: {len(overflow_warnings)} | Placeholders: {len(placeholder_hits)}")
    return report


if __name__ == "__main__":
    inspect_pdf()

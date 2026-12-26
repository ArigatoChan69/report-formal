import pymupdf as fitz
from PIL import Image, ImageDraw
from atlas import *

d = fitz.open(out / (base + ".pdf"))


def previews():
    for j in range(0, len(d), 18):
        im = Image.new("RGB", (6 * 181, 3 * 261), "#aabbcc")
        for i in range(j, min(j + 18, len(d))):
            pg = d[i]
            f = "previews/p%02d.png" % (i + 1)
            pg.get_pixmap(dpi=110).save(f)
            page = Image.open(f)
            page.thumbnail((177, 250))
            im.paste(page, (i % 6 * 181, (i - j) // 6 * 261))
        im.save(f"previews/contact{j}.png")


if __name__ == "__main__":
    previews()

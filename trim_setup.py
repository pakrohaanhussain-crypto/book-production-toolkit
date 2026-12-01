"""Apply print ready trim size and margins to a Word manuscript."""
import argparse
from docx import Document
from docx.shared import Inches

TRIMS = {
    "5x8": (5.0, 8.0),
    "5.5x8.5": (5.5, 8.5),
    "6x9": (6.0, 9.0),
    "8.5x11": (8.5, 11.0),
}

def gutter_for(pages):
    # KDP inside margin guidance by page count
    if pages <= 150: return 0.375
    if pages <= 300: return 0.5
    if pages <= 500: return 0.625
    if pages <= 700: return 0.75
    return 0.875

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input")
    p.add_argument("--trim", default="6x9", choices=TRIMS)
    p.add_argument("--pages", type=int, default=200, help="estimated page count")
    p.add_argument("--out", default=None)
    a = p.parse_args()

    w, h = TRIMS[a.trim]
    doc = Document(a.input)
    for s in doc.sections:
        s.page_width, s.page_height = Inches(w), Inches(h)
        s.top_margin = s.bottom_margin = Inches(0.75)
        s.left_margin = Inches(gutter_for(a.pages))
        s.right_margin = Inches(0.5)
        s.header_distance = s.footer_distance = Inches(0.4)

    out = a.out or a.input.replace(".docx", f"_{a.trim}.docx")
    doc.save(out)
    print(f"Saved {out}")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Generate samples/sample-invoice.pdf (needs reportlab: pip install reportlab)."""
from pathlib import Path

ROWS = [
    ["Item", "Qty", "Unit Price", "Total"],
    ["Basmati Rice 5kg", "10", "6,500", "65,000"],
    ["Cooking Oil 1.8L", "24", "3,200", "76,800"],
    ["Yemeni Coffee 500g", "15", "4,500", "67,500"],
    ["Mango Juice 1L", "48", "900", "43,200"],
    ["Laundry Soap 3kg", "20", "3,900", "78,000"],
]


def main():
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfgen import canvas
    out = Path(__file__).resolve().parent.parent / "samples" / "sample-invoice.pdf"
    out.parent.mkdir(exist_ok=True)
    c = canvas.Canvas(str(out), pagesize=A4)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, 800, "Al-Noor Store - Invoice #1042")
    c.setFont("Helvetica", 11)
    c.drawString(50, 778, "Customer: Ahmed Al-Shami    City: Sanaa    Date: 2026-12-14")
    y = 740
    col_x = [50, 300, 360, 460]
    for r, row in enumerate(ROWS):
        c.setFont("Helvetica-Bold" if r == 0 else "Helvetica", 11)
        for x, value in zip(col_x, row):
            c.drawString(x, y, value)
        y -= 24
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y - 10, "Grand Total: 330,500 YER")
    c.setFont("Helvetica", 10)
    c.drawString(50, y - 34, "Thank you for your business.")
    c.showPage()
    c.save()
    print("wrote", out)


if __name__ == "__main__":
    main()

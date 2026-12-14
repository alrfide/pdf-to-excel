#!/usr/bin/env python3
"""Extract tables and text from a PDF into Excel (.xlsx) and/or CSV.

Usage:
    python3 src/pdf_to_excel.py input.pdf                # -> input.xlsx
    python3 src/pdf_to_excel.py input.pdf -o out.xlsx
    python3 src/pdf_to_excel.py input.pdf --csv out.csv

How it works: reads the PDF's embedded text with pypdf, splits each line into
cells on tabs / pipes / 2+ spaces, treats lines with 2+ cells as table rows,
converts numeric cells to numbers, and writes a styled workbook. Lines that
are not table rows go to a second sheet so nothing is lost.

Note: this reads embedded text. Scanned/image PDFs need OCR first.
"""
import argparse
import csv
import re
import sys
from pathlib import Path

CELL_SPLIT = re.compile(r"\t|\||\s{2,}")
NUMBER = re.compile(r"^-?\d{1,3}(,\d{3})*(\.\d+)?$|^-?\d+(\.\d+)?$")


def to_number(text):
    """Return int/float if the cell is purely numeric, else the text."""
    t = text.strip().replace(",", "")
    if NUMBER.match(text.strip()):
        return float(t) if "." in t else int(t)
    return text.strip()


def parse_pages(page_texts):
    """Split extracted page text into (table_rows, other_lines)."""
    rows, other = [], []
    for text in page_texts:
        for line in (text or "").splitlines():
            line = line.strip()
            if not line:
                continue
            cells = [c.strip() for c in CELL_SPLIT.split(line) if c.strip()]
            if len(cells) >= 2:
                rows.append([to_number(c) for c in cells])
            else:
                other.append(line)
    return rows, other


def extract(pdf_path):
    from pypdf import PdfReader
    reader = PdfReader(str(pdf_path))
    texts = []
    for page in reader.pages:
        try:
            texts.append(page.extract_text(extraction_mode="layout"))
        except Exception:
            texts.append(page.extract_text())
    rows, other = parse_pages(texts)
    return promote_header(rows, other)


def promote_header(rows, other):
    """Move rows before the real table header into the text list.

    The header is the first all-text row with 3+ cells whose cell count is
    shared by at least two following rows (e.g. invoice meta lines above the
    items table are not part of the table)."""
    for i, row in enumerate(rows):
        if len(row) >= 3 and all(isinstance(c, str) for c in row):
            followers = sum(1 for r in rows[i + 1:] if len(r) == len(row))
            if followers >= 2:
                return rows[i:], other + ["  ".join(str(c) for c in r) for r in rows[:i]]
    return rows, other


def write_xlsx(rows, other, out_path):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    wb = Workbook()
    ws = wb.active
    ws.title = "البيانات"
    ws.sheet_view.rightToLeft = True
    header_fill = PatternFill("solid", fgColor="1F3864")
    header_font = Font(bold=True, color="FFFFFF")
    for r, row in enumerate(rows, start=1):
        for c, value in enumerate(row, start=1):
            cell = ws.cell(row=r, column=c, value=value)
            if r == 1:
                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = Alignment(horizontal="center")
            if isinstance(value, (int, float)):
                cell.number_format = '#,##0.##'
    if rows:
        ws.freeze_panes = "A2"
        for c in range(1, max(len(r) for r in rows) + 1):
            width = max(len(str(r[c - 1])) if c - 1 < len(r) else 0 for r in rows)
            ws.column_dimensions[ws.cell(row=1, column=c).column_letter].width = min(42, width + 4)
    if other:
        ws2 = wb.create_sheet("نص إضافي")
        ws2.sheet_view.rightToLeft = True
        ws2.column_dimensions["A"].width = 90
        for r, line in enumerate(other, start=1):
            ws2.cell(row=r, column=1, value=line)
    wb.save(out_path)


def write_csv(rows, out_path):
    with open(out_path, "w", newline="", encoding="utf-8-sig") as fh:
        csv.writer(fh).writerows(rows)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Convert PDF tables to Excel/CSV")
    ap.add_argument("input", help="input PDF file")
    ap.add_argument("-o", "--output", help="output .xlsx (default: input name .xlsx)")
    ap.add_argument("--csv", help="also write this .csv file")
    args = ap.parse_args(argv)

    pdf = Path(args.input)
    if not pdf.exists():
        print(f"error: file not found: {pdf}", file=sys.stderr)
        return 1
    rows, other = extract(pdf)
    if not rows:
        print("warning: no table rows found (scanned PDF? OCR needed)", file=sys.stderr)
    out = Path(args.output) if args.output else pdf.with_suffix(".xlsx")
    write_xlsx(rows, other, out)
    print(f"{out}: {len(rows)} table rows, {len(other)} text lines")
    if args.csv:
        write_csv(rows, args.csv)
        print(f"{args.csv}: {len(rows)} rows")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

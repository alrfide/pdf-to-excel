#!/usr/bin/env python3
"""Run: python3 tests/test_pdf_to_excel.py  (needs pypdf + openpyxl)"""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from pdf_to_excel import parse_pages, to_number, extract, write_xlsx, write_csv

SAMPLE = Path(__file__).resolve().parent.parent / "samples" / "sample-invoice.pdf"
passed = 0


def ok(name, fn):
    global passed
    fn(); passed += 1; print("✓", name)


ok("numeric cells convert, text stays text", lambda: (
    (_ for _ in ()).throw(AssertionError()) if to_number("6,500") != 6500 else None,
    (_ for _ in ()).throw(AssertionError()) if to_number("12.5") != 12.5 else None,
    (_ for _ in ()).throw(AssertionError()) if to_number("Rice 5kg") != "Rice 5kg" else None,
))

def _parse():
    rows, other = parse_pages(["Item  Qty  Total\nRice  10  65,000\nThank you"])
    assert rows == [["Item", "Qty", "Total"], ["Rice", 10, 65000]], rows
    assert other == ["Thank you"], other
ok("line splitting into table rows vs text", _parse)

def _sample():
    rows, other = extract(SAMPLE)
    assert rows[0] == ["Item", "Qty", "Unit Price", "Total"], rows[0]
    assert ["Basmati Rice 5kg", 10, 6500, 65000] in rows, rows
    assert len(rows) == 6, rows
    assert any("Grand Total" in line or "Al-Noor" in line for line in other), other
ok("sample invoice PDF extracts 6 table rows with numbers", _sample)

def _outputs():
    rows, other = extract(SAMPLE)
    with tempfile.TemporaryDirectory() as d:
        xlsx, csv_path = Path(d) / "out.xlsx", Path(d) / "out.csv"
        write_xlsx(rows, other, xlsx)
        write_csv(rows, csv_path)
        from openpyxl import load_workbook
        wb = load_workbook(xlsx)
        ws = wb["البيانات"]
        assert ws["A1"].value == "Item" and ws["D2"].value == 65000
        assert "نص إضافي" in wb.sheetnames
        assert "Basmati Rice 5kg,10,6500,65000" in csv_path.read_text(encoding="utf-8-sig")
ok("xlsx (RTL, styled header, 2 sheets) and csv outputs", _outputs)

print(f"\n{passed}/4 tests passed")

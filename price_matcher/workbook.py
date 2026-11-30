"""Read reference products and write results.

Two input formats:
- the price-collection workbook (reference rows + "STORE EVIDENCE" section)
- a simple CSV: code,title,brand,group,spec,pack

The original workbook is never modified; results go to a copy.
"""
from __future__ import annotations

import csv
import re
from pathlib import Path

import openpyxl

from .models import MatchResult, Reference

VAT_VALUES = ("Included", "Excluded", "Unknown")
CONVERSION_HINT = re.compile(r"conversion|per pack|pcs per|sells per|pack size", re.I)


def evidence_status(res: MatchResult) -> str:
    """Our result -> the workbook's "Match status" dropdown value."""
    if res.status == "matched":
        return "Exact match"
    if res.status == "uncertain":
        return "Needs review"
    if res.status == "blocked":
        return "Blocked"
    if res.status == "no match":
        return "No exact match" if res.product else "Not sold"
    return "Not checked"  # errors: nothing was observed


def availability_value(text: str) -> str:
    """Store wording -> the workbook's "Availability" dropdown value."""
    t = (text or "").lower()
    if t.startswith(("not in stock", "out of stock")):
        return "Out of stock"
    if t.startswith(("in stock", "limited")):
        return "In stock"
    if t.startswith(("on order", "pre-order")):
        return "On order"
    return "Unknown"


def invalid_cells(ws) -> list[tuple[str, str]]:
    """Cells whose value is not in their list-type data validation."""
    bad = []
    for dv in ws.data_validations.dataValidation:
        if dv.type != "list" or not (dv.formula1 or "").startswith('"'):
            continue
        allowed = set(dv.formula1.strip('"').split(","))
        for rng in dv.sqref.ranges:
            for row in ws.iter_rows(min_row=rng.min_row, max_row=rng.max_row,
                                    min_col=rng.min_col, max_col=rng.max_col):
                for cell in row:
                    if cell.value not in (None, "") and str(cell.value) not in allowed:
                        bad.append((cell.coordinate, str(cell.value)))
    return bad


def _clean_brand(v) -> str:
    v = (v or "").strip()
    return "" if v.lower() in ("unverified", "unknown", "-") else v


def _clean_pack(v) -> str:
    v = (v or "").strip()
    return "" if v.lower().startswith("unspecified") else v


def read_csv(path: str | Path) -> list[Reference]:
    with open(path, newline="", encoding="utf-8-sig") as f:
        return [
            Reference(r["code"], r["title"], _clean_brand(r.get("brand")), r.get("group", ""),
                      r.get("spec", ""), _clean_pack(r.get("pack")), i)
            for i, r in enumerate(csv.DictReader(f), 2)
        ]


class PriceWorkbook:
    def __init__(self, path: str | Path):
        self.wb = openpyxl.load_workbook(path)
        self.ws = self.wb.worksheets[0]
        ws = self.ws
        self.header_row = next(r for r in range(1, 60) if ws.cell(r, 1).value == "Our product code")
        self.headers = {ws.cell(self.header_row, c).value: c for c in range(1, ws.max_column + 1)
                        if ws.cell(self.header_row, c).value}
        self.evidence_header = next(
            r for r in range(self.header_row + 1, ws.max_row + 1)
            if ws.cell(r, 1).value == "Our product code")
        self.ev_cols = {ws.cell(self.evidence_header, c).value: c for c in range(1, 14)}
        self._evidence_index = {
            (ws.cell(r, 1).value, ws.cell(r, 2).value): r
            for r in range(self.evidence_header + 1, ws.max_row + 1) if ws.cell(r, 1).value
        }

    def references(self) -> list[Reference]:
        ws, h = self.ws, self.headers
        refs = []
        for r in range(self.header_row + 1, self.evidence_header):
            code = ws.cell(r, 1).value
            if not (isinstance(code, str) and code.startswith("EH24-")):
                continue
            refs.append(Reference(
                code=code,
                title=ws.cell(r, h["Original product title (Estonian)"]).value or "",
                brand=_clean_brand(ws.cell(r, h["Brand reference"]).value),
                group=ws.cell(r, h["Product group"]).value or "",
                spec=ws.cell(r, h["Additional exact specification"]).value or "",
                pack=_clean_pack(ws.cell(r, h["Price for this pack"]).value),
                row=r,
            ))
        return refs

    def write(self, ref: Reference, store_name: str, store_code: str, res: MatchResult) -> None:
        ws, h, e = self.ws, self.headers, self.ev_cols
        p = res.product
        if res.status == "matched" and p:
            for kind, val in (("Regular", p.regular), ("Sale", p.sale), ("Loyalty", p.loyalty)):
                col = h.get(f"{store_code} {kind} EUR")
                if col and val is not None:
                    ws.cell(ref.row, col, val)
            img_col = h.get("Direct product image URL")
            if img_col and p.image and not ws.cell(ref.row, img_col).value:
                ws.cell(ref.row, img_col, p.image)

        r = self._evidence_index.get((ref.code, store_name))
        if not r:
            return
        ws.cell(r, e["Match status"], evidence_status(res))
        conversion = [x for x in res.reasons if CONVERSION_HINT.search(x)]
        notes = [x for x in res.reasons if x not in conversion]
        if p and res.status in ("matched", "uncertain"):
            ws.cell(r, e["Store SKU"], p.sku or None)
            ws.cell(r, e["Store product EAN/GTIN"], p.ean or None)
            ws.cell(r, e["Store product page URL"], p.url)
            ws.cell(r, e["Store image URL"], p.image or None)
            ws.cell(r, e["Observed at (UTC, ISO 8601)"], p.observed_at)
            ws.cell(r, e["VAT status"], p.vat if p.vat in VAT_VALUES else "Unknown")
            ws.cell(r, e["Availability"], availability_value(p.availability))
            ws.cell(r, e["Store selling unit"], p.unit or None)
            evidence = [f"Reference pack: {ref.pack or 'unspecified'}; "
                        f"store price per {p.unit or 'unknown unit'}"]
            ws.cell(r, e["Pack conversion evidence"], "; ".join(evidence + conversion))
            if p.notes:
                notes.append(p.notes)
            if res.status == "uncertain":
                notes.append(f"candidate: {p.name}; regular {p.regular}, sale {p.sale}")
        elif p:
            notes.append(f"closest: {p.name} ({p.url})")
            notes += conversion
        else:
            notes += conversion
        ws.cell(r, e["Notes / condition differences"], "; ".join(notes) or None)

    def save(self, path: str | Path) -> None:
        self.wb.save(path)

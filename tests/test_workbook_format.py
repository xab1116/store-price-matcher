"""The filled workbook must use the client's own dropdown values.
Written before the code. Allowed values copied from the client's workbook."""
from pathlib import Path

import pytest
from openpyxl.worksheet.datavalidation import DataValidation

from price_matcher.models import MatchResult, Reference, StoreProduct
from price_matcher.stores.bauhof import Bauhof
from price_matcher.stores.puumarket import Puumarket
from price_matcher.workbook import PriceWorkbook, availability_value, evidence_status, invalid_cells
from tests.test_store_contract import make_workbook

MATCH = ["Not checked", "Exact match", "Not sold", "No exact match", "Blocked", "Needs review"]
AVAIL = ["In stock", "Out of stock", "On order", "Unknown"]
VAT = ["Included", "Excluded", "Unknown"]
FIX = Path(__file__).parent / "fixtures"


def product(**kw):
    base = dict(store="Bauhof", url="https://shop.test/p", name="TSEMENT 25KG", sku="1", regular=9.72,
                sale=6.8, unit="pc", availability="in stock (online)", vat="Included",
                observed_at="2026-11-30T00:00:00+00:00")
    base.update(kw)
    return StoreProduct(**base)


# --- mapping to dropdown values -----------------------------------------------

@pytest.mark.parametrize("result, expected", [
    (MatchResult("matched", 100, product()), "Exact match"),
    (MatchResult("uncertain", 80, product()), "Needs review"),
    (MatchResult("no match", 40, product(), ["pack differs"]), "No exact match"),
    (MatchResult("no match", 0, None, ["no search results"]), "Not sold"),
    (MatchResult("blocked", 0, None, ["robots.txt disallows"]), "Blocked"),
    (MatchResult("error", 0, None, ["timeout"]), "Not checked"),
])
def test_match_status_values(result, expected):
    assert evidence_status(result) == expected
    assert expected in MATCH


@pytest.mark.parametrize("text, expected", [
    ("in stock (online)", "In stock"), ("in stock", "In stock"), ("limited", "In stock"),
    ("on order", "On order"), ("pre-order", "On order"),
    ("not in stock online", "Out of stock"), ("out of stock", "Out of stock"),
    ("", "Unknown"), ("unknown", "Unknown"), ("something new", "Unknown"),
])
def test_availability_values(text, expected):
    assert availability_value(text) == expected


def test_stores_state_vat_included_from_their_terms():
    b = Bauhof.parse_product((FIX / "bauhof_campaign.html").read_text(encoding="utf-8"), "https://x")
    p = Puumarket.parse_product((FIX / "puumarket_single.html").read_text(encoding="utf-8"), "https://x")
    assert b.vat == "Included" and p.vat == "Included"


# --- writing ----------------------------------------------------------------------

def client_like_workbook(tmp_path):
    """Synthetic workbook with the client's dropdowns on the evidence columns."""
    import openpyxl
    path = tmp_path / "book.xlsx"
    make_workbook(path, ["Bauhof", "Puumarket"], ["BH", "PM"])
    wb = openpyxl.load_workbook(path)
    ws = wb.active
    for col, values in (("H", VAT), ("I", AVAIL), ("J", MATCH)):
        dv = DataValidation(type="list", formula1='"' + ",".join(values) + '"')
        dv.add(f"{col}21:{col}40")
        ws.add_data_validation(dv)
    wb.save(path)
    return PriceWorkbook(path)


def ref(pack="25 kg"):
    return Reference("EH24-000002", "Tsement 25kg", "", "Mixes", "", pack, 13)


@pytest.mark.parametrize("result", [
    MatchResult("matched", 100, product()),
    MatchResult("uncertain", 70, product(availability="on order"), ["MPa not stated by store"]),
    MatchResult("no match", 40, product(availability="not in stock online"), ["pack differs"]),
    MatchResult("no match", 0, None, ["no search results"]),
    MatchResult("blocked", 0, None, ["HTTP 403"]),
])
def test_written_values_pass_the_workbooks_own_dropdowns(tmp_path, result):
    book = client_like_workbook(tmp_path)
    book.write(ref(), "Bauhof", "BH", result)
    assert invalid_cells(book.ws) == []


def test_invalid_cells_reports_bad_values(tmp_path):
    book = client_like_workbook(tmp_path)
    book.ws["J21"] = "Matched"  # not in the dropdown
    assert invalid_cells(book.ws) == [("J21", "Matched")]


def test_evidence_row_contents(tmp_path):
    book = client_like_workbook(tmp_path)
    book.write(ref(), "Bauhof", "BH", MatchResult("matched", 100, product()))
    ws = book.ws
    assert ws["J21"].value == "Exact match"
    assert ws["I21"].value == "In stock"
    assert ws["H21"].value == "Included"
    assert "25 kg" in ws["L21"].value and "pc" in ws["L21"].value  # pack conversion evidence


def test_pack_conversion_reasons_go_to_column_l(tmp_path):
    book = client_like_workbook(tmp_path)
    res = MatchResult("uncertain", 90, product(unit="kg"),
                      ["store sells per kg; reference is 25 kg (conversion needed)"])
    book.write(ref(), "Bauhof", "BH", res)
    assert "conversion needed" in book.ws["L21"].value


def test_blocked_store_row(tmp_path):
    book = client_like_workbook(tmp_path)
    book.write(ref(), "Puumarket", "PM", MatchResult("blocked", 0, None, ["HTTP 403 from store"]))
    assert book.ws["J22"].value == "Blocked"
    assert "403" in book.ws["M22"].value
    assert book.ws["I22"].value is None  # nothing observed, nothing claimed


def test_vat_not_stated_by_store_is_written_as_unknown(tmp_path):
    book = client_like_workbook(tmp_path)
    book.write(ref(), "Bauhof", "BH", MatchResult("matched", 100, product(vat="")))
    assert book.ws["H21"].value == "Unknown"

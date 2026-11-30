"""Every store adapter must look the same to the rest of the tool,
so adding a store is one new file. Written before the second store existed."""
import inspect

import openpyxl
import pytest

from price_matcher.models import MatchResult, Reference, StoreProduct
from price_matcher.stores import STORES
from price_matcher.workbook import PriceWorkbook

# names and column codes used by the client's price-collection workbook
WORKBOOK_STORES = {"bauhof": ("Bauhof", "BH"), "puumarket": ("Puumarket", "PM")}


def test_registered_stores():
    assert set(WORKBOOK_STORES) <= set(STORES)


@pytest.mark.parametrize("key", sorted(WORKBOOK_STORES))
def test_store_names_match_workbook(key):
    assert (STORES[key].name, STORES[key].code) == WORKBOOK_STORES[key]


@pytest.mark.parametrize("key", sorted(STORES))
def test_adapter_interface(key):
    cls = STORES[key]
    for method in ("search", "product", "catalog_urls", "parse_product"):
        assert callable(getattr(cls, method, None)), f"{key} lacks {method}"
    assert isinstance(inspect.getattr_static(cls, "parse_product"), staticmethod)


def make_workbook(path, store_names, codes):
    wb = openpyxl.Workbook()
    ws = wb.active
    headers = ["Our product code", "Original product title (Estonian)", "Brand reference", "Product group",
               "Additional exact specification", "Price for this pack", "Product photo (insert)",
               "Direct product image URL"]
    for code in codes:
        headers += [f"{code} Regular EUR", f"{code} Sale EUR", f"{code} Loyalty EUR", f"{code} Quote EUR"]
    for c, h in enumerate(headers, 1):
        ws.cell(12, c, h)
    for c, v in enumerate(["EH24-000002", "Pruss kuivatatud 50x100x5700mm", "Unverified", "Timber",
                           None, "1 linear m"], 1):
        ws.cell(13, c, v)
    ev = ["Our product code", "Store", "Store SKU", "Store product EAN/GTIN", "Store product page URL",
          "Store image URL", "Observed at (UTC, ISO 8601)", "VAT status", "Availability", "Match status",
          "Store selling unit", "Pack conversion evidence", "Notes / condition differences"]
    for c, h in enumerate(ev, 1):
        ws.cell(20, c, h)
    for i, name in enumerate(store_names):
        ws.cell(21 + i, 1, "EH24-000002")
        ws.cell(21 + i, 2, name)
        ws.cell(21 + i, 10, "Not checked")
    wb.save(path)


def test_second_store_fills_its_own_columns(tmp_path):
    path = tmp_path / "book.xlsx"
    make_workbook(path, ["Bauhof", "Puumarket"], ["BH", "PM"])
    book = PriceWorkbook(path)
    (ref,) = book.references()
    product = StoreProduct("Puumarket", "https://puumarket.ee/toode/x/", "Pruss kuivatatud 50x100x5700mm",
                           sku="19868-119286", regular=2.83, sale=2.26, unit="linear m",
                           availability="in stock", observed_at="2026-11-30T00:00:00+00:00")
    book.write(ref, "Puumarket", "PM", MatchResult("matched", 100, product))
    ws = book.ws
    h = {ws.cell(12, c).value: c for c in range(1, ws.max_column + 1)}
    assert ws.cell(13, h["PM Regular EUR"]).value == 2.83
    assert ws.cell(13, h["PM Sale EUR"]).value == 2.26
    assert ws.cell(13, h["BH Regular EUR"]).value is None  # other store untouched
    assert ws.cell(22, 2).value == "Puumarket" and ws.cell(22, 10).value == "Exact match"
    assert ws.cell(22, 3).value == "19868-119286"
    assert ws.cell(21, 10).value == "Not checked"  # Bauhof row untouched


def test_reference_reader_keeps_linear_metre_pack(tmp_path):
    path = tmp_path / "book.xlsx"
    make_workbook(path, ["Puumarket"], ["PM"])
    (ref,) = PriceWorkbook(path).references()
    assert ref == Reference("EH24-000002", "Pruss kuivatatud 50x100x5700mm", "", "Timber", "",
                            "1 linear m", 13)

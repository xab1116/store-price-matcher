"""Crawl statistics and the end-to-end milestone run. Written before the code."""
import csv
import json

import openpyxl

from price_matcher.__main__ import catalog_stats, run_milestone
from price_matcher.models import StoreProduct
from price_matcher.workbook import PriceWorkbook
from tests.test_store_contract import make_workbook


class FakeFetcher:
    requests_made = 120
    bytes_downloaded = 5 * 2**20
    cache_hits = 0


def sp(name, regular, sale=None, size="", brand="", unit="linear m"):
    return StoreProduct("Puumarket", f"https://puumarket.ee/toode/{name}/", name, brand=brand,
                        regular=regular, sale=sale, size=size, unit=unit, vat="Included",
                        availability="in stock", observed_at="2026-11-29T17:00:00+00:00")


PRODUCTS = [sp("Pruss kuivatatud 50x100x5700mm", 2.83, 2.26), sp("Aiamaja Britta 17,5m2", 2999.0),
            sp("Liim Fix-All Turbo 600ml", None)]


def test_catalog_stats():
    s = catalog_stats("Puumarket", urls=["a", "b", "c", "d"], products=PRODUCTS,
                      failed=[("d", "HTTP 404")], seconds=7.5, fetcher=FakeFetcher(),
                      started="2026-11-29T16:00:00Z", finished="2026-11-29T16:00:07Z")
    assert s == {"store": "Puumarket", "urls_listed": 4, "pages_read": 3, "failed": [["d", "HTTP 404"]],
                 "with_price": 2, "with_sale": 1, "price_on_request": 0, "crawl_seconds": 7.5,
                 "requests": 120,
                 "bytes": 5 * 2**20, "cache_hits": 0,
                 "started_at": "2026-11-29T16:00:00Z", "finished_at": "2026-11-29T16:00:07Z"}


def test_run_milestone_end_to_end(tmp_path):
    book_path = tmp_path / "client.xlsx"
    make_workbook(book_path, ["Bauhof", "Puumarket"], ["BH", "PM"])  # ref: Pruss 50x100x5700, 1 linear m
    stats = catalog_stats("Puumarket", ["a", "b", "c"], PRODUCTS, [], 3.0, FakeFetcher(),
                          "2026-11-29T16:00:00Z", "2026-11-29T16:00:03Z")
    out = tmp_path / "out"
    run_milestone(PriceWorkbook(book_path), "Puumarket", "PM", PRODUCTS, stats, out)

    ws = openpyxl.load_workbook(out / "price-collection-filled.xlsx").active
    h = {ws.cell(12, c).value: c for c in range(1, ws.max_column + 1)}
    assert ws.cell(13, h["PM Regular EUR"]).value == 2.83
    assert ws.cell(13, h["PM Sale EUR"]).value == 2.26
    assert ws.cell(13, h["BH Regular EUR"]).value is None
    assert ws.cell(22, 10).value == "Exact match"  # Puumarket evidence row
    assert ws.cell(21, 10).value == "Not checked"  # Bauhof untouched

    rows = list(csv.DictReader(open(out / "matches.csv", encoding="utf-8-sig")))
    assert rows[0]["code"] == "EH24-000002" and rows[0]["status"] == "Exact match"
    report = (out / "report.md").read_text(encoding="utf-8")
    assert "Milestone 1 report: Puumarket" in report and "Exact match (prices filled): 1" in report
    assert json.loads((out / "catalog_stats.json").read_text())["urls_listed"] == 3
    assert not (tmp_path / "client.xlsx").read_bytes() == (out / "price-collection-filled.xlsx").read_bytes()


def test_needs_review_rows_carry_no_prices(tmp_path):
    book_path = tmp_path / "client.xlsx"
    make_workbook(book_path, ["Puumarket"], ["PM"])  # reference is priced per linear metre
    per_piece = [sp("Pruss kuivatatud 50x100x5700mm", 2.83, 2.26, unit="pc")]  # store sells per piece
    stats = catalog_stats("Puumarket", ["a"], per_piece, [], 1.0, FakeFetcher(), "s", "f")
    out = tmp_path / "out"
    run_milestone(PriceWorkbook(book_path), "Puumarket", "PM", per_piece, stats, out)
    (row,) = list(csv.DictReader(open(out / "matches.csv", encoding="utf-8-sig")))
    assert row["status"] == "Needs review"
    assert row["regular"] == "" and row["sale"] == ""


def test_catalog_stats_count_price_on_request():
    quote = sp("PC kihtplastiku sileplaat 6mm", None)
    quote.notes = "Price on request (Küsi pakkumist)"
    s = catalog_stats("Puumarket", ["a", "b"], [PRODUCTS[0], quote], [], 1.0, FakeFetcher(), "s", "f")
    assert s["price_on_request"] == 1

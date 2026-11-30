"""Milestone 1 report: one store, full catalog, matched against the client's list.
Written before the code. Only measured numbers; nothing estimated."""
from price_matcher.report import build_milestone_report

CATALOG = {
    "store": "Puumarket",
    "urls_listed": 9169,
    "pages_read": 9160,
    "failed": [["https://puumarket.ee/toode/a/", "HTTP 404"],
               ["https://puumarket.ee/toode/b/", "no product data"]],
    "with_price": 9101,
    "with_sale": 1200,
    "crawl_seconds": 13800,
    "requests": 9185,
    "bytes": 3_221_225_472,  # 3 GiB
    "started_at": "2026-11-29T16:20:00Z",
    "finished_at": "2026-11-29T20:10:00Z",
}


def row(code, status, regular="", sale="", reasons="", store_name=""):
    return {"code": code, "title": f"Title {code}", "status": status, "regular": regular, "sale": sale,
            "loyalty": "", "reasons": reasons, "store_name": store_name, "url": ""}


ROWS = [
    row("EH24-1", "Exact match", 2.83, 2.26),
    row("EH24-2", "Needs review", reasons="MPa not stated by store", store_name="Kergplokk CLASSIC 100"),
    row("EH24-3", "No exact match", reasons="pack differs", store_name="Tsement valge 5kg"),
    row("EH24-4", "Not sold", reasons="no similar product in the store catalog"),
    row("EH24-5", "Exact match", 44.95),
]


def report():
    return build_milestone_report(CATALOG, ROWS, match_seconds=12.5)


def test_catalog_section():
    t = report()
    assert "Product URLs listed in sitemaps: 9,169" in t
    assert "Product pages read: 9,160" in t
    assert "Pages that failed: 2" in t
    assert "Products with a price: 9,101" in t
    assert "Products with a sale price: 1,200" in t


def test_matching_section():
    t = report()
    assert "Reference products: 5" in t
    assert "Exact match (prices filled): 2" in t
    assert "Needs review: 1" in t
    assert "No exact match: 1" in t
    assert "Not sold: 1" in t
    assert "Prices collected: 3" in t


def test_runtime_and_operating_cost_are_measured():
    t = report()
    assert "Crawl runtime: 3 h 50 min" in t
    assert "Matching runtime: 12.5 s" in t
    assert "HTTP requests: 9,185" in t
    assert "Data downloaded: 3.0 GiB" in t
    assert "2026-11-29T16:20:00Z" in t and "2026-11-29T20:10:00Z" in t
    assert "€" not in t  # no invented money figures


def test_missing_records_list_every_unmatched_product_and_failed_page():
    t = report()
    assert "EH24-2 | Needs review | Kergplokk CLASSIC 100 | MPa not stated by store" in t
    assert "EH24-4 | Not sold |  | no similar product in the store catalog" in t
    assert "EH24-1 |" not in t.split("## Missing records")[1]
    assert "https://puumarket.ee/toode/a/ | HTTP 404" in t


def test_report_shows_price_on_request():
    stats = dict(CATALOG, price_on_request=48)
    assert "Products with price on request only: 48" in build_milestone_report(stats, ROWS, 1.0)

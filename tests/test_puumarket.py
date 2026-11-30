"""Puumarket (puumarket.ee) adapter. Written before the adapter existed."""
from datetime import date
from pathlib import Path

import pytest

from price_matcher.stores.puumarket import Puumarket

FIX = Path(__file__).parent / "fixtures"
URL = "https://puumarket.ee/toode/x/"


def parse(name, today=date(2026, 11, 30), html=None):
    html = html or (FIX / name).read_text(encoding="utf-8")
    return Puumarket.parse_product(html, URL, today=today)


# --- product pages ----------------------------------------------------------

def test_sale_and_list_price():
    p = parse("puumarket_sale.html")
    assert p.store == "Puumarket"
    assert p.name == "Pruss kuivatatud 50x100x5700mm"
    assert p.sku == "19868-119286"
    assert p.regular == 2.83  # the ListPrice
    assert p.sale == 2.26
    assert p.loyalty is None
    assert p.unit == "linear m"
    assert p.availability == "in stock"
    assert p.category == "Tooted > Saematerjal"
    assert p.image == "https://cdn.puumarket.ee/product-images/1200x1200/pruss.jpg"
    assert "Kvaliteediklass" in p.specs  # description is kept for matching
    assert p.observed_at.startswith("20")


def test_expired_sale_is_not_a_current_price():
    p = parse("puumarket_sale.html", today=date(2026, 12, 16))
    assert p.sale is None
    assert p.regular == 2.83
    assert "ended 2026-12-15" in p.notes


def test_sale_valid_on_its_last_day():
    assert parse("puumarket_sale.html", today=date(2026, 12, 15)).sale == 2.26


def test_sale_dates_use_estonian_time():
    # 22:30 UTC on 29 Nov is already 00:30 on 30 Nov in Tallinn (UTC+2):
    # a sale "valid through 2026-11-29" has ended there.
    from datetime import datetime, timezone

    from price_matcher.stores.puumarket import store_today
    assert store_today(datetime(2026, 11, 29, 22, 30, tzinfo=timezone.utc)) == date(2026, 11, 30)
    assert store_today(datetime(2026, 11, 29, 21, 30, tzinfo=timezone.utc)) == date(2026, 11, 29)
    # summer time is UTC+3
    assert store_today(datetime(2026, 7, 1, 21, 30, tzinfo=timezone.utc)) == date(2026, 7, 2)


def test_single_price_is_regular():
    p = parse("puumarket_single.html")
    assert p.regular == 16.55 and p.sale is None
    assert p.unit == "bag"
    assert p.availability == "on order"
    assert p.ean == "4740396000418"


def test_brand_size_and_ean_from_attribute_list():
    p = parse("puumarket_block.html")
    assert p.brand == "Bauroc"  # "Kaubamärk"
    assert p.size == "200 × 200 × 600 mm"  # "Mõõtmed (tk)": size of one piece
    assert p.ean == "4742213002001"  # "GTIN", when the structured data has none


def test_structured_ean_wins_and_bag_size_is_not_product_size():
    p = parse("puumarket_single.html")
    assert p.ean == "4740396000418"
    assert p.size == ""  # "Mõõtmed (kott)" is the bag, not the product
    assert p.brand == ""  # no "Kaubamärk" row


def test_block_without_size_in_title_matches_end_to_end():
    from price_matcher.matcher import compare
    from price_matcher.models import Reference
    ref = Reference("EH24-T", "Plokk Bauroc Classic 200x200x600mm", "Bauroc", "Masonry", "", "1 pc")
    result = compare(ref, parse("puumarket_block.html"))
    assert result.status == "matched", result.reasons


def test_attribute_rows_are_kept_and_minimum_order_noted():
    p = parse("puumarket_single.html")
    assert "Miinimum tellimiskogus: 60 tk" in p.specs
    assert "Ühikuid alusel: 60 tk" in p.specs
    assert "Minimum order 60 pc" in p.notes


def test_no_minimum_order_note_when_one_piece_or_missing():
    assert "Minimum order" not in parse("puumarket_sale.html").notes
    html = (FIX / "puumarket_single.html").read_text(encoding="utf-8")
    html = html.replace("Miinimum tellimiskogus</dt><dd class=\"col-sm-8 mb-0\">60 tk",
                        "Miinimum tellimiskogus</dt><dd class=\"col-sm-8 mb-0\">1 tk")
    assert "1 tk" in html
    assert "Minimum order" not in parse("", html=html).notes


@pytest.mark.parametrize("store_unit, unit", [
    ("TK", "pc"), ("JM", "linear m"), ("KOTT", "bag"), ("PAKK", "pack"),
    ("M2", "m²"), ("RULL", "roll"), ("KG", "kg"), ("LEHT", "sheet"),
])
def test_units(store_unit, unit):
    html = (FIX / "puumarket_single.html").read_text(encoding="utf-8")
    html = html.replace('"unitText":"KOTT"', f'"unitText":"{store_unit}"')
    assert parse("", html=html).unit == unit


def test_page_without_product_data_raises():
    with pytest.raises(ValueError):
        parse("", html="<html><body>Not a product</body></html>")


# --- discovery ----------------------------------------------------------------

class FakeFetcher:
    def __init__(self, pages):
        self.pages = pages
        self.calls = []

    def get(self, url):
        self.calls.append(url)
        return url, self.pages[url]


def sitemap(*slugs):
    urls = "".join(f"<url><loc>https://puumarket.ee/{s}</loc></url>" for s in slugs)
    return f"<urlset>{urls}</urlset>"


@pytest.fixture
def store():
    pages = {
        "https://puumarket.ee/sitemap_index.xml": (
            "<sitemapindex>"
            "<sitemap><loc>https://puumarket.ee/post-sitemap.xml</loc></sitemap>"
            "<sitemap><loc>https://puumarket.ee/product-sitemap.xml</loc></sitemap>"
            "<sitemap><loc>https://puumarket.ee/product-sitemap2.xml</loc></sitemap>"
            "</sitemapindex>"),
        "https://puumarket.ee/product-sitemap.xml": sitemap(
            "tooted/", "toode/pruss-kuivatatud-50x100x5700mm/", "toode/pruss-kuivatatud-50x150x5700mm/",
            "toode/tsement-valge-25kg/"),
        "https://puumarket.ee/product-sitemap2.xml": sitemap(
            "toode/parandussegu-bauroc-20kg-talvine/", "toode/pruss-kuivatatud-50x100x5700mm/"),
    }
    return Puumarket(FakeFetcher(pages))


def test_catalog_urls_are_unique_products_only(store):
    urls = store.catalog_urls()
    assert urls == [
        "https://puumarket.ee/toode/pruss-kuivatatud-50x100x5700mm/",
        "https://puumarket.ee/toode/pruss-kuivatatud-50x150x5700mm/",
        "https://puumarket.ee/toode/tsement-valge-25kg/",
        "https://puumarket.ee/toode/parandussegu-bauroc-20kg-talvine/",
    ]
    assert "https://puumarket.ee/post-sitemap.xml" not in store.f.calls


def test_search_ranks_by_title_and_size(store):
    urls = store.search("Pruss kuivatatud 50x100x5700mm")
    assert urls[0] == "https://puumarket.ee/toode/pruss-kuivatatud-50x100x5700mm/"
    assert "https://puumarket.ee/toode/tsement-valge-25kg/" not in urls


def test_search_prefers_exact_size_over_sitemap_order(store):
    # the wrong size comes first in the sitemap; ranking must still pick the right one
    assert store.search("Pruss kuivatatud 50x150x5700mm")[0] == (
        "https://puumarket.ee/toode/pruss-kuivatatud-50x150x5700mm/")


def test_search_drops_unrelated_products(store):
    assert store.search("Kipsplaat Knauf 12.5mm") == []


def test_search_reads_sitemaps_only_once(store):
    store.search("Tsement valge 25kg")
    store.search("Parandussegu bauroc 20kg")
    assert len(store.f.calls) == 3  # index + 2 product sitemaps, then reused


def test_quote_only_product_has_no_price_and_says_why():
    # live page shows "Küsi pakkumist" (ask for a quote) and no offer data
    p = parse("puumarket_quote.html")
    assert p.regular is None and p.sale is None
    assert "Price on request" in p.notes
    assert p.availability == "unknown"


def test_stock_by_department_is_noted():
    # live page: Pärnu 54 tk, the other departments "Tellitav" (on order), delivery 2-5 working days
    p = parse("puumarket_block.html")
    assert "In stock at: Pärnu (54 tk)" in p.notes
    assert "On order at: Mustamäe, Männiku, Rakvere, Tartu" in p.notes
    assert "Delivery: 2-5 tööpäeva" in p.notes


def test_no_department_rows_no_stock_note():
    assert "In stock at" not in parse("puumarket_sale.html").notes

"""Parser tests on small hand-written pages that copy Bauhof's markup structure."""
from pathlib import Path

from price_matcher.stores.bauhof import Bauhof

FIX = Path(__file__).parent / "fixtures"


def parse(name):
    return Bauhof.parse_product((FIX / name).read_text(encoding="utf-8"), "https://www.bauhof.ee/et/p/1/x")


def test_campaign_layout():
    p = parse("bauhof_campaign.html")
    assert p.name == "PLOKK BAUROC CLASSIC 200X200X600MM"
    assert p.brand == "Bauroc" and p.sku == "012999" and p.ean == "4742213002001"
    assert p.sale == 3.39 and p.regular == 5.59  # regular comes from structured data
    assert p.unit == "pc"
    assert p.category == "Üldehitus > Plokid, kivid ja tarvikud"
    assert p.availability == "in stock (online)"
    assert p.image.endswith("012999.jpg")


def test_structured_price_below_sale_is_not_used_as_regular():
    html = (FIX / "bauhof_campaign.html").read_text(encoding="utf-8")
    html = html.replace('"lowPrice":5.59', '"lowPrice":2.00')
    p = Bauhof.parse_product(html, "https://www.bauhof.ee/et/p/1/x")
    assert p.sale == 3.39 and p.regular is None
    assert "Regular price not shown" in p.notes


def test_eshop_price_layout():
    p = parse("bauhof_eshop.html")
    # "E-hind sisselogitud kliendile" = price for logged-in customers: an account
    # price, so it belongs in Loyalty, not Sale (checked against the live page).
    assert p.regular == 9.99 and p.unit == "pc"
    assert p.loyalty == 6.99 and p.sale is None
    assert "logged-in" in p.notes
    assert "5 MPa" in p.specs
    assert p.brand == "Fibo"  # from the specification table


def test_plain_price_layout():
    p = parse("bauhof_plain.html")
    assert p.regular == 2.99 and p.sale is None and p.unit == "pc"
    assert p.availability == "not in stock online"
    assert p.image == ""  # placeholder image is ignored

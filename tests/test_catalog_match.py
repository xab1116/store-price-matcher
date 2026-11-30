"""Matching the client's products against a store's full downloaded catalog.
Written before the code."""
import json

import requests

from price_matcher.catalog import CatalogIndex, load_catalog, match_catalog
from price_matcher.fetcher import Fetcher
from price_matcher.models import Reference, StoreProduct


def sp(name, brand="Bauroc", size="", unit="pc", regular=2.3, url=None):
    return StoreProduct("Puumarket", url or f"https://puumarket.ee/toode/{name.lower().replace(' ', '-')}/",
                        name, brand=brand, size=size, unit=unit, regular=regular, vat="Included",
                        availability="in stock")


CATALOG = [
    sp("Kergplokk CLASSIC 300", size="200 × 300 × 600 mm", regular=6.35),
    sp("Kergplokk CLASSIC 200", size="200 × 200 × 600 mm", regular=4.2),
    sp("Kergplokk CLASSIC 100", size="200 × 100 × 600 mm", regular=2.3),
    sp("Kergplokk ACOUSTIC 100", size="200 × 100 × 600 mm", regular=2.55),
    sp("Tsement valge 25kg", brand="Uninaks", unit="bag", regular=16.55),
    sp("Aiamaja Britta 17,5m2", brand="", regular=2999.0),
]
CLASSIC_100 = Reference("EH24-000003", "bauroc CLASSIC kergplokk 100x200x600", "Bauroc", "Masonry",
                        "", "1 pc")


def test_load_catalog_round_trip(tmp_path):
    path = tmp_path / "products.json"
    path.write_text(json.dumps([p.to_dict() for p in CATALOG]), encoding="utf-8")
    assert load_catalog(path) == CATALOG


def test_candidates_rank_exact_size_first_using_attribute_size():
    urls = [p.name for p in CatalogIndex(CATALOG).candidates(CLASSIC_100)]
    assert urls[0] == "Kergplokk CLASSIC 100"
    assert "Aiamaja Britta 17,5m2" not in urls
    assert "Tsement valge 25kg" not in urls


def test_candidates_limit():
    assert len(CatalogIndex(CATALOG).candidates(CLASSIC_100, limit=2)) == 2


def test_match_catalog_results():
    refs = [CLASSIC_100,
            Reference("EH24-000099", "Kipsplaat Knauf GKB 12,5x1200x2600", "Knauf", "Boards", "", "1 pc")]
    results = dict((r.code, res) for r, res in match_catalog(refs, CATALOG))
    assert results["EH24-000003"].status == "matched"
    assert results["EH24-000003"].product.name == "Kergplokk CLASSIC 100"
    assert results["EH24-000099"].status == "no match"
    assert results["EH24-000099"].product is None  # nothing similar: "Not sold"


def test_match_catalog_never_picks_other_model_with_same_size():
    acoustic = Reference("EH24-000012", "Kergplokk Bauroc Acoustic 100x200x600mm", "Bauroc", "Masonry",
                         "", "1 pc")
    (_, res), = match_catalog([acoustic], CATALOG)
    assert res.status == "matched" and res.product.name == "Kergplokk ACOUSTIC 100"


# --- operating cost: data downloaded -------------------------------------------

class FakeResponse(requests.Response):
    def __init__(self, status, text=""):
        super().__init__()
        self.status_code = status
        self._content = text.encode()
        self.encoding = "utf-8"


def test_fetcher_counts_bytes_downloaded(monkeypatch):
    f = Fetcher(min_delay=0)
    pages = {"https://s.test/robots.txt": "User-agent: *\nAllow: /\n", "https://s.test/p": "x" * 1000}
    monkeypatch.setattr(f.session, "get", lambda url, **kw: FakeResponse(200, pages[url]))
    f.get("https://s.test/p")
    assert f.bytes_downloaded >= 1000

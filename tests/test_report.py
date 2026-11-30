from price_matcher.report import build_report
from price_matcher.stores.bauhof import Bauhof


def row(code, title, status, regular="", sale="", reasons=""):
    return {"code": code, "title": title, "status": status,
            "regular": regular, "sale": sale, "reasons": reasons}


ROWS = [
    row("EH24-1", "Block A", "matched", 5.59, 3.39),
    row("EH24-2", "Block B", "uncertain", reasons="MPa not stated by store"),
    row("EH24-3", "Cement C", "no match", reasons="pack differs"),
    row("EH24-4", "Mortar D", "matched", 9.99),
]


def report(**kw):
    args = dict(store="Bauhof", rows=ROWS, pages_read=7, requests=20, cache_hits=3, runtime_s=120)
    args.update(kw)
    return build_report(**args)


def test_counts():
    text = report()
    assert "Reference products processed: 4" in text
    assert "Matched (prices filled): 2" in text
    assert "Uncertain (left blank, needs a person): 1" in text
    assert "Not found: 1" in text
    assert "Prices collected: 3" in text  # 5.59, 3.39, 9.99
    assert "Runtime: 2.0 min" in text


def test_missing_records_are_listed_with_reasons():
    text = report()
    assert "## Missing records" in text
    assert "EH24-2 | Block B | uncertain | MPa not stated by store" in text
    assert "EH24-3 | Cement C | no match | pack differs" in text
    assert "EH24-1 |" not in text


def test_catalog_size():
    assert "Store catalog size: 31,250 products" in report(catalog_size=31250)
    assert "Store catalog size: not measured" in report()


def test_no_rows():
    assert "Reference products processed: 0" in report(rows=[])


class FakeFetcher:
    def __init__(self, pages):
        self.pages = pages

    def get(self, url):
        return url, self.pages[url]


def test_catalog_urls_are_unique_product_pages():
    index = ("<sitemapindex><sitemap><loc>https://www.bauhof.ee/sitemaps/products-et/sitemap-0.xml</loc></sitemap>"
             "<sitemap><loc>https://www.bauhof.ee/sitemaps/categories-et/sitemap-0.xml</loc></sitemap></sitemapindex>")
    products = ("<urlset><url><loc>https://www.bauhof.ee/et/p/1/a</loc>"
                "<image:image><image:loc>https://media.bauhof.ee/a.jpg</image:loc></image:image></url>"
                "<url><loc>https://www.bauhof.ee/et/p/2/b</loc></url>"
                "<url><loc>https://www.bauhof.ee/et/p/1/a</loc></url></urlset>")
    store = Bauhof(FakeFetcher({
        "https://www.bauhof.ee/sitemap.xml": index,
        "https://www.bauhof.ee/sitemaps/products-et/sitemap-0.xml": products,
    }))
    assert store.catalog_urls() == ["https://www.bauhof.ee/et/p/1/a", "https://www.bauhof.ee/et/p/2/b"]

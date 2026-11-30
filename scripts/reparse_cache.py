"""Re-read a finished crawl's cached pages with the current parser, without new requests.

Each page keeps the time it was downloaded (the cache file's modification time) as
observed_at, and sale end dates are judged against the store's date at that moment.
The crawl's measured runtime, requests and bytes are carried over unchanged.

Usage: python scripts/reparse_cache.py output/pm-catalog output/pm-final
"""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from price_matcher.__main__ import write_products
from price_matcher.fetcher import Fetcher
from price_matcher.stores.puumarket import Puumarket, store_today


def main(crawl_dir: Path, out: Path) -> None:
    cache = crawl_dir / "cache"
    store = Puumarket(Fetcher(cache_dir=cache))
    urls = store.catalog_urls()  # sitemaps are in the cache too
    products, failed = [], []
    for url in urls:
        f = cache / (hashlib.sha256(url.encode()).hexdigest() + ".html")
        if not f.exists():
            failed.append([url, "not in cache"])
            continue
        fetched = datetime.fromtimestamp(f.stat().st_mtime, timezone.utc)
        final, _, html = f.read_text(encoding="utf-8").partition("\n")
        try:
            p = Puumarket.parse_product(html, final, today=store_today(fetched))
        except ValueError as e:
            failed.append([url, f"ValueError: {e}"])
            continue
        p.observed_at = fetched.isoformat(timespec="seconds")
        products.append(p)

    out.mkdir(parents=True, exist_ok=True)
    write_products(products, out)
    stats = json.loads((crawl_dir / "catalog_stats.json").read_text(encoding="utf-8"))
    stats.update({
        "urls_listed": len(urls), "pages_read": len(products), "failed": failed,
        "with_price": sum(1 for p in products if p.regular is not None or p.sale is not None),
        "with_sale": sum(1 for p in products if p.sale is not None),
        "price_on_request": sum(1 for p in products if "Price on request" in p.notes),
        "reparsed_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    })
    (out / "catalog_stats.json").write_text(json.dumps(stats, indent=1), encoding="utf-8")
    print(f"{len(products)} products, {len(failed)} failed, {stats['price_on_request']} price on request")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))

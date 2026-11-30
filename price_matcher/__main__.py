"""Command line.

  python -m price_matcher match --csv examples/reference_sample.csv
  python -m price_matcher match --workbook prices.xlsx --group Masonry --limit 20
  python -m price_matcher catalog --max 200
"""
from __future__ import annotations

import argparse
import csv
import json
import time
from datetime import datetime, timezone
from pathlib import Path

from .catalog import load_catalog, match_catalog
from .fetcher import BlockedByRobots, Fetcher
from .matcher import best_match, search_terms
from .report import build_milestone_report, build_report
from .stores import STORES
from .workbook import PriceWorkbook, evidence_status, invalid_cells, read_csv

PRODUCT_FIELDS = ["store", "name", "brand", "sku", "ean", "regular", "sale", "loyalty", "unit",
                  "category", "availability", "vat", "image", "url", "observed_at", "notes"]


def run_match(args, store, fetcher, out: Path) -> None:
    book = PriceWorkbook(args.workbook) if args.workbook else None
    refs = book.references() if book else read_csv(args.csv)
    if args.group:
        refs = [r for r in refs if r.group.lower() == args.group.lower()]
    refs = refs[: args.limit] if args.limit else refs

    started = time.monotonic()
    product_cache, scraped, rows = {}, [], []
    for i, ref in enumerate(refs, 1):
        candidates = []
        try:
            for term in search_terms(ref):
                urls = store.search(term)
                if urls:
                    break
            for url in urls:
                if url not in product_cache:
                    product_cache[url] = store.product(url)
                    scraped.append(product_cache[url])
                candidates.append(product_cache[url])
        except BlockedByRobots as e:
            print(f"  robots.txt disallows {e}; skipped")
        except Exception as e:  # keep going, record the failure
            print(f"  error on {ref.code}: {e}")
        res = best_match(ref, candidates)
        p = res.product
        found = p.name[:40] if p else "-"
        print(f"[{i}/{len(refs)}] {ref.code} {res.status:9} {ref.title[:45]:45} -> {found}")
        rows.append({
            "code": ref.code, "title": ref.title, "pack": ref.pack, "status": res.status,
            "score": round(res.score), "store_name": p.name if p else "",
            "regular": p.regular if p and res.status == "matched" else "",
            "sale": p.sale if p and res.status == "matched" else "",
            "loyalty": p.loyalty if p and res.status == "matched" else "",
            "unit": p.unit if p else "", "ean": p.ean if p else "", "url": p.url if p else "",
            "reasons": "; ".join(res.reasons),
        })
        if book:
            book.write(ref, store.name, store.code, res)

    runtime = time.monotonic() - started
    with open(out / "matches.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]) if rows else ["code"])
        w.writeheader()
        w.writerows(rows)
    write_products(scraped, out)
    if book:
        book.save(out / "price-collection-filled.xlsx")

    catalog_size = len(store.catalog_urls()) if args.count_catalog else None
    text = build_report(store.name, rows, len(scraped), fetcher.requests_made, fetcher.cache_hits,
                        runtime, catalog_size)
    (out / "report.md").write_text(text, encoding="utf-8")
    print(text.split("\n## ")[0])


def write_products(products, out: Path) -> None:
    with open(out / "products.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=PRODUCT_FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(p.to_dict() for p in products)
    (out / "products.json").write_text(
        json.dumps([p.to_dict() for p in products], ensure_ascii=False, indent=1), encoding="utf-8")


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def catalog_stats(store_name, urls, products, failed, seconds, fetcher, started, finished) -> dict:
    return {
        "store": store_name,
        "urls_listed": len(urls),
        "pages_read": len(products),
        "failed": [list(f) for f in failed],
        "with_price": sum(1 for p in products if p.regular is not None or p.sale is not None),
        "with_sale": sum(1 for p in products if p.sale is not None),
        "price_on_request": sum(1 for p in products if "Price on request" in p.notes),
        "crawl_seconds": seconds,
        "requests": fetcher.requests_made,
        "bytes": fetcher.bytes_downloaded,
        "cache_hits": fetcher.cache_hits,
        "started_at": started,
        "finished_at": finished,
    }


def run_catalog(args, store, fetcher, out: Path) -> None:
    started, t0 = _utc_now(), time.monotonic()
    urls = store.catalog_urls(args.max)
    print(f"{len(urls)} product URLs from sitemap")
    products, failed = [], []
    for i, url in enumerate(urls, 1):
        try:
            products.append(store.product(url))
        except Exception as e:  # record and keep going
            failed.append((url, f"{type(e).__name__}: {e}"[:200]))
            print(f"  skipped {url}: {e}")
        if i % 25 == 0:
            print(f"  {i}/{len(urls)}")
    write_products(products, out)
    stats = catalog_stats(store.name, urls, products, failed, time.monotonic() - t0, fetcher,
                          started, _utc_now())
    (out / "catalog_stats.json").write_text(json.dumps(stats, indent=1), encoding="utf-8")
    print(f"Saved {len(products)} products to {out} ({len(failed)} failed)")


def run_milestone(book: PriceWorkbook, store_name: str, store_code: str, products, stats: dict,
                  out: Path) -> None:
    """Match every reference product against the full catalog and write all deliverables."""
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.monotonic()
    rows = []
    for ref, res in match_catalog(book.references(), products):
        book.write(ref, store_name, store_code, res)
        p = res.product
        filled = res.status == "matched" and p is not None
        rows.append({
            "code": ref.code, "title": ref.title, "pack": ref.pack, "status": evidence_status(res),
            "store_name": p.name if p else "", "regular": p.regular if filled and p else "",
            "sale": p.sale if filled and p else "", "loyalty": p.loyalty if filled and p else "",
            "unit": p.unit if p else "", "url": p.url if p else "", "reasons": "; ".join(res.reasons),
        })
    seconds = time.monotonic() - t0
    book.save(out / "price-collection-filled.xlsx")
    with open(out / "matches.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]) if rows else ["code"])
        w.writeheader()
        w.writerows(rows)
    (out / "catalog_stats.json").write_text(json.dumps(stats, indent=1), encoding="utf-8")
    (out / "report.md").write_text(build_milestone_report(stats, rows, seconds), encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(prog="price_matcher")
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("match", help="match reference products to a store")
    src = m.add_mutually_exclusive_group(required=True)
    src.add_argument("--workbook", help="price-collection .xlsx (a filled copy is written)")
    src.add_argument("--csv", help="reference CSV: code,title,brand,group,spec,pack")
    m.add_argument("--group", help="only this product group")
    m.add_argument("--limit", type=int)
    m.add_argument("--count-catalog", action="store_true", help="also count the store's whole catalog")
    c = sub.add_parser("catalog", help="read the store's catalog from its sitemap")
    c.add_argument("--max", type=int, default=100, help="max product pages (0 = all)")
    ms = sub.add_parser("milestone", help="match a workbook against a downloaded catalog (no network)")
    ms.add_argument("--workbook", required=True)
    ms.add_argument("--catalog-dir", required=True, help="folder written by the catalog command")
    for p in (m, c, ms):
        p.add_argument("--store", default="bauhof", choices=sorted(STORES))
        p.add_argument("--out", default="output")
    for p in (m, c):
        p.add_argument("--delay", type=float, default=1.5, help="seconds between requests")
        p.add_argument("--cache", default=".cache", help="cache folder ('' to disable)")
    args = ap.parse_args()

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    if args.cmd == "milestone":
        store_cls = STORES[args.store]
        cat = Path(args.catalog_dir)
        stats = json.loads((cat / "catalog_stats.json").read_text(encoding="utf-8"))
        book = PriceWorkbook(args.workbook)
        run_milestone(book, store_cls.name, store_cls.code, load_catalog(cat / "products.json"), stats, out)
        bad = invalid_cells(book.ws)
        print((out / "report.md").read_text(encoding="utf-8").split("## Missing records")[0])
        print(f"Workbook cells outside their dropdown lists: {len(bad)}")
        return
    fetcher = Fetcher(min_delay=args.delay, cache_dir=args.cache or None)
    store = STORES[args.store](fetcher)
    if args.cmd == "match":
        run_match(args, store, fetcher, out)
    else:
        args.max = args.max or None
        run_catalog(args, store, fetcher, out)


if __name__ == "__main__":
    main()

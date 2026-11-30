"""Milestone report: counts, missing records, runtime and running cost."""
from __future__ import annotations

from collections import Counter


def _duration(seconds: float) -> str:
    h, m = divmod(round(seconds / 60), 60)
    return f"{h} h {m} min" if h else f"{m} min"


def build_milestone_report(catalog: dict, rows: list[dict], match_seconds: float) -> str:
    """One store, full catalog, matched against the reference list. Measured numbers only."""
    status = Counter(r["status"] for r in rows)
    prices = sum(1 for r in rows for k in ("regular", "sale", "loyalty") if r.get(k) not in ("", None))
    failed = catalog.get("failed", [])
    lines = [
        f"# Milestone 1 report: {catalog['store']}",
        "",
        "## Store catalog",
        "",
        f"- Product URLs listed in sitemaps: {catalog['urls_listed']:,}",
        f"- Product pages read: {catalog['pages_read']:,}",
        f"- Pages that failed: {len(failed):,}",
        f"- Products with a price: {catalog['with_price']:,}",
        f"- Products with a sale price: {catalog['with_sale']:,}",
        f"- Products with price on request only: {catalog.get('price_on_request', 0):,}",
        "",
        "## Matching against the reference list",
        "",
        f"- Reference products: {len(rows):,}",
        f"- Exact match (prices filled): {status['Exact match']:,}",
        f"- Needs review: {status['Needs review']:,}",
        f"- No exact match: {status['No exact match']:,}",
        f"- Not sold: {status['Not sold']:,}",
        f"- Blocked: {status['Blocked']:,}",
        f"- Prices collected: {prices:,}",
        "",
        "## Runtime and operating cost (measured)",
        "",
        f"- Crawl: {catalog['started_at']} to {catalog['finished_at']}",
        f"- Crawl runtime: {_duration(catalog['crawl_seconds'])}",
        f"- Matching runtime: {match_seconds:.1f} s",
        f"- HTTP requests: {catalog['requests']:,}",
        f"- Data downloaded: {catalog['bytes'] / 2**30:.1f} GiB",
        "- Paid services used: none (no proxies, no paid APIs); one request at a time",
    ]
    missing = [r for r in rows if r["status"] != "Exact match"]
    lines += ["", "## Missing records", "", f"### Reference products without an exact match ({len(missing)})",
              "", "code | status | closest store product | reason", "--- | --- | --- | ---"]
    lines += [f"{r['code']} | {r['status']} | {r.get('store_name', '')} | {r['reasons']}" for r in missing]
    lines += ["", f"### Store pages that could not be read ({len(failed)})", "", "url | error", "--- | ---"]
    lines += [f"{u} | {err}" for u, err in failed]
    return "\n".join(lines) + "\n"


def build_report(store: str, rows: list[dict], pages_read: int, requests: int, cache_hits: int,
                 runtime_s: float, catalog_size: int | None = None) -> str:
    counts = Counter(r["status"] for r in rows)
    prices = sum(1 for r in rows for k in ("regular", "sale", "loyalty") if r.get(k) not in ("", None))
    per_item = runtime_s / max(len(rows), 1)
    lines = [
        f"# Match report: {store}",
        "",
        f"- Store catalog size: {f'{catalog_size:,} products' if catalog_size else 'not measured'}",
        f"- Reference products processed: {len(rows)}",
        f"- Matched (prices filled): {counts['matched']}",
        f"- Uncertain (left blank, needs a person): {counts['uncertain']}",
        f"- Not found: {counts['no match']}",
        f"- Prices collected: {prices}",
        f"- Store product pages read: {pages_read}",
        f"- HTTP requests: {requests} (cache hits: {cache_hits})",
        f"- Runtime: {runtime_s / 60:.1f} min "
        f"({per_item:.1f} s per reference product at a polite request rate)",
        "- Running cost: no paid services; runs on one computer or a small server",
    ]
    missing = [r for r in rows if r["status"] != "matched"]
    if missing:
        lines += ["", "## Missing records", "", "code | title | status | reason", "--- | --- | --- | ---"]
        lines += [f"{r['code']} | {r['title']} | {r['status']} | {r['reasons']}" for r in missing]
    return "\n".join(lines) + "\n"

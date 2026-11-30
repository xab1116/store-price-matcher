# Store Price Matcher

Collects product prices from an online hardware store and matches them **strictly** to your own product list (brand, model, dimensions, strength class, pack size and selling unit). Matches it is sure about get prices filled in. Anything doubtful is flagged for a person to check, **never guessed**.

Built for a price-comparison use case: you have a reference list (for example an Excel sheet with your own product codes) and want each store's regular, sale and loyalty price next to every product.

Stores so far (Estonia):
- **Bauhof** (bauhof.ee): site search plus product pages, with three price layouts (campaign, e-price for logged-in customers, plain).
- **Puumarket** (puumarket.ee): its search runs in JavaScript, so products are found by ranking the titles in its product sitemaps. Prices come from schema.org data: list price, time-limited sale (expiry checked in Estonian time), selling unit, and minimum order quantity.

Each store is one file that follows the same interface, and a contract test checks every store against it.

## What it collects per product

Name, brand, SKU, EAN, regular price, sale price, loyalty/account price, selling unit (pc, kg, m², linear m...), category, availability, product URL, image URL, VAT note, observation time (UTC).

## How matching works

| Check | Example | Result |
|---|---|---|
| Model words | "Bauroc **Acoustic**" vs "Bauroc **Classic**" | flagged, not filled |
| Dimensions | brick 250x120x**65** vs 250x120x**88** | rejected |
| Strength | 3 MPa vs 5 MPa (read from the product description) | rejected |
| Pack size | white cement **25 kg** vs **5 kg** | rejected |
| Product type | **U-plokk** vs plain **plokk** | not matched |
| Model numbers | "Superflex **10**" vs "Superflex **20**" | rejected |
| Brand | store names a different brand | rejected |
| Brand | store names no brand at all | flagged |
| Size in attributes | title "Kergplokk CLASSIC 200", size row "200 × 200 × 600 mm" | size and brand read from the attribute list, then checked |
| Title vs attributes | title and size row disagree | flagged |
| Selling unit | reference per bag, store sells per kg | flagged (conversion needed) |
| Missing facts | strength not stated by store | flagged |
| Model codes | Naks **JC70** vs Naks **M300** | rejected |
| Perforation codes | Akustik **12/25Q** vs **12/25R** | rejected |
| Single mm size | render grain **1,5 mm** vs **2 mm**; U-block **250 mm** vs **200 mm** | rejected |
| Winter grade | adhesive "**-10°C**" vs the normal adhesive (store: for use above +5°C) | rejected |
| Compound variants | **punane** vs **tellisepunane** (red vs brick red) | flagged |
| Two fitting products, different prices | | flagged |
| Two listings with one title and one price, different store codes | | flagged |

Real sample run on 10 products, live from bauhof.ee ([examples/sample-run](examples/sample-run)): 6 matched with prices, 1 flagged, 3 rejected. Each rejection was a deliberate trap in the sample list.

## Polite and safe crawling

- Reads only public pages that robots.txt allows: search, product pages and the published sitemaps. No login, no private API, no anti-bot workarounds.
- **robots.txt is re-checked on every redirect hop.** Redirects are followed by hand, so an allowed page can't silently forward the crawler to a disallowed one. This avoids the bug described in advisory [GHSA-3jqg-r5pp-rmp2](https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-3jqg-r5pp-rmp2), and a test covers it.
- Honest User-Agent, one request at a time, 1.5 s between requests by default (or the site's Crawl-delay if longer), retries with back-off, and an optional on-disk cache.

## Usage

```bash
pip install -e ".[dev]"

# match a simple CSV (code,title,brand,group,spec,pack)
python -m price_matcher match --csv examples/reference_sample.csv --out output/demo

# fill a copy of a price-collection workbook (the original is never changed)
python -m price_matcher match --workbook prices.xlsx --group Masonry --limit 50 --out output/run1

# read the store's catalog from its sitemap (--max 0 = the whole catalog)
python -m price_matcher catalog --store puumarket --max 0 --out output/pm-catalog --cache output/pm-catalog/cache

# match every product in a workbook against the downloaded catalog and write the milestone report
python -m price_matcher milestone --store puumarket --workbook prices.xlsx --catalog-dir output/pm-catalog --out output/milestone1

# re-read a finished crawl's cached pages with an updated parser (no new requests)
PYTHONPATH=. python scripts/reparse_cache.py output/pm-catalog output/pm-final
```

Run the commands from the project folder. On macOS with Python 3.13 or newer, if `import price_matcher` fails outside the folder, the editable-install `.pth` file inside `.venv` may be marked hidden, and Python skips hidden `.pth` files. Fix it with `chflags nohidden .venv/lib/python3.*/site-packages/*.pth`. Tests don't depend on this.

Each `match` run writes `matches.csv`, `products.csv`/`.json`, `report.md` (counts, prices collected, runtime, and a **missing records** table with the reason for each), and, for workbooks, `price-collection-filled.xlsx`.

## Scale

Bauhof's sitemaps list **119,776** product pages. Reading all of them at 1.5 s per page takes about 50 hours, so the tool supports two modes:
- **Search per reference product** (default): about 4–6 s per product, so a few hundred products take under an hour.
- **Full catalog** from the sitemap, for building a complete price database over time.

Measured full Puumarket run (2026-11-29): 9,169 product URLs in the sitemaps, 9,150 pages read, 3 h 52 min of crawling, 9,202 requests, 1.9 GiB downloaded, no paid services. The 19 unread pages are pallet-deposit listings that the store redirects to category pages. Matching a full reference list against the downloaded catalog takes a few seconds.

## Quality checks

- 127 tests: matching rules, both store adapters, a store contract test, workbook writing (including the workbook's own dropdown values), the milestone run and report, and robots.txt on redirects.
- The Puumarket adapter, the report and every later matching rule were written **test-first**: each test was seen failing before the code existed.
- Mutation-checked: I broke the code on purpose for each rule, and a test catches every break. The weak tests this exposed were strengthened.
- Full-run results are cross-checked against product links a person had chosen by hand. Every disagreement was opened in a browser; this found the model-code, winter-grade, single-mm-size, perforation-code and duplicate-listing rules above.
- Rule changes are checked against earlier runs: every product whose status changed is listed and reviewed, so a looser rule can't slip in unnoticed.
- `ruff` (lint) and `mypy` (types, including untyped functions) pass.
- Prices spot-checked against the live pages in a browser. This found three things the tests had missed:
  - Bauhof's "E-hind sisselogitud kliendile" is a price for logged-in customers, so it goes in the Loyalty column, not Sale.
  - Puumarket's sale dates are Estonian dates, so expiry is checked in Tallinn time, not UTC.
  - Puumarket sells some sheets only in bulk ("Miinimum tellimiskogus 60 tk"), so that's now recorded in the notes.

```bash
pytest && ruff check . && mypy price_matcher
```

## Limits

- Two store adapters so far. Store page layouts change, so adapters need occasional fixes.
- Puumarket search ranks sitemap titles, so a product whose title differs a lot from the reference may be missed (reported as "not found", never mismatched).
- VAT status comes from each store's published terms (both stores: prices include VAT).
- "Uncertain" rows need a person; that's by design.

## Author

Abdullah Banaag

## License

All rights reserved. Shared for viewing as a portfolio sample; contact me for permission to use the code.

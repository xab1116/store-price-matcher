# Milestone 1: how the results were checked (Puumarket)

## Run facts

- Full catalog crawl: 9,169 product URLs from Puumarket's sitemaps; 9,150 pages read; 19 not read.
- The 19 unread pages are all pallet-deposit listings ("kaubaalus-…"). Puumarket redirects them to category pages, so there's no product on them. Checked in a browser: /toode/kaubaalus-euro/ opens the "Ehitusmaterjalid" category page.
- Crawl clock: started 2026-11-29 16:33 UTC, finished 20:58 UTC. Measured crawl runtime is 3 h 52 min; the computer was asleep for part of the gap, so the crawl was paused, not repeated.
- 9,202 HTTP requests, 1.9 GiB downloaded, one request every 1.5 s, robots.txt respected on every redirect. No proxies or paid services.
- After the crawl, the saved pages were re-read with the final parser (no new requests), to add "price on request" and per-department stock. Each product keeps the time its page was downloaded.

## Cross-check against your own Puumarket links

Your workbook has a Puumarket product link for 487 of the 828 products. The tool's results compared with those links:

| Result | Same page as your link | Different page |
|---|---|---|
| Exact match (prices filled) | 411 | 0 |
| Needs review (no prices filled) | 66 | 5 |
| No exact match (no prices filled) | 0 | 5 |

- No exact match disagrees with your links.
- The 10 rows with a different page were all left without prices. They're in the missing-records table of report.md.
- The 33 exact matches with no link from you were reviewed one by one. Two were wrong and are fixed (see below).

## Checked on the live site in a browser (2026-11-30)

- A random sample of 12 exact matches: titles, regular and sale prices, and selling units all agree with the live product pages.
- EH24-000014 (Bauroc adhesive "-10°C"): the normal adhesive page says it is for use above +5°C. The winter ("talvine") adhesive page says it can be used down to -10°C. The tool now matches the winter adhesive (€17.80).
- EH24-000120 / EH24-000121 (acacia F/F plywood): Puumarket has two listings with the same title and price but different store codes, suppliers and stock. The tool no longer picks one; both rows are "Needs review".

## Matching rules added after the full run (each test-first, all 127 tests pass)

- Letter+digit model codes must agree: Naks JC70 is not Naks M300.
- Perforation codes must agree: Akustik 12/25Q is not 12/25R.
- Single mm sizes must agree: render grain 1,5 mm is not 2 mm; U-block 250 mm is not 200 mm.
- A winter-grade reference needs a winter-grade product, and the reverse.
- Two-letter model codes count: Knauf Brio WF is not Brio.
- Compound variants are flagged: punane (red) vs tellisepunane (brick red).
- One title and one price but different store codes: flagged.
- When several candidates need review, the closest one is shown to the reviewer.

## What "Needs review" means

The tool found a likely product but one fact could not be confirmed from the store page. Examples: the store names no brand, the reference has no pack size, or the store sells per kg while the reference is per bag. No prices are filled for these rows; the reason is in the Notes column and in report.md.

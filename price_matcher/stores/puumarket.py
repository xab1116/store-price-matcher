"""Puumarket (puumarket.ee) adapter.

Product pages carry schema.org Product data with one or two unit prices:
a single price (the regular price), or a time-limited sale price plus a
ListPrice. Site search runs in JavaScript, so products are found from the
published product sitemaps instead: the URL slugs contain the full title.
"""
from __future__ import annotations

import json
import re
from datetime import date, datetime, timezone
from zoneinfo import ZoneInfo

from bs4 import BeautifulSoup
from rapidfuzz import fuzz

from ..matcher import dimensions, normalize
from ..models import StoreProduct

BASE = "https://puumarket.ee"
# Store terms (checked 2026-11-29, https://puumarket.ee/kasulik-info/myygitingimused/):
# "Kõik hinnad sisaldavad käibemaksu." = all prices include VAT.
VAT_STATUS = "Included"
# Sales departments listed with stock on product pages (seen on the live site, 2026-11-29)
DEPARTMENTS = ("Mustamäe", "Männiku", "Rakvere", "Pärnu", "Tartu")

UNIT_MAP = {"tk": "pc", "jm": "linear m", "kott": "bag", "pakk": "pack", "m2": "m²", "m²": "m²",
            "m3": "m³", "rull": "roll", "kg": "kg", "leht": "sheet", "l": "l", "komplekt": "set"}
AVAILABILITY = {"InStock": "in stock", "BackOrder": "on order", "OutOfStock": "out of stock",
                "PreOrder": "pre-order", "LimitedAvailability": "limited"}


STORE_TZ = ZoneInfo("Europe/Tallinn")


def store_today(now: datetime | None = None) -> date:
    """Today's date in Estonia, where the store's sale dates apply."""
    return (now or datetime.now(timezone.utc)).astimezone(STORE_TZ).date()


def _date(text: str | None) -> date | None:
    try:
        return date.fromisoformat((text or "")[:10])
    except ValueError:
        return None


class Puumarket:
    name = "Puumarket"
    code = "PM"

    def __init__(self, fetcher):
        self.f = fetcher
        self._catalog: list[str] | None = None

    # discovery --------------------------------------------------------
    def catalog_urls(self, max_urls: int | None = None) -> list[str]:
        if self._catalog is None:
            _, index = self.f.get(f"{BASE}/sitemap_index.xml")
            urls: dict[str, None] = {}
            for sm in re.findall(r"<loc>([^<]*/product-sitemap\d*\.xml)</loc>", index):
                _, xml = self.f.get(sm)
                for u in re.findall(r"<loc>([^<]*/toode/[^<]+)</loc>", xml):
                    urls[u] = None
            self._catalog = list(urls)
        return self._catalog[:max_urls] if max_urls else list(self._catalog)

    def search(self, term: str, limit: int = 6) -> list[str]:
        """Rank product URLs by how well their slug matches the term."""
        want = normalize(term)
        want_dims = sorted(map(sorted, dimensions(term)))
        scored = []
        for url in self.catalog_urls():
            slug = url.rstrip("/").rsplit("/", 1)[-1].replace("-", " ")
            score = fuzz.token_set_ratio(want, normalize(slug))
            if score < 60:
                continue
            same_size = bool(want_dims) and sorted(map(sorted, dimensions(slug))) == want_dims
            scored.append((same_size, score, url))
        scored.sort(key=lambda s: (s[0], s[1]), reverse=True)
        return [url for _, _, url in scored[:limit]]

    # product page -------------------------------------------------------
    def product(self, url: str) -> StoreProduct:
        final_url, html = self.f.get(url)
        return self.parse_product(html, final_url)

    @staticmethod
    def parse_product(html: str, url: str, today: date | None = None) -> StoreProduct:
        today = today or store_today()
        product: dict = {}
        crumbs: list[str] = []
        for block in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', html, re.S):
            try:
                data = json.loads(block)
            except json.JSONDecodeError:
                continue
            items = data.get("@graph", [data]) if isinstance(data, dict) else data
            for item in items:
                if item.get("@type") == "Product":
                    product = item
                elif item.get("@type") == "BreadcrumbList":
                    crumbs = [e.get("name", "") for e in item.get("itemListElement", [])]
        if not product:
            raise ValueError(f"no product data on {url}")

        offers = product.get("offers") or [{}]
        offer = offers[0] if isinstance(offers, list) else offers
        specs = offer.get("priceSpecification") or [{"price": offer.get("price")}]

        regular = sale = None
        unit = ""
        notes = []
        list_prices = [s for s in specs if str(s.get("priceType", "")).endswith("ListPrice")]
        other = [s for s in specs if s not in list_prices]
        for s in specs:
            unit = unit or (s.get("unitText") or "")
        if list_prices:
            regular = float(list_prices[0]["price"])
            for s in other:
                ends = _date(s.get("validThrough"))
                if ends and ends < today:
                    notes.append(f"Sale {s['price']} ended {ends.isoformat()}")
                else:
                    sale = float(s["price"])
        elif other and other[0].get("price") is not None:
            regular = float(other[0]["price"])

        # attribute rows (<dl><dt>key</dt><dd>value</dd></dl>): size, grade, order rules
        attrs = {}
        for dl in BeautifulSoup(html, "html.parser").select("dl"):
            dt, dd = dl.find("dt"), dl.find("dd")
            if dt and dd:
                attrs[dt.get_text(" ", strip=True)] = dd.get_text(" ", strip=True)
        m = re.match(r"(\d+)\s*(\w+)", attrs.get("Miinimum tellimiskogus", ""))
        if m and int(m.group(1)) > 1:
            notes.append(f"Minimum order {m.group(1)} {UNIT_MAP.get(m.group(2).lower(), m.group(2))}")

        # stock per sales department, as listed on the product page
        in_stock = [f"{d} ({attrs[d]})" for d in DEPARTMENTS if d in attrs and attrs[d] != "Tellitav"]
        on_order = [d for d in DEPARTMENTS if attrs.get(d) == "Tellitav"]
        if in_stock:
            notes.append("In stock at: " + ", ".join(in_stock))
        if on_order:
            notes.append("On order at: " + ", ".join(on_order))
        if attrs.get("Tarneaeg") and (in_stock or on_order):
            notes.append(f"Delivery: {attrs['Tarneaeg']}")

        if regular is None and sale is None and "Küsi pakkumist" in html:
            notes.append("Price on request (Küsi pakkumist)")

        availability = str(offer.get("availability", "")).rsplit("/", 1)[-1] or "unknown"
        image = product.get("image") or ""
        if isinstance(image, list):
            image = image[0] if image else ""
        brand = product.get("brand")
        brand = brand.get("name", "") if isinstance(brand, dict) else str(brand or "")

        return StoreProduct(
            store="Puumarket",
            url=url,
            name=product.get("name", ""),
            brand=brand or attrs.get("Kaubamärk", ""),
            sku=str(product.get("sku", "")),
            ean=str(product.get("gtin13") or product.get("gtin") or attrs.get("GTIN", "")),
            size=attrs.get("Mõõtmed (tk)", ""),  # one piece; "(kott)" etc. is packaging
            vat=VAT_STATUS,
            regular=regular,
            sale=sale,
            unit=UNIT_MAP.get(unit.lower(), unit.lower()),
            category=" > ".join(crumbs[1:-1]),
            availability=AVAILABILITY.get(availability, availability.lower()),
            image=str(image),
            notes="; ".join(notes),
            specs="; ".join([f"{k}: {v}" for k, v in attrs.items()]
                            + [str(product.get("description") or "")]),
            observed_at=datetime.now(timezone.utc).isoformat(timespec="seconds"),
        )

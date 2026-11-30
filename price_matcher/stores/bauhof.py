"""Bauhof (bauhof.ee) adapter: search, product-page parsing and sitemap listing.

Only public pages that robots.txt allows are used: /et/search, /et/p/... and
the published sitemaps. No login, no private API, no anti-bot workarounds.
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from urllib.parse import quote, urljoin

from bs4 import BeautifulSoup

from ..models import StoreProduct

BASE = "https://www.bauhof.ee"
# Store terms (checked 2026-11-29, https://www.bauhof.ee/et/info/e-poe-kasutamistingimused):
# "Kõik e-poes esitatud hinnad on eurodes ja sisaldavad käibemaksu ..." = all prices include VAT.
VAT_STATUS = "Included"

UNIT_MAP = {
    "tk": "pc", "jm": "linear m", "m": "linear m", "m2": "m²", "m²": "m²",
    "m3": "m³", "m³": "m³", "kg": "kg", "l": "l", "rull": "roll", "pakk": "pack",
    "kott": "bag", "lehte": "sheet", "leht": "sheet", "komplekt": "set",
}


def _money(text: str) -> float | None:
    t = text.replace("\xa0", "").replace(" ", "").replace(",", ".")
    m = re.search(r"(\d+(?:\.\d+)?)€", t) or re.search(r"(\d+(?:\.\d+)?)", t)
    return float(m.group(1)) if m else None


class Bauhof:
    name = "Bauhof"
    code = "BH"

    def __init__(self, fetcher):
        self.f = fetcher

    # discovery --------------------------------------------------------
    def search(self, term: str, limit: int = 6) -> list[str]:
        _, html = self.f.get(f"{BASE}/et/search?term={quote(term)}")
        links = []
        for href in re.findall(r'href="(/et/p/[^"#?]+)"', html):
            url = urljoin(BASE, href)
            if url not in links:
                links.append(url)
        return links[:limit]

    def catalog_urls(self, max_urls: int | None = None) -> list[str]:
        """Every product URL from the published Estonian product sitemaps."""
        _, index = self.f.get(f"{BASE}/sitemap.xml")
        urls: dict[str, None] = {}  # ordered and unique
        for sm in re.findall(r"<loc>([^<]*products-et/[^<]*)</loc>", index):
            _, xml = self.f.get(sm)
            for u in re.findall(r"<loc>([^<]*/et/p/[^<]*)</loc>", xml):
                urls[u] = None
            if max_urls and len(urls) >= max_urls:
                return list(urls)[:max_urls]
        return list(urls)

    # product page -------------------------------------------------------
    def product(self, url: str) -> StoreProduct:
        final_url, html = self.f.get(url)
        return self.parse_product(html, final_url)

    @staticmethod
    def parse_product(html: str, url: str) -> StoreProduct:
        soup = BeautifulSoup(html, "html.parser")
        ld_product, crumbs = {}, []
        for tag in soup.find_all("script", type="application/ld+json"):
            try:
                data = json.loads(tag.string or "")
            except json.JSONDecodeError:
                continue
            for item in data if isinstance(data, list) else [data]:
                if item.get("@type") == "Product":
                    ld_product = item
                elif item.get("@type") == "BreadcrumbList":
                    crumbs = [e["item"]["name"] for e in item.get("itemListElement", [])][1:]

        name = ld_product.get("name") or (soup.h1.get_text(strip=True) if soup.h1 else "")
        brand = (ld_product.get("brand") or {}).get("name", "")
        base_price = (ld_product.get("offers") or {}).get("lowPrice")

        regular = sale = loyalty = None
        unit = ""
        notes = []
        rows = soup.select(".advanced-product-prices__price-wrapper")
        for row in rows:
            label_el = row.select_one(".advanced-product-prices__name")
            label = label_el.get_text(" ", strip=True).lower() if label_el else ""
            price_el = row.select_one(".price-block") or row.select_one(".advanced-product-prices__price")
            price = _money(price_el.get_text(" ", strip=True)) if price_el else None
            unit_el = row.select_one(".advanced-product-prices__price-unit")
            if unit_el and not unit:
                unit = unit_el.get_text(strip=True).lstrip("/ ").strip()
            if price is None:
                continue
            if "meistriklubi" in label or "kliendikaardi" in label or "kaardiga" in label:
                loyalty = price
            elif "kampaania" in label or "soodus" in label:
                sale = price
                end = row.select_one(".advanced-product-prices__end-date")
                if end:
                    notes.append("Sale " + end.get_text(" ", strip=True))
            else:
                regular = price

        # Layout 2: regular price + "e-shop special" tier price(s)
        reg_el = soup.select_one(".product-right-content .product-price__regular")
        if reg_el and regular is None:
            regular = _money(reg_el.get_text(" ", strip=True))
            sub = soup.select_one(".product-right-content .product-price__sub")
            if sub and not unit:
                unit = sub.get_text(strip=True).lstrip("/ ").strip()
        wrapper = soup.select_one(".product-right-content .product-price__tier-price-wrapper")
        wrapper_text = wrapper.get_text(" ", strip=True).lower() if wrapper else ""
        for tier in soup.select(".product-right-content .product-price__tier-price"):
            classes = " ".join(tier.get_attribute_list("class"))
            block = tier.select_one(".price-block")
            price = _money(block.get_text(" ", strip=True)) if block else None
            if price is None:
                continue
            if re.search(r"club|meister|loyal|member", classes) or "sisselogitud" in wrapper_text:
                loyalty = price
                if "sisselogitud" in wrapper_text:
                    notes.append("Loyalty = e-shop price for logged-in customers (E-hind)")
            elif "guest" in classes:
                sale = price
                notes.append("Sale is the online (e-shop) price")
            else:
                notes.append(f"Other price {price} ({classes})")

        # The regular price is not printed while a campaign runs; it is in the
        # structured data (lowPrice). Use it only when it is above the sale price.
        if regular is None and base_price is not None:
            if sale is None or float(base_price) > sale:
                regular = float(base_price)
            else:
                notes.append("Regular price not shown on page")

        image = ""
        og = soup.select_one('meta[property="og:image"]')
        og_url = str(og.get("content") or "") if og else ""
        if og_url and "no_image" not in og_url:
            image = og_url

        right = soup.select_one(".product-right-content")
        if right is None:
            availability = "unknown"
        elif "product__in-stock" in right.get_attribute_list("class"):
            availability = "in stock (online)"
        else:
            availability = "not in stock online"

        specs = "; ".join(
            f"{t.get_text(' ', strip=True)}: {v.get_text(' ', strip=True)}"
            for row in soup.select("tr.specification-table__item")
            if (t := row.select_one(".specification-table__item-title"))
            and (v := row.select_one(".specification-table__item-value")))
        # short description bullets often state strength, size or pack
        if right is not None:
            bullets = re.findall(r"•\s*([^•]+)", right.get_text(" ", strip=True))
            if bullets:
                specs = (specs + "; " if specs else "") + " ".join(b.strip() for b in bullets)
        if not brand:
            m = re.search(r"Tootja: ([^;]+)", specs)
            brand = m.group(1).strip() if m else ""

        vat = VAT_STATUS

        return StoreProduct(
            store="Bauhof",
            url=url,
            name=name,
            brand=brand,
            sku=str(ld_product.get("sku", "")),
            ean=str(ld_product.get("gtin13") or ld_product.get("gtin") or ""),
            regular=regular,
            sale=sale,
            loyalty=loyalty,
            unit=UNIT_MAP.get(unit.lower(), unit),
            category=" > ".join(crumbs[:-1]) if crumbs else "",
            availability=availability,
            image=image,
            vat=vat,
            notes="; ".join(notes),
            specs=specs,
            observed_at=datetime.now(timezone.utc).isoformat(timespec="seconds"),
        )

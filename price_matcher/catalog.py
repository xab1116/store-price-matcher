"""Match reference products against a store's full downloaded catalog.

The catalog is read once from products.json (written by the `catalog` command),
so matching needs no network and does not depend on the store's own search.
"""
from __future__ import annotations

import json
from pathlib import Path

from rapidfuzz import fuzz, process

from .matcher import best_match, dimensions, normalize
from .models import MatchResult, Reference, StoreProduct


def load_catalog(path: str | Path) -> list[StoreProduct]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return [StoreProduct(**row) for row in data]


def _size_key(dims: list[tuple[float, ...]]) -> list[list[float]]:
    return sorted(map(sorted, dims[:1]))


class CatalogIndex:
    def __init__(self, products: list[StoreProduct]):
        self.products = products
        self._texts = [normalize(f"{p.brand} {p.name}") for p in products]
        self._sizes = [_size_key(dimensions(p.name) or dimensions(p.size)) for p in products]

    def candidates(self, ref: Reference, limit: int = 8, min_score: int = 55) -> list[StoreProduct]:
        """Most similar products by title, exact size first."""
        query = normalize(f"{ref.brand} {ref.title}")
        hits = process.extract(query, self._texts, scorer=fuzz.token_set_ratio,
                               score_cutoff=min_score, limit=60)
        want = _size_key(dimensions(f"{ref.title} {ref.spec}"))
        ranked = sorted(hits, key=lambda h: (bool(want) and self._sizes[h[2]] == want, h[1]), reverse=True)
        return [self.products[i] for _, _, i in ranked[:limit]]


def match_catalog(refs: list[Reference], products: list[StoreProduct]
                  ) -> list[tuple[Reference, MatchResult]]:
    index = CatalogIndex(products)
    out = []
    for ref in refs:
        cands = index.candidates(ref)
        if cands:
            out.append((ref, best_match(ref, cands)))
        else:
            out.append((ref, MatchResult("no match", reasons=["no similar product in the store catalog"])))
    return out

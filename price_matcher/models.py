from __future__ import annotations

from dataclasses import asdict, dataclass, field


@dataclass
class StoreProduct:
    store: str
    url: str
    name: str
    brand: str = ""
    sku: str = ""
    ean: str = ""
    regular: float | None = None
    sale: float | None = None
    loyalty: float | None = None
    unit: str = ""
    category: str = ""
    availability: str = ""
    image: str = ""
    vat: str = ""
    notes: str = ""
    specs: str = ""  # specification table as "key: value; ..."
    size: str = ""  # size of one piece from the store's attributes, e.g. "200 × 200 × 600 mm"
    observed_at: str = ""

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class Reference:
    code: str
    title: str
    brand: str  # "" when the workbook says "Unverified"
    group: str
    spec: str
    pack: str  # e.g. "1 pc", "25 kg", "75 m²", "" if unspecified
    row: int = 0


@dataclass
class MatchResult:
    status: str  # "matched" | "uncertain" | "no match" | "blocked" | "error"
    score: float = 0.0
    product: StoreProduct | None = None
    reasons: list[str] = field(default_factory=list)

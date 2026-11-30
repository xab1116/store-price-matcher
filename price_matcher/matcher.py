"""Strict product matching.

A store product is only "matched" when brand, dimensions, strength/class,
pack size and selling unit all agree with the reference product and the
titles are similar. Anything missing or ambiguous becomes "uncertain" and is
left for a person to check. Nothing is guessed.
"""
from __future__ import annotations

import re

from rapidfuzz import fuzz

from .models import MatchResult, Reference, StoreProduct

NUM = r"\d+(?:\.\d+)?"


def normalize(text: str) -> str:
    t = (text or "").lower()
    t = re.sub(r"(?<=\d),(?=\d)", ".", t)  # 0,53 -> 0.53
    t = t.replace("×", "x").replace("*", "x")
    t = re.sub(rf"({NUM})\s*x\s*(?={NUM})", r"\1x", t)  # 100 x 200 -> 100x200
    t = t.replace("m²", "m2").replace("m³", "m3").replace("+", " plus ")
    t = re.sub(r"\b([a-zõäöü])-(?=[a-zõäöü]{3,})", r"\1", t)  # u-plokk -> uplokk (a different product)
    return re.sub(r"\s+", " ", t).strip()


def dimensions(text: str) -> list[tuple[float, ...]]:
    """Dimension groups like 45x95x3000mm, in millimetres."""
    t = normalize(text)
    out = []
    for m in re.finditer(rf"\b({NUM}(?:x{NUM})+)\s*(mm|cm|m)?\b", t):
        nums = [float(n) for n in m.group(1).split("x")]
        factor = {"cm": 10, "m": 1000}.get(m.group(2) or "mm", 1)
        out.append(tuple(round(n * factor, 2) for n in nums))
    return out


def strength(text: str) -> dict[str, str]:
    t = normalize(text)
    found = {}
    m = re.search(rf"({NUM})\s*mpa\b", t)
    if m:
        found["MPa"] = m.group(1)
    m = re.search(r"\bc(14|16|18|20|22|24|27|30|35|40)\b", t)
    if m:
        found["strength class"] = "C" + m.group(1)
    return found


def amounts(text: str, unit: str) -> set[float]:
    pattern = {"kg": r"kg", "m²": r"m2", "l": r"l(?:tr)?", "pc": r"tk"}[unit]
    return {float(v) for v in re.findall(rf"({NUM})\s*{pattern}\b", normalize(text))}


def parse_pack(pack: str) -> tuple[float, str] | None:
    p = normalize(pack)
    if not p or "unspecified" in p:
        return None
    m = re.match(rf"({NUM})\s*(pc|pcs|kg|m2|l|linear m|m)\b", p)
    if not m:
        return None
    unit = {"pcs": "pc", "m2": "m²", "m": "linear m"}.get(m.group(2), m.group(2))
    return float(m.group(1)), unit


def _words(text: str) -> str:
    t = normalize(text)
    t = re.sub(rf"\b{NUM}(?:x{NUM})+\s*(mm|cm|m)?\b", " ", t)
    return re.sub(r"[^a-zõäöüšž0-9 ]", " ", t)


# Generic words and store-specific synonyms that say nothing about the model.
GENERIC = {"mm", "cm", "tk", "kg", "plokk", "kergplokk", "kergbetoonplokk", "poorbetoonplokk",
           "toode", "pakk", "pakis", "alus", "alusel", "the", "and", "with"}


def _unmatched(a: set[str], b: set[str]) -> set[str]:
    """Words in a with no equal word in b; compounds count as equal
    (tellis ~ täistellis) because Estonian joins words."""
    return {w for w in a if not any(w == x or (min(len(w), len(x)) >= 5 and (w in x or x in w)) for x in b)}


def model_numbers(text: str, sizes: list[tuple[float, ...]]) -> set[float]:
    """Bare numbers that name a model ("Superflex 10"), not a size, amount or unit.
    A number equal to one of the product's dimensions is a size ("CLASSIC 200")."""
    t = re.sub(rf"\b{NUM}(?:x{NUM})+\s*(mm|cm|m)?\b", " ", normalize(text))
    nums = re.findall(rf"(?<![\w.,-])({NUM})(?![\w.,°%]|\s*(?:mm|cm|m|kg|g|l|ml|tk|mpa|m2|m3)\b)", t)
    size_values = {v for dims in sizes for v in dims}
    return {float(n) for n in nums} - size_values


def sub_zero(text: str) -> set[str]:
    """Sub-zero working temperatures, e.g. {"-10°C"}."""
    return {f"-{n}°C" for n in re.findall(r"(?<![\w.,])-\s?(\d+)\s?°\s?c\b", text.lower())}


def model_codes(text: str) -> set[str]:
    """Letter+digit model codes ("JC70", "M300", "PL50"). Amounts ("25kg") start with a digit
    and are not codes; area units ("m2") and strength classes ("C24", see strength()) are skipped."""
    t = normalize(text)
    out = set(re.findall(r"(?<![\w.])\d+(?:/\d+)+[a-z]+\b", t))  # perforation codes: "12/25Q"
    for w in re.split(r"[\s/,()+]+", t):
        w = w.strip(".-")
        if re.fullmatch(r"[a-z]+-?\d+[a-z]*", w) and not re.fullmatch(r"c\d+|m[23]", w):
            out.add(w.replace("-", ""))
    return out


def mm_sizes(text: str) -> set[float]:
    """Single sizes in mm outside an AxB dimension: grain "1,5mm", length "1620mm"."""
    t = re.sub(rf"{NUM}(?:x{NUM})+\s*(mm|cm|m)?", " ", normalize(text))
    return {float(v) for v in re.findall(rf"(?<![\w.]){NUM}(?=\s*mm\b)", t)}


def _sim_text(text: str, brand: str) -> str:
    """Title words for similarity: brand and numbers are checked on their own."""
    drop = set(brand.lower().split())
    return " ".join(w for w in _words(text).split() if w not in drop and not re.fullmatch(NUM, w))


# Two-letter words are model codes ("Brio WF", "ZM", "BH") except these Estonian words and units
SHORT_WORDS = {"ja", "ka", "ei", "on", "ee", "tk", "jm", "mm", "cm", "kg", "pc", "ml"}


def model_words(text: str, brand: str = "") -> set[str]:
    words = set(_words(text).split())
    return {w for w in words
            if len(w) > 1 and not re.search(r"\d", w) and w not in GENERIC and w not in SHORT_WORDS
            and w != brand.lower()}


def compare(ref: Reference, cand: StoreProduct) -> MatchResult:
    reject, unsure = [], []
    cand_text = f"{cand.brand} {cand.name}"

    # brand
    rb, cb = ref.brand.lower(), cand.brand.lower()
    same_title = normalize(ref.title) == normalize(cand.name)
    if rb:
        brand_ok = rb in cand_text.lower() or (cb and cb in rb)
        if not brand_ok and not cb and rb.split()[0] in cand_text.lower():
            brand_ok = True  # store gives no brand; title has the brand's main word
        if not brand_ok and cb:
            reject.append(f"brand is not {ref.brand} ({cand.brand})")
        elif not brand_ok:
            unsure.append(f"brand not stated by store (expected {ref.brand})")
    elif not (same_title or (cb and cb in normalize(ref.title))):
        unsure.append("reference brand unverified")

    # winter grade: "talvine" or a sub-zero working temperature ("-10°C")
    ref_temps, cand_temps = sub_zero(ref.title), sub_zero(f"{cand.name} {cand.specs}")
    ref_winter = bool(ref_temps) or "talvine" in ref.title.lower()
    cand_winter = "talvine" in cand.name.lower() or bool(sub_zero(cand.name))
    if ref_winter and not cand_winter:
        reject.append("reference is a winter grade; store product is not")
    elif cand_winter and not ref_winter:
        reject.append("store product is a winter grade; reference is not")
    elif ref_temps - cand_temps:
        unsure.append(f"temperature {', '.join(sorted(ref_temps - cand_temps))} not stated by store")

    # model words: "Acoustic" must not match "Classic"
    ref_words = model_words(ref.title, rb) - set(cb.split()) - {"talvine"}
    cand_words = model_words(cand.name, rb) - set(cb.split()) - {"talvine"}
    ref_only = _unmatched(ref_words, cand_words)
    cand_only = _unmatched(cand_words, ref_words)
    ref_dims = dimensions(f"{ref.title} {ref.spec}")
    cand_dims = dimensions(cand.name) or dimensions(cand.size)  # title first, then attributes
    same_dims = bool(ref_dims) and (
        sorted(map(sorted, ref_dims)) == sorted(map(sorted, cand_dims[: len(ref_dims)])))
    if ref_only and cand_only:
        msg = f"different model words ({', '.join(sorted(ref_only))} vs {', '.join(sorted(cand_only))})"
        (unsure if same_dims else reject).append(msg)
    elif ref_only:
        unsure.append(f"store title lacks: {', '.join(sorted(ref_only))}")
    elif cand_only:
        unsure.append(f"store title adds: {', '.join(sorted(cand_only))}")
    else:  # compounds were allowed above; a different compound can still be a variant
        strict_r, strict_c = ref_words - cand_words, cand_words - ref_words
        if strict_r and strict_c:
            unsure.append(f"word forms differ ({', '.join(sorted(strict_r))} vs "
                          f"{', '.join(sorted(strict_c))})")

    # single mm sizes: grain 1,5 mm vs 2 mm
    rm, cm = mm_sizes(ref.title), mm_sizes(cand.name)
    if rm and cm and rm != cm:
        reject.append(f"mm sizes differ ({sorted(rm)} vs {sorted(cm)})")

    # dimensions
    if ref_dims:
        if not cand_dims:
            unsure.append("store states no dimensions")
        elif not same_dims:
            reject.append(f"dimensions differ ({ref_dims} vs {cand_dims})")
    title_dims, attr_dims = dimensions(cand.name), dimensions(cand.size)
    if title_dims and attr_dims and sorted(map(sorted, title_dims[:1])) != sorted(map(sorted, attr_dims[:1])):
        unsure.append(f"store title and attributes disagree on size ({title_dims[0]} vs {attr_dims[0]})")

    # strength / class
    rs, cs = strength(f"{ref.title} {ref.spec}"), strength(f"{cand.name} {cand.specs}")
    for key, val in rs.items():
        if key not in cs:
            unsure.append(f"{key} not stated by store")
        elif cs[key] != val:
            reject.append(f"{key} differs ({val} vs {cs[key]})")

    # pack and selling unit
    pack = parse_pack(ref.pack)
    if pack is None:
        unsure.append("reference pack unspecified")
    else:
        qty, unit = pack
        if unit in ("kg", "m²", "l"):
            found = amounts(cand.name, unit)
            if cand.unit == unit:
                if qty != 1:
                    unsure.append(f"store sells per {unit}; reference is {qty:g} {unit} (conversion needed)")
            elif found and qty not in found:
                reject.append(f"pack differs ({qty:g} {unit} vs {sorted(found)})")
            elif not found:
                unsure.append(f"pack size {qty:g} {unit} not stated by store")
        elif unit == "pc":
            per_pack = {n for n in amounts(cand.name, "pc") if n > 1}
            if per_pack:
                unsure.append(f"store title mentions {max(per_pack):g} pcs per pack/pallet")
            if cand.unit and cand.unit != "pc":
                unsure.append(f"store sells per {cand.unit}, reference per piece")
            elif not cand.unit:
                unsure.append("store selling unit unknown")
        elif unit == "linear m":
            if cand.unit != "linear m":
                unsure.append(f"store sells per {cand.unit or 'unknown unit'}, reference per linear m")

    # model numbers ("Superflex 10" vs "Superflex 20")
    all_dims = ref_dims + cand_dims  # a number that is a size on either side is a size
    rn, cn = model_numbers(ref.title, all_dims), model_numbers(cand.name, all_dims)
    if rn and cn and rn != cn:
        reject.append(f"model numbers differ ({sorted(rn)} vs {sorted(cn)})")
    elif rn - cn:
        unsure.append(f"store title lacks model number {sorted(rn - cn)}")

    # letter+digit model codes ("JC70" vs "M300")
    rc, cc = model_codes(ref.title), model_codes(cand.name)
    if rc and cc and rc != cc:
        reject.append(f"model codes differ ({', '.join(sorted(rc))} vs {', '.join(sorted(cc))})")
    elif rc - cc:
        unsure.append(f"store title lacks model code {', '.join(sorted(rc - cc))}")

    # title similarity (without dimensions, numbers and brand)
    score = fuzz.token_set_ratio(_sim_text(ref.title, ref.brand), _sim_text(cand.name, ref.brand))
    if score < 55:
        reject.append(f"titles differ (similarity {score:.0f})")
    elif score < 75:
        unsure.append(f"titles only partly similar ({score:.0f})")

    if reject:
        return MatchResult("no match", score, cand, reject)
    if unsure:
        return MatchResult("uncertain", score, cand, unsure)
    return MatchResult("matched", score, cand, [])


def best_match(ref: Reference, candidates: list[StoreProduct]) -> MatchResult:
    if not candidates:
        return MatchResult("no match", reasons=["no search results"])
    results = sorted((compare(ref, c) for c in candidates), key=lambda r: r.score, reverse=True)
    matched = [r for r in results if r.status == "matched"]
    prices = {(r.product.regular, r.product.sale) for r in matched if r.product}
    listings = {(r.product.url, r.product.sku) for r in matched if r.product}
    if len(matched) > 1 and len(prices) > 1:
        top = matched[0]
        return MatchResult("uncertain", top.score, top.product,
                           [f"{len(matched)} store products fit; prices differ"])
    if len(listings) > 1:  # same price, but which listing is the client's product is a guess
        top = matched[0]
        return MatchResult("uncertain", top.score, top.product,
                           [f"{len(listings)} store listings fit at the same price; store codes differ"])
    if matched:
        return matched[0]
    # show the reviewer the candidate with the fewest differences
    uncertain = sorted((r for r in results if r.status == "uncertain"),
                       key=lambda r: (len(r.reasons), -r.score))
    if uncertain:
        return uncertain[0]
    return results[0]


def search_terms(ref: Reference) -> list[str]:
    """Queries to try, most specific first."""
    terms = [ref.title]
    dims = re.findall(rf"{NUM}(?:x{NUM})+", normalize(ref.title))
    words = [w for w in normalize(ref.title).split() if not re.search(r"\d", w)]
    if dims:
        lead = ref.brand or (words[0] if words else "")
        terms.append(f"{lead} {dims[0]}".strip())
    if len(words) >= 2:
        terms.append(" ".join(words[:3]))
    seen, out = set(), []
    for t in terms:
        if t.lower() not in seen:
            seen.add(t.lower())
            out.append(t)
    return out

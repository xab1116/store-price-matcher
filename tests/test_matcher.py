from price_matcher.matcher import best_match, compare, dimensions, model_codes, normalize, strength
from price_matcher.models import Reference, StoreProduct


def ref(title, brand="", pack="1 pc", spec=""):
    return Reference("EH24-T", title, brand, "Test", spec, pack)


def prod(name, brand="", unit="pc", specs="", regular=5.0, sale=None, size=""):
    return StoreProduct("Shop", "https://shop.test/p", name, brand=brand, unit=unit,
                        specs=specs, regular=regular, sale=sale, size=size)


def test_normalize_and_dimensions():
    assert normalize("0,53X10,05M") == "0.53x10.05m"
    assert dimensions("Plokk 200 x 200 x 600mm") == [(200.0, 200.0, 600.0)]
    assert dimensions("Tapeet 0,53x10,05m") == [(530.0, 10050.0)]
    assert strength("kergplokk 3Mpa C24") == {"MPa": "3", "strength class": "C24"}


def test_identical_product_matches():
    r = compare(ref("KERGPLOKK TALDMIKUPLOKK 490X185X350MM", "Fibo"),
                prod("KERGPLOKK TALDMIKUPLOKK 490X185X350MM", "Fibo"))
    assert r.status == "matched"


def test_different_model_same_size_is_never_matched():
    r = compare(ref("Kergplokk Bauroc Acoustic 100x200x600mm", "Bauroc"),
                prod("PLOKK BAUROC CLASSIC 100X200X600MM", "Bauroc"))
    assert r.status != "matched"


def test_u_block_is_not_a_plain_block():
    r = compare(ref("U-plokk Columbia 190x190x390", "Columbia Kivi"),
                prod("PLOKK COLUMBIA HALL 190X190X390MM"))
    assert r.status != "matched"


def test_u_block_differs_only_by_prefix():
    r = compare(ref("U-plokk Columbia hall 190x190x390", "Columbia"),
                prod("PLOKK COLUMBIA HALL 190X190X390MM", "Columbia"))
    assert r.status != "matched"


def test_store_without_brand_is_uncertain_not_rejected():
    r = compare(ref("Silikaattellis Silroc 250x120x65mm valge", "Silroc"),
                prod("SILIKAATTELLIS VALGE 65X120X250MM"))
    assert r.status == "uncertain"
    assert any("brand not stated" in x for x in r.reasons)


def test_store_with_a_different_brand_is_rejected():
    r = compare(ref("Bituumenmastiks Aquastop 2.5kg", "Aquastop", pack="2.5 kg"),
                prod("BITUUMENMASTIKS WEBERTEC 2,5KG", "Weber"))
    assert r.status == "no match"


def test_size_from_attributes_when_title_has_none():
    r = compare(ref("Plokk Bauroc Classic 200x200x600mm", "Bauroc"),
                prod("Kergplokk CLASSIC 200", "Bauroc", size="200 × 200 × 600 mm"))
    assert r.status == "matched", r.reasons


def test_size_from_attributes_must_agree():
    r = compare(ref("Plokk Bauroc Classic 200x200x600mm", "Bauroc"),
                prod("Kergplokk CLASSIC 100", "Bauroc", size="200 × 100 × 600 mm"))
    assert r.status == "no match"


def test_model_numbers_must_agree():
    r = compare(ref("Bituumenmastiks Webertec Superflex 10 30kg", "Weber", pack="30 kg"),
                prod("BITUUMENMASTIKS WEBERTEC SUPERFLEX 20 30KG", "Weber"))
    assert r.status == "no match"


def test_size_number_in_title_is_not_a_model_number():
    # "CLASSIC 200" names the 200 mm width, which the size check already covers
    r = compare(ref("Plokk Bauroc Classic 200x200x600mm", "Bauroc"),
                prod("Kergplokk CLASSIC 200", "Bauroc", size="200 × 200 × 600 mm"))
    assert not any("number" in x for x in r.reasons)


def test_reference_size_number_found_in_store_dimensions():
    # client list: "Plokk bauroc ECOTERM+ 375"; store: "... 375X200X600MM"
    r = compare(ref("Plokk bauroc ECOTERM+ 375", "Bauroc"),
                prod("PLOKK BAUROC ECOTERM PLUS 375X200X600MM", "Bauroc"))
    assert not any("number" in x for x in r.reasons), r.reasons


def test_title_and_attribute_sizes_disagree_is_flagged():
    r = compare(ref("Plokk Bauroc Classic 200x200x600mm", "Bauroc"),
                prod("PLOKK BAUROC CLASSIC 200X200X600MM", "Bauroc", size="100 × 200 × 600 mm"))
    assert r.status == "uncertain"
    assert any("disagree" in x for x in r.reasons)


def test_dimensions_must_agree():
    r = compare(ref("Silikaattellis Silroc 250x120x65mm valge", "Silroc"),
                prod("SILIKAATTELLIS SILROC 250X120X88MM VALGE", "Silroc"))
    assert r.status == "no match"


def test_strength_from_description():
    r = compare(ref("KERGPLOKK FIBO 3MPA 200x185x480", "Fibo"),
                prod("KERGPLOKK FIBO 200X185X480MM", "Fibo", specs="survetugevus 5 MPa"))
    assert r.status == "no match"
    r = compare(ref("KERGPLOKK FIBO 3MPA 200x185x480", "Fibo"),
                prod("KERGPLOKK FIBO 200X185X480MM", "Fibo"))
    assert r.status == "uncertain"  # strength not stated: flag, don't guess


def test_pack_size_must_agree():
    r = compare(ref("Tsement CEM I 52,5R valge 25kg", "Uninaks", pack="25 kg"),
                prod("VALGE TSEMENT UNINAKS 5KG CEM I 52,5R", "Uninaks"))
    assert r.status == "no match"


def test_price_per_kg_needs_conversion():
    r = compare(ref("Krohv Sakret 25kg", "Sakret", pack="25 kg"),
                prod("KROHV SAKRET", "Sakret", unit="kg"))
    assert r.status == "uncertain"


def test_unspecified_pack_is_uncertain():
    r = compare(ref("Höövelmaterjal 45x95x3000mm", pack=""), prod("HÖÖVELMATERJAL 45X95X3000MM"))
    assert r.status == "uncertain"


def test_two_fitting_products_with_different_prices_are_flagged():
    a = prod("BITUUMENMASTIKS AQUASTOP 2,5KG", regular=24.79)
    b = prod("BITUUMENMASTIKS AQUASTOP 2,5KG", regular=19.99)
    r = best_match(ref("BITUUMENMASTIKS AQUASTOP 2,5KG", "Aquastop", pack="2.5 kg"), [a, b])
    assert r.status == "uncertain"


def test_no_candidates():
    assert best_match(ref("Anything"), []).status == "no match"


# Found by cross-checking the full Puumarket run against the client's own links (2026-11-30)
def test_two_letter_model_code_is_a_different_product():
    # Knauf Brio WF is a different, dearer board than Brio
    r = compare(ref("Kipskiudplaat Brio 18x600x1200mm", "Knauf"),
                prod("Kipskiudplaat Brio WF 18x600x1200mm", "Knauf"))
    assert r.status != "matched"
    assert any("wf" in x for x in r.reasons)


def test_estonian_and_is_not_a_model_code():
    r = compare(ref("Müüri- ja krohvisegu ZM 25kg", "Sakret", pack="25 kg"),
                prod("Müüri krohvisegu ZM 25kg", "Sakret", unit="bag"))
    assert not any("ja" in x.split() for x in r.reasons)


def test_brio_picks_the_plain_board_over_the_wf_board():
    plain = prod("Kipskiudplaat Brio 18x600x1200mm", "Knauf", regular=38.95)
    wf = prod("Kipskiudplaat Brio WF 18x600x1200mm", "Knauf", regular=54.95)
    r = best_match(ref("Kipskiudplaat Brio 18x600x1200mm", "Knauf"), [wf, plain])
    assert r.status == "matched" and r.product is plain


def test_uncertain_result_shows_the_closest_candidate():
    # all three need review (roll, no pack in the reference), but the one with
    # no title difference must be the one shown to the reviewer
    x_plus = prod("Aurutõke INTELLO X PLUS 1,5x50m", "Pro Clima", unit="roll", regular=408.9)
    plus = prod("Aurutõke INTELLO PLUS 1,5x50m", "Pro Clima", unit="roll", regular=369.9)
    plain = prod("Aurutõke INTELLO 1,5x50m", "Pro Clima", unit="roll", regular=347.9)
    r = best_match(ref("Aurutõke INTELLO 1,5x50m", "Pro Clima", pack=""), [x_plus, plus, plain])
    assert r.status == "uncertain" and r.product is plain


def test_letter_digit_model_codes_must_agree():
    # JC70 and M300 are different Naks concretes
    r = compare(ref("JOOTEBETOON NAKS JC70 25KG", "Uninaks", pack="25 kg"),
                prod("Jootebetoon Naks M300 25kg", "Uninaks", unit="bag"))
    assert r.status == "no match"
    assert any("jc70" in x for x in r.reasons)


def test_same_letter_digit_code_still_matches():
    r = compare(ref("GRANIITBETOON NAKS M500 25KG", "Uninaks", pack="25 kg"),
                prod("Graniitbetoon NAKS M500 25kg", "Uninaks", unit="bag"))
    assert r.status == "matched"


def test_store_title_missing_the_code_is_uncertain():
    r = compare(ref("Plokiliim Bauroc PL50 25kg", "Bauroc", pack="25 kg"),
                prod("Plokiliim Bauroc 25kg", "Bauroc", unit="bag"))
    assert r.status == "uncertain"


def test_units_and_strength_classes_are_not_codes():
    assert model_codes("Saematerjal C24 50x100mm (9,83m2) 20L 25kg") == set()
    assert model_codes("Jootebetoon Naks JC70 / PL-50") == {"jc70", "pl50"}


# Puumarket, checked in the browser 2026-11-30: plain Bauroc adhesive is for "üle +5°C";
# the "talvine" (winter) one "sobivad kasutamiseks kuni temperatuurini -10°C".
def test_sub_zero_reference_is_not_the_summer_product():
    r = compare(ref("POORBETOONILIIM BAUROC -10°C 25KG", "Bauroc", pack="25 kg"),
                prod("Poorbetooniliim 25kg", "Bauroc", unit="bag",
                     specs="Tavalised bauroc liimsegud sobivad kasutamiseks temperatuuril üle +5°C."))
    assert r.status == "no match"
    assert any("winter" in x for x in r.reasons)


def test_sub_zero_reference_matches_the_winter_product_stating_that_temperature():
    r = compare(ref("POORBETOONILIIM BAUROC -10°C 25KG", "Bauroc", pack="25 kg"),
                prod("Poorbetooniliim talvine 25kg", "Bauroc", unit="bag",
                     specs="Talvised liimsegud sobivad kasutamiseks kuni temperatuurini -10°C"))
    assert r.status == "matched"


def test_winter_product_without_the_reference_temperature_is_uncertain():
    r = compare(ref("POORBETOONILIIM BAUROC -10°C 25KG", "Bauroc", pack="25 kg"),
                prod("Poorbetooniliim talvine 25kg", "Bauroc", unit="bag"))
    assert r.status == "uncertain"


def test_winter_store_product_is_not_the_normal_one():
    r = compare(ref("Graniitbetoon NAKS M500 25kg", "Uninaks", pack="25 kg"),
                prod("Graniitbetoon NAKS M500 25kg talvine", "Uninaks", unit="bag"))
    assert r.status == "no match"


def test_two_store_listings_with_the_same_title_are_flagged_even_at_the_same_price():
    # Puumarket lists two akaatsia plywood boards with one title, one price, but
    # different store codes, suppliers and stock (checked in the browser 2026-11-30)
    a = prod("Veekindel vineer I F/F akaatsia 15x1250x2500mm", regular=48.0, sale=38.4)
    b = prod("Veekindel vineer I F/F akaatsia 15x1250x2500mm", regular=48.0, sale=38.4)
    a.sku, b.sku = "7814-119164", "21070-119433"
    r = best_match(ref("Veekindel vineer I F/F akaatsia 15x1250x2500mm"), [a, b])
    assert r.status == "uncertain"
    assert "2 store listings fit" in r.reasons[0]


def test_the_same_listing_twice_is_still_one_match():
    a = prod("Kipskiudplaat Brio 18x600x1200mm", "Knauf")
    a.sku = "1-1"
    assert best_match(ref("Kipskiudplaat Brio 18x600x1200mm", "Knauf"), [a, a]).status == "matched"


def test_slash_model_codes_must_agree():
    r = compare(ref("Kipsplaat Akustik 12/25Q 12,5x1200x2000mm must", "Knauf"),
                prod("Kipsplaat Akustik 12/25R 12,5x1200x2000mm must", "Knauf"))
    assert r.status == "no match"


def test_single_mm_sizes_must_agree():
    r = compare(ref("Krohv 5370 Kratz silikoon 1,5mm 25kg", "Sakret", pack="25 kg"),
                prod("Krohv 5370 Kratz silikoon 2,0mm 25kg", "Sakret", unit="bag"))
    assert r.status == "no match"
    same = compare(ref("Krohv 5370 Kratz silikoon 2mm 25kg", "Sakret", pack="25 kg"),
                   prod("Krohv 5370 Kratz silikoon 2,0mm 25kg", "Sakret", unit="bag"))
    assert same.status == "matched"


def test_compound_word_variant_is_not_an_exact_match():
    r = compare(ref("Katusekivi reakivi Benders Palema punane", "Benders"),
                prod("Katusekivi reakivi Benders Palema tellisepunane", "Benders"))
    assert r.status != "matched"

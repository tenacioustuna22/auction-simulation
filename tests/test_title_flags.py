"""Tests for the card list and the title rules (grade and flags)."""

import pytest

from ebay_study.cards import CARDS, CARDS_BY_SLUG, included_cards
from ebay_study.title_flags import card_numbers, grade, title_flags

CHARIZARD = CARDS_BY_SLUG["charizard-ex-151-199"]
BLASTOISE = CARDS_BY_SLUG["blastoise-ex-151-200"]
VENUSAUR = CARDS_BY_SLUG["venusaur-ex-151-198"]
SHINY_CHARIZARD = CARDS_BY_SLUG["charizard-vmax-shf-sv107"]


def test_card_list_is_consistent():
    assert len({c.slug for c in CARDS}) == len(CARDS)
    for card in included_cards():
        assert card.product_id is not None and card.group_id is not None
    assert {c.slug for c in CARDS if c.excluded} >= {"mew-ex-151-205", "magikarp-pal-203"}
    assert len(included_cards()) == 18


@pytest.mark.parametrize("title, expected", [
    ("Pokémon Card PSA 10 GEM MT Charizard ex 199/165", "PSA 10"),
    ("PSA10 Charizard VMAX SV107/SV122 Shining Fates", "PSA 10"),
    ("Charizard ex PSA9: Obsidian Flames 223/197", "PSA 9"),
    ("CGC Pristine 10 Charizard ex", "CGC 10"),
    ("Becketts 9.5 Umbreon EX 161/131", "BECKETT 9.5"),
    ("BGS 9.5 Greninja ex 214/167", "BGS 9.5"),
    ("Zapdos Ex 202/165 - ARK Grading 10 - Pristine", "ARK 10"),
    ("PACK FRESH Charizard ex 223/197 POSSIBLE PSA 10", "ungraded"),
    ("Rayquaza VMAX 218/203 tcg PCG PRISTINE-10", "graded ?"),
    ("Pokemon TCG 151 Squirtle & Blastoise ex 170 & 200/165", "ungraded"),  # "TCG 151" isn't a grade
    ("Charizard ex 199/165 Special Illustration Rare NM", "ungraded"),
])
def test_grade(title, expected):
    assert grade(title) == expected


def test_card_numbers():
    assert card_numbers("Charizard ex 199/165 & 198 / 165") == ["199", "198"]
    assert card_numbers("Charizard VMAX Sv107/Sv122") == ["sv107"]
    assert card_numbers("Alakazam ex 065/165") == ["65"]
    assert card_numbers("Umbreon VMAX TG23/TG30") == ["tg23"]


@pytest.mark.parametrize("card, title, expected", [
    (CHARIZARD, "Pokémon TCG Charizard ex Scarlet & Violet-151 199/165 Holo Special Illustration", []),
    (BLASTOISE, "Pokemon Japanese - 151 - Venusaur Ex - 200/165 SAR", ["wrong card", "lot", "foreign"]),
    (BLASTOISE, "Pokémon TCG Blastoise ex 151 Japanese 202/165 Holo", ["wrong card", "foreign"]),
    (CHARIZARD, "Venusaur ex 198/165 Charizard ex 199/165 Blastoise ex 200/165 Pokemon 151 SET", ["lot"]),
    (VENUSAUR, "2x Venusaur ex 198/165 Special Illustration Rare 151", ["lot"]),
    (VENUSAUR, "Venasaur EX - 198/165 - Special Illustration Rare", []),  # common misspelling
    (CHARIZARD, "Charizard ex 199/165 Pokemon 151 - MP see pics", ["damaged"]),
    (CHARIZARD, "Charizard ex S&V 151 199/165 Holo PRINTER ERROR", ["altered"]),
    (SHINY_CHARIZARD, "2020 VMAX CHARIZARD VMAX HP330 GOLD FOIL POKEMON CARD SV107/SV122", ["fake"]),
    (SHINY_CHARIZARD, "PSA 10 Charizard VMAX SV107/SV122 Shining Fates", []),
    (CHARIZARD, "Charizard ex 199/165 330 HP Full Art", []),  # hit points, not "heavily played"
])
def test_title_flags(card, title, expected):
    assert title_flags(title, card) == expected


def test_removed_listing_and_no_bids():
    assert title_flags("406149994873", CHARIZARD, removed=True) == ["removed listing"]
    assert title_flags("Charizard ex 199/165", CHARIZARD, bids=None) == ["no bids"]

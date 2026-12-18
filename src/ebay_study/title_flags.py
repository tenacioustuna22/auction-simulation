"""Read the grade from a listing title and flag titles that aren't the searched card.

Product Research rows have no item specifics, only the title, so everything
here is a keyword rule on the title. The rules were written after reading the
flagged titles by hand (December 2026). They are deliberately conservative: a
title is flagged only when it says something specific, such as "Japanese",
"lot", "damaged" or another card number.

Flags that mean "drop this sale" are in ``DROP_FLAGS``. ``removed listing``
(eBay replaced the title with the item number) is recorded but not dropped;
that decision is still open.
"""

import re

from ebay_study.cards import CARDS, Card

GRADERS = r"psa|cgc|bgs|becketts?|bas|ace|cga|tag|ark|sgc|icg|tcg"
_GRADE = re.compile(rf"\b({GRADERS})\s*(?:grading\s*)?(?:pristine\s*)?(10|[1-9](?:\.5)?)\b", re.I)
_GRADED_WORD = re.compile(r"\b(psa|cgc|bgs|beckett|cga|sgc|graded|black label)\b|pristine[- ]?10", re.I)
_RAW_HINT = re.compile(r"(possible|potential|candidate|worthy|ready)\s+psa", re.I)
_CARD_NUMBER = re.compile(r"\b(?:tg|gg|sv)?\d{1,3}\s?/\s?(?:tg|gg|sv)?\d{2,3}\b|\bsvp ?\d{2,3}\b", re.I)

# Other Pokémon whose name in a title signals a lot or a different card.
_OTHER_POKEMON = sorted({card.title_word for card in CARDS if card.excluded is None} | {
    "squirtle", "wartortle", "charmander", "charmeleon", "bulbasaur", "ivysaur", "gastly",
    "glaceon", "dewgong", "mewtwo", "latios", "mesprit",
})
# Spellings sellers use for a card's name, where they differ from its title word.
_NAME_PATTERNS = {"venusaur": r"venu?s?a?saur|venasaur"}

RULES: tuple[tuple[str, re.Pattern], ...] = (
    ("foreign", re.compile(r"japan|\bjpn\b|\bjp\b|\bjap\b|sv2a|korean|chinese|\bkor\b|thai|indonesian", re.I)),
    ("lot", re.compile(r"\blot\b|bundle|\b\d+ ?x\b|\bx ?\d+\b|triple|sequential|set of|complete|collection"
                       r"|sealed|\btrio\b|\b\d+ cards\b|\bplus\b", re.I)),
    ("fake", re.compile(r"gold foil|\bhp ?\d{3,}|custom|proxy|orica|replica|non[- ]?genuine|not genuine|fake"
                        r"|\bdiy\b|gift|fan art", re.I)),
    ("damaged", re.compile(r"filler|damaged|\bdmg\b|heavily|\bmp\b|moderate|crease|crimp|\(hp\)|- hp$|\| hp \|",
                           re.I)),
    ("altered", re.compile(r"signed|misprint|error|autograph", re.I)),
)
DROP_FLAGS = frozenset({"foreign", "wrong card", "lot", "fake", "damaged", "altered", "no bids"})


def grade(title: str) -> str:
    """Return the grade written in a title, such as "PSA 10", or "ungraded".

    Titles that mention grading without a readable grade return "graded ?".
    Titles advertising a raw card as a grading candidate ("possible PSA 10")
    count as ungraded.
    """
    if _RAW_HINT.search(title):
        return "ungraded"
    match = _GRADE.search(title)
    if match:
        company = match.group(1).upper()
        if company.startswith("BECKETT"):
            company = "BECKETT"
        return f"{company} {match.group(2)}"
    return "graded ?" if _GRADED_WORD.search(title) else "ungraded"


def card_numbers(title: str) -> list[str]:
    """The card-number prefixes in a title, lowercased and without leading zeros.

    For example "Charizard ex 199/165" gives ["199"] and "SV107/SV122" gives ["sv107"].
    """
    prefixes = []
    for found in _CARD_NUMBER.findall(title):
        prefix = re.sub(r"\s", "", found.lower()).split("/")[0]
        prefixes.append(prefix.lstrip("0") or "0")
    return prefixes


def title_flags(title: str, card: Card, removed: bool = False, bids: int | None = 1) -> list[str]:
    """List the reasons a sale might not be the searched card, in a fixed order.

    Args:
        title: The listing title.
        card: The card that was searched for.
        removed: True if eBay removed the listing (the title is then an item number).
        bids: Number of bids; None means the auction sold without bids (e.g. through Buy It Now).
    """
    if removed:
        return ["removed listing"]
    lower = title.lower()
    flags = []
    name = _NAME_PATTERNS.get(card.title_word, re.escape(card.title_word))
    numbers = card_numbers(title)
    if not re.search(name, lower) or (numbers and card.number_prefix not in numbers):
        flags.append("wrong card")
    others = [p for p in _OTHER_POKEMON if p != card.title_word and re.search(rf"\b{p}", lower)]
    if others or len(set(numbers)) > 1:
        flags.append("lot")
    for flag, pattern in RULES:
        if flag not in flags and pattern.search(title):
            flags.append(flag)
    if bids is None:
        flags.append("no bids")
    return flags

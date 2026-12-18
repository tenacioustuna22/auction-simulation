"""The cards in the study and their TCGplayer matches.

Each card is identified by the search slug used to name its pasted Product
Research file (``data/raw/ebay/{slug}_{start}_{end}.txt``). Cards that were
collected but left out of the analysis stay listed, with the reason, so the
record of what was collected and why it was dropped lives in one place.

TCGplayer IDs come from TCGCSV's product lists for Pokémon (category 3):
``https://tcgcsv.com/tcgplayer/3/{group_id}/products``. Each card matched
exactly one product, priced under the "Holofoil" sub-type.
"""

from dataclasses import dataclass

POKEMON_CATEGORY = 3


@dataclass(frozen=True)
class Card:
    """One searched card: its name, set, number, and TCGplayer product."""

    slug: str
    name: str
    set_name: str
    number: str
    group_id: int | None
    product_id: int | None
    title_word: str  # a word every genuine title for this card contains
    excluded: str | None = None  # reason the card is left out, if it is

    @property
    def number_prefix(self) -> str:
        """The part of the card number before the slash, lowercased (e.g. "199", "tg23")."""
        return self.number.split("/")[0].lower().lstrip("0") or "0"


CARDS: tuple[Card, ...] = (
    Card("charizard-ex-151-199", "Charizard ex", "Scarlet & Violet 151", "199/165", 23237, 517045, "charizard"),
    Card("venusaur-ex-151-198", "Venusaur ex", "Scarlet & Violet 151", "198/165", 23237, 517044, "venusaur"),
    Card("blastoise-ex-151-200", "Blastoise ex", "Scarlet & Violet 151", "200/165", 23237, 517046, "blastoise"),
    Card("alakazam-ex-151-201", "Alakazam ex", "Scarlet & Violet 151", "201/165", 23237, 517047, "alakazam"),
    Card("zapdos-ex-151-202", "Zapdos ex", "Scarlet & Violet 151", "202/165", 23237, 517048, "zapdos"),
    Card("erikas-invitation-151-203", "Erika's Invitation", "Scarlet & Violet 151", "203/165", 23237, 517049, "erika"),
    Card("charizard-ex-obf-223", "Charizard ex", "Obsidian Flames", "223/197", 23228, 509980, "charizard"),
    Card("lugia-v-sit-186", "Lugia V (Alternate Full Art)", "Silver Tempest", "186/195", 3170, 451834, "lugia"),
    Card("giratina-v-lor-186", "Giratina V (Alternate Full Art)", "Lost Origin", "186/196", 3118, 284137, "giratina"),
    Card("umbreon-vmax-brs-tg23", "Umbreon VMAX", "Brilliant Stars Trainer Gallery", "TG23/TG30", 3020, 264206, "umbreon"),
    Card("gengar-vmax-fst-271", "Gengar VMAX (Alternate Art Secret)", "Fusion Strike", "271/264", 2906, 253266, "gengar"),
    Card("umbreon-vmax-evs-215", "Umbreon VMAX (Alternate Art Secret)", "Evolving Skies", "215/203", 2848, 246723, "umbreon"),
    Card("rayquaza-vmax-evs-218", "Rayquaza VMAX (Alternate Art Secret)", "Evolving Skies", "218/203", 2848, 246733, "rayquaza"),
    Card("pikachu-ex-ssp-238", "Pikachu ex", "Surging Sparks", "238/191", 23651, 590027, "pikachu"),
    Card("latias-ex-ssp-239", "Latias ex", "Surging Sparks", "239/191", 23651, 589985, "latias"),
    Card("greninja-ex-twm-214", "Greninja ex", "Twilight Masquerade", "214/167", 23473, 550258, "greninja"),
    Card("umbreon-ex-pre-161", "Umbreon ex", "Prismatic Evolutions", "161/131", 23821, 610516, "umbreon"),
    Card("charizard-vmax-shf-sv107", "Charizard VMAX", "Shining Fates: Shiny Vault", "SV107/SV122", 2781, 232496, "charizard"),
    # Collected, then excluded.
    Card("mew-ex-151-205", "Mew ex", "Scarlet & Violet 151", "205/165", None, None, "mew",
         excluded="The gold metal Mew ex from the 151 Ultra-Premium Collection shares the number and price range, "
                  "and often isn't labeled; the Japanese version shares the number too."),
    Card("magikarp-pal-203", "Magikarp", "Paldea Evolved", "203/193", None, None, "magikarp",
         excluded="Reprinted under the same number in the 30th Celebration Classic Collection "
                  "(about September 16, 2026), inside the 2026 after period."),
    Card("mtg-the-one-ring", "The One Ring", "Magic: The Gathering", "", None, None, "ring",
         excluded="Magic dropped: too few Australian auctions."),
    Card("mtg-sheoldred-the-apocalypse", "Sheoldred, the Apocalypse", "Magic: The Gathering", "", None, None,
         "sheoldred", excluded="Magic dropped: too few Australian auctions."),
)

CARDS_BY_SLUG: dict[str, Card] = {card.slug: card for card in CARDS}


def included_cards() -> list[Card]:
    """Return the cards that are in the analysis."""
    return [card for card in CARDS if card.excluded is None]

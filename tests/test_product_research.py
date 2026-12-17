"""Tests for parsing pasted eBay Product Research results."""

from datetime import date
from pathlib import Path

import pytest

from ebay_study.product_research import (
    check_rows,
    parse_filename,
    parse_money,
    parse_product_research,
)

# Mirrors the structure of a real paste: the first row lost its image
# caption when copied, the second is a normal row, the third was removed by
# eBay (its title is replaced by the item number), and the fourth is a
# multi-quantity fixed-price listing with no bids.
SAMPLE = """\
Card A PSA 10 223/197
Edit

$1,964.65
Auction
$9.58
0% Free shipping
1
$1,964.65
110
Aug 31, 2025
Card B 223/197 Holo
, preview full size image
Card B 223/197 Holo
Edit

$92.48
Auction
$0.00
100% Free shipping
1
$92.48
42
Nov 11, 2025
This listing has been removed for a policy violation.

406149994873
Edit

$87.83
Auction
$0.00
100% Free shipping
1
$87.83
6
Aug 28, 2025
Card C bulk
, preview full size image
Card C bulk
Edit

$0.90
Fixed price
$1.16
0% Free shipping
10
$8.95
–
Feb 9, 2025
"""


@pytest.fixture
def rows():
    return parse_product_research(SAMPLE)


def test_one_record_per_row(rows):
    assert len(rows) == 4


def test_titles_and_removed_flag(rows):
    assert [r.title for r in rows] == [
        "Card A PSA 10 223/197", "Card B 223/197 Holo", "406149994873", "Card C bulk"
    ]
    assert [r.removed for r in rows] == [False, False, True, False]


def test_values_of_a_normal_row(rows):
    r = rows[1]
    assert r.price == 92.48
    assert r.listing_format == "Auction"
    assert r.shipping == 0.0
    assert r.free_shipping_pct == 100
    assert r.total_sold == 1
    assert r.item_sales == 92.48
    assert r.bids == 42
    assert r.date_sold == date(2025, 11, 11)


def test_thousands_separator():
    assert parse_money("$1,964.65") == 1964.65


def test_dash_means_no_bids(rows):
    assert rows[3].bids is None
    assert rows[3].listing_format == "Fixed price"


def test_cut_off_row_raises():
    with pytest.raises(ValueError, match="cut off"):
        parse_product_research("Card A\nEdit\n$1.00\nAuction\n")


def test_malformed_value_raises():
    bad = SAMPLE.replace("$92.48\nAuction", "92.48\nAuction", 1)
    with pytest.raises(ValueError, match="Card B"):
        parse_product_research(bad)


def test_filename_gives_search_and_window():
    search, start, end = parse_filename(Path("charizard-ex-obf-223_2025-08-17_2025-12-13.txt"))
    assert search == "charizard-ex-obf-223"
    assert (start, end) == (date(2025, 8, 17), date(2025, 12, 13))


def test_check_rows_flags_out_of_window_dates(rows):
    problems = check_rows(rows, date(2025, 8, 17), date(2025, 12, 13))
    # Only the fixed-price row (Feb 9) falls outside; its 10 sales are allowed.
    assert len(problems) == 1
    assert "Card C bulk" in problems[0]


def test_check_rows_flags_auction_with_several_sales(rows):
    multi = rows[1].__class__(**{**rows[1].__dict__, "total_sold": 2})
    problems = check_rows([multi], date(2025, 1, 1), date(2025, 12, 31))
    assert any("total sold 2" in p for p in problems)


def test_ebay_shipping_label():
    text = SAMPLE.replace("$92.48\nAuction\n$0.00\n100% Free shipping", "$92.48\nAuction\n$0.00\neBay shipping", 1)
    r = parse_product_research(text)[1]
    assert r.ebay_shipping is True
    assert r.free_shipping_pct is None
    assert r.shipping == 0.0

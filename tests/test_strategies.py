"""Tests for bidding strategies."""

import numpy as np

from auction_sim.strategies import (
    first_price_equilibrium_bid,
    truthful_bid,
    truthful_bid_with_reserve,
)


def test_first_price_bid_two_bidders() -> None:
    """With 2 bidders, each bids half their value."""
    values = np.array([[0.8, 0.4], [0.6, 1.0]])
    np.testing.assert_allclose(
        first_price_equilibrium_bid(values), [[0.4, 0.2], [0.3, 0.5]]
    )


def test_first_price_bid_five_bidders() -> None:
    """With 5 bidders, each bids 4/5 of their value."""
    values = np.array([[0.5, 0.25, 1.0, 0.75, 0.0]])
    np.testing.assert_allclose(
        first_price_equilibrium_bid(values), [[0.4, 0.2, 0.8, 0.6, 0.0]]
    )


def test_first_price_bid_leaves_values_unchanged() -> None:
    """Computing bids does not modify the values array."""
    values = np.array([[0.8, 0.4], [0.6, 1.0]])
    original = values.copy()
    first_price_equilibrium_bid(values)
    np.testing.assert_array_equal(values, original)


def test_truthful_bid_equals_values() -> None:
    """Truthful bids are exactly the values."""
    values = np.array([[0.8, 0.4], [0.6, 1.0]])
    np.testing.assert_array_equal(truthful_bid(values), values)


def test_truthful_bid_returns_copy() -> None:
    """Changing the bids does not change the values."""
    values = np.array([[0.8, 0.4], [0.6, 1.0]])
    bids = truthful_bid(values)
    bids[0, 0] = 999.0
    assert values[0, 0] == 0.8


def test_truthful_bid_with_reserve_ignores_reserve() -> None:
    """With a reserve, truthful bids are still the values, returned as a copy."""
    values = np.array([[0.8, 0.4], [0.6, 1.0]])
    bids = truthful_bid_with_reserve(values, 0.5)
    np.testing.assert_array_equal(bids, values)
    bids[0, 0] = 999.0
    assert values[0, 0] == 0.8

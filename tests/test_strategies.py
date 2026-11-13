"""Tests for bidding strategies."""

import numpy as np

from auction_sim.strategies import (
    first_price_equilibrium_bid,
    first_price_equilibrium_bid_with_reserve,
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


def test_first_price_reserve_bid_hand_worked_example() -> None:
    """n = 2, r = 0.5, v = 0.8: 0.4 + 0.25 / 1.6 = 0.55625; v = 0.3 stays out."""
    values = np.array([[0.8, 0.3]])
    np.testing.assert_allclose(
        first_price_equilibrium_bid_with_reserve(values, 0.5), [[0.55625, 0.0]]
    )


def test_first_price_reserve_bid_at_reserve_equals_reserve() -> None:
    """A bidder whose value equals the reserve bids exactly the reserve."""
    values = np.array([[0.4, 0.1, 0.2]])
    np.testing.assert_allclose(
        first_price_equilibrium_bid_with_reserve(values, 0.4)[0, 0], 0.4
    )


def test_first_price_reserve_bid_with_zero_reserve_matches_no_reserve() -> None:
    """A reserve of 0 gives the no-reserve equilibrium bid, including at v = 0."""
    values = np.array([[0.5, 0.25, 1.0, 0.75, 0.0]])
    np.testing.assert_allclose(
        first_price_equilibrium_bid_with_reserve(values, 0.0),
        first_price_equilibrium_bid(values),
    )


def test_first_price_reserve_bid_between_reserve_and_value() -> None:
    """Participants bid at least the reserve and at most their value."""
    values = np.random.default_rng(5).uniform(size=(2_000, 5))
    bids = first_price_equilibrium_bid_with_reserve(values, 0.3)
    in_auction = values >= 0.3
    assert np.all(bids[in_auction] >= 0.3 - 1e-12)
    assert np.all(bids[in_auction] <= values[in_auction] + 1e-12)
    assert np.all(bids[~in_auction] == 0.0)

"""Tests for auction formats."""

import numpy as np

from auction_sim.formats import (
    first_price_revenue,
    first_price_revenue_with_reserve,
    second_price_revenue,
    second_price_revenue_with_reserve,
)


def test_first_price_revenue_is_highest_bid() -> None:
    """First-price revenue is the highest bid in each auction."""
    bids = np.array([[0.2, 0.9, 0.5], [0.7, 0.1, 0.3]])
    np.testing.assert_array_equal(first_price_revenue(bids), [0.9, 0.7])


def test_second_price_revenue_is_second_highest_bid() -> None:
    """Second-price revenue is the second-highest bid in each auction."""
    bids = np.array([[0.2, 0.9, 0.5], [0.7, 0.1, 0.3]])
    np.testing.assert_array_equal(second_price_revenue(bids), [0.5, 0.3])


def test_second_price_revenue_with_tie_at_top() -> None:
    """If the top two bids tie, the winner pays that tied bid."""
    bids = np.array([[0.6, 0.6, 0.2]])
    np.testing.assert_array_equal(second_price_revenue(bids), [0.6])


def test_second_price_revenue_leaves_bids_unchanged() -> None:
    """Finding the second-highest bid does not rearrange the bids array."""
    bids = np.array([[0.2, 0.9, 0.5], [0.7, 0.1, 0.3]])
    original = bids.copy()
    second_price_revenue(bids)
    np.testing.assert_array_equal(bids, original)


def test_revenue_has_one_entry_per_auction() -> None:
    """Both formats return a 1-D array with one revenue per auction."""
    bids = np.random.default_rng(0).uniform(size=(1_000, 5))
    assert first_price_revenue(bids).shape == (1_000,)
    assert second_price_revenue(bids).shape == (1_000,)


def test_second_price_with_reserve_cases() -> None:
    """Winner pays max(reserve, second bid); unsold (0) if no bid reaches the reserve."""
    bids = np.array([[0.9, 0.3], [0.9, 0.7], [0.4, 0.2], [0.5, 0.1]])
    np.testing.assert_array_equal(
        second_price_revenue_with_reserve(bids, 0.5), [0.5, 0.7, 0.0, 0.5]
    )


def test_second_price_with_zero_reserve_matches_no_reserve() -> None:
    """A reserve of 0 never binds for nonnegative bids."""
    bids = np.random.default_rng(0).uniform(size=(1_000, 5))
    np.testing.assert_array_equal(
        second_price_revenue_with_reserve(bids, 0.0), second_price_revenue(bids)
    )


def test_first_price_revenue_with_reserve_cases() -> None:
    """Highest bid if it reaches the reserve (including exactly), else unsold."""
    bids = np.array([[0.7, 0.2], [0.5, 0.0], [0.4, 0.3]])
    np.testing.assert_array_equal(
        first_price_revenue_with_reserve(bids, 0.5), [0.7, 0.5, 0.0]
    )


def test_first_price_revenue_with_zero_reserve_matches_no_reserve() -> None:
    """A reserve of 0 never binds."""
    bids = np.array([[0.2, 0.9, 0.5], [0.7, 0.1, 0.3]])
    np.testing.assert_array_equal(
        first_price_revenue_with_reserve(bids, 0.0), first_price_revenue(bids)
    )

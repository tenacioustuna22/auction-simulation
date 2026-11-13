"""Tests for diagnostics."""

import numpy as np

from auction_sim.diagnostics import (
    best_reserve_band,
    paired_difference_by_reserve,
    second_price_reserve_breakdown,
    standard_error,
    z_score,
)
from auction_sim.formats import second_price_revenue, second_price_revenue_with_reserve


def test_z_score_hand_worked_example() -> None:
    """Mean 3, standard error sqrt(0.5), expected 2: z = 1 / sqrt(0.5) = sqrt(2)."""
    revenue = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
    np.testing.assert_allclose(z_score(revenue, expected=2.0), np.sqrt(2))


def test_z_score_is_zero_when_mean_equals_expected() -> None:
    """No gap between mean and expected value gives a z-score of 0."""
    revenue = np.array([1.0, 2.0, 3.0])
    assert z_score(revenue, expected=2.0) == 0


def test_z_score_is_negative_below_expected() -> None:
    """A mean below the expected value gives a negative z-score."""
    revenue = np.array([1.0, 2.0, 3.0])
    assert z_score(revenue, expected=2.5) < 0


def test_standard_error_hand_worked_example() -> None:
    """Standard deviation sqrt(2.5) over sqrt(5) gives sqrt(0.5)."""
    np.testing.assert_allclose(
        standard_error(np.array([1.0, 2.0, 3.0, 4.0, 5.0])), np.sqrt(0.5)
    )


def test_best_reserve_band_ties_and_clear_losers() -> None:
    """An identical row is tied with the best; a row far below is not."""
    revenue = np.array(
        [
            [0.0, 0.0, 0.0, 0.0],
            [1.0, 1.2, 0.8, 1.0],
            [1.0, 1.2, 0.8, 1.0],
        ]
    )
    best, low, high = best_reserve_band(revenue, [0.0, 0.1, 0.2])
    assert best == 0.1
    assert (low, high) == (0.1, 0.2)


def test_reserve_breakdown_hand_worked_example() -> None:
    """One auction sold at the reserve, one unaffected, one unsold."""
    values = np.array([[0.9, 0.3], [0.9, 0.7], [0.4, 0.2]])
    breakdown = second_price_reserve_breakdown(values, 0.5)
    np.testing.assert_allclose(
        [
            breakdown["share_unsold"],
            breakdown["share_sold_at_reserve"],
            breakdown["share_unaffected"],
        ],
        [1 / 3, 1 / 3, 1 / 3],
    )
    np.testing.assert_allclose(breakdown["change_from_sold_at_reserve"], 0.2 / 3)
    np.testing.assert_allclose(breakdown["change_from_unsold"], -0.2 / 3)


def test_reserve_breakdown_adds_up_to_total_change() -> None:
    """The two contributions sum to the change in mean revenue from the reserve."""
    values = np.random.default_rng(1).uniform(size=(5_000, 4))
    breakdown = second_price_reserve_breakdown(values, 0.5)
    total_change = (
        second_price_revenue_with_reserve(values, 0.5).mean()
        - second_price_revenue(values).mean()
    )
    np.testing.assert_allclose(
        breakdown["change_from_unsold"] + breakdown["change_from_sold_at_reserve"],
        total_change,
    )


def test_paired_difference_by_reserve_hand_worked_example() -> None:
    """Row-by-row differences [1, 3] and [0, 0]: means 2 and 0, SEs 1 and 0."""
    first = np.array([[2.0, 4.0], [1.0, 1.0]])
    second = np.array([[1.0, 1.0], [1.0, 1.0]])
    mean, se = paired_difference_by_reserve(first, second)
    np.testing.assert_allclose(mean, [2.0, 0.0])
    np.testing.assert_allclose(se, [1.0, 0.0])

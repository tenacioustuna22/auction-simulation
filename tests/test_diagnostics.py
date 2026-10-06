"""Tests for diagnostics."""

import numpy as np

from auction_sim.diagnostics import z_score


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

"""Tests for value distributions."""

import numpy as np

from auction_sim.values import uniform_values


def test_uniform_values_shape() -> None:
    """One row per auction, one column per bidder."""
    values = uniform_values(np.random.default_rng(0), 1_000, 5)
    assert values.shape == (1_000, 5)


def test_uniform_values_range() -> None:
    """Every value falls in [0, 1)."""
    values = uniform_values(np.random.default_rng(0), 1_000, 5)
    assert values.min() >= 0.0
    assert values.max() < 1.0


def test_uniform_values_reproducible() -> None:
    """The same seed gives identical values."""
    first = uniform_values(np.random.default_rng(42), 100, 3)
    second = uniform_values(np.random.default_rng(42), 100, 3)
    np.testing.assert_array_equal(first, second)

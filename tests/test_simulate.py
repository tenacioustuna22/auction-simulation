"""Tests for the simulation runners."""

import numpy as np

from auction_sim.formats import (
    first_price_revenue,
    second_price_revenue,
    second_price_revenue_with_reserve,
)
from auction_sim.simulate import (
    reserve_sweep,
    run_auctions,
    simulate_across_n,
    simulate_paired,
)
from auction_sim.strategies import first_price_equilibrium_bid, truthful_bid_with_reserve
from auction_sim.values import uniform_values


def test_run_auctions_applies_strategy_then_format() -> None:
    """run_auctions matches calling the strategy and format by hand."""
    values = np.array([[0.8, 0.4], [0.6, 1.0]])
    expected = first_price_revenue(first_price_equilibrium_bid(values))
    result = run_auctions(values, first_price_equilibrium_bid, first_price_revenue)
    np.testing.assert_array_equal(result, expected)


def test_simulate_paired_uses_same_values_for_both_formats() -> None:
    """Both formats are computed from one shared set of value draws."""
    result = simulate_paired(np.random.default_rng(3), 500, 4)
    values = uniform_values(np.random.default_rng(3), 500, 4)
    np.testing.assert_allclose(result["first_price"], 0.75 * values.max(axis=1))
    np.testing.assert_array_equal(
        result["second_price"], np.sort(values, axis=1)[:, -2]
    )


def test_simulate_paired_reproducible() -> None:
    """The same seed gives identical revenues for both formats."""
    first = simulate_paired(np.random.default_rng(1), 200, 3)
    second = simulate_paired(np.random.default_rng(1), 200, 3)
    for auction_type in ("first_price", "second_price"):
        np.testing.assert_array_equal(first[auction_type], second[auction_type])


def test_simulate_paired_uses_value_dist() -> None:
    """A swapped-in value distribution is the one actually used."""

    def all_values_half(
        rng: np.random.Generator, n_auctions: int, n_bidders: int
    ) -> np.ndarray:
        return np.full((n_auctions, n_bidders), 0.5)

    result = simulate_paired(
        np.random.default_rng(0), 10, 2, value_dist=all_values_half
    )
    np.testing.assert_array_equal(result["second_price"], np.full(10, 0.5))


def test_simulate_across_n_keys_and_shapes() -> None:
    """One entry per bidder count, each holding one revenue per auction."""
    results = simulate_across_n(np.random.default_rng(0), (2, 5, 10), 300)
    assert list(results) == [2, 5, 10]
    for n_bidders in results:
        assert results[n_bidders]["first_price"].shape == (300,)
        assert results[n_bidders]["second_price"].shape == (300,)


def test_simulate_across_n_continues_the_generator() -> None:
    """Later bidder counts get fresh draws instead of restarting from the seed."""
    results = simulate_across_n(np.random.default_rng(0), (2, 5), 300)
    restarted = simulate_paired(np.random.default_rng(0), 300, 5)
    assert not np.array_equal(
        results[5]["second_price"], restarted["second_price"]
    )


def test_reserve_sweep_rows_match_each_reserve() -> None:
    """Row i is the revenue under reserves[i]; a zero reserve matches no reserve."""
    values = uniform_values(np.random.default_rng(4), 400, 3)
    reserves = [0.0, 0.3, 0.6]
    revenue = reserve_sweep(
        values, reserves, truthful_bid_with_reserve, second_price_revenue_with_reserve
    )
    assert revenue.shape == (3, 400)
    np.testing.assert_array_equal(revenue[0], second_price_revenue(values))
    for row, reserve in enumerate(reserves):
        np.testing.assert_array_equal(
            revenue[row], second_price_revenue_with_reserve(values, reserve)
        )

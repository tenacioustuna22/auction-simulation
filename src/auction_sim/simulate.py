"""Running simulated auctions.

Ties together the three swappable pieces: a value distribution
(``values.py``), a bidding strategy (``strategies.py``), and an auction
format (``formats.py``).
"""

from collections.abc import Callable, Sequence

import numpy as np

from auction_sim.formats import first_price_revenue, second_price_revenue
from auction_sim.strategies import first_price_equilibrium_bid, truthful_bid
from auction_sim.values import uniform_values


def run_auctions(
    values: np.ndarray,
    strategy: Callable[[np.ndarray], np.ndarray],
    auction_format: Callable[[np.ndarray], np.ndarray],
) -> np.ndarray:
    """Run one auction format on a set of values, given how bidders bid.

    Args:
        values: Array of shape (n_auctions, n_bidders) of private values.
        strategy: Bidding strategy that turns values into bids, such as
            ``first_price_equilibrium_bid``.
        auction_format: Auction format that turns bids into revenue, such as
            ``first_price_revenue``.

    Returns:
        Array of shape (n_auctions,) of revenue, one entry per auction.
    """
    bids = strategy(values)
    return auction_format(bids)


def simulate_paired(
    rng: np.random.Generator,
    n_auctions: int,
    n_bidders: int,
    value_dist: Callable[[np.random.Generator, int, int], np.ndarray] = uniform_values,
) -> dict[str, np.ndarray]:
    """Run first-price and second-price auctions on the same value draws.

    Values are drawn once, then each format is run on those identical values
    with its own equilibrium strategy, so the two formats can be compared
    auction by auction.

    Args:
        rng: Random number generator, created once per run with
            ``np.random.default_rng(seed)``.
        n_auctions: Number of auctions to simulate.
        n_bidders: Number of bidders in each auction.
        value_dist: Value distribution with signature
            ``(rng, n_auctions, n_bidders) -> values``.

    Returns:
        Dictionary with keys ``"first_price"`` and ``"second_price"``, each an
        array of shape (n_auctions,) of revenue. Entry i of both arrays comes
        from the same auction.
    """
    values = value_dist(rng, n_auctions, n_bidders)
    return {
        "first_price": run_auctions(values, first_price_equilibrium_bid, first_price_revenue),
        "second_price": run_auctions(values, truthful_bid, second_price_revenue),
    }


def simulate_across_n(
    rng: np.random.Generator,
    bidder_counts: Sequence[int],
    n_auctions: int,
    value_dist: Callable[[np.random.Generator, int, int], np.ndarray] = uniform_values,
) -> dict[int, dict[str, np.ndarray]]:
    """Run the paired first-price vs. second-price simulation for several n.

    The same generator is used for every n, so each n gets fresh value draws
    and the whole run is reproducible from one seed.

    Args:
        rng: Random number generator, created once per run with
            ``np.random.default_rng(seed)``.
        bidder_counts: Numbers of bidders to simulate, such as ``(2, 5, 10)``.
        n_auctions: Number of auctions to simulate for each number of bidders.
        value_dist: Value distribution with signature
            ``(rng, n_auctions, n_bidders) -> values``.

    Returns:
        Dictionary keyed by number of bidders. Each entry is the dictionary
        returned by ``simulate_paired`` for that n.
    """
    results = {}
    for n_bidders in bidder_counts:
        results[n_bidders] = simulate_paired(rng, n_auctions, n_bidders, value_dist)
    return results


def reserve_sweep(
    values: np.ndarray,
    reserves: Sequence[float],
    strategy: Callable[[np.ndarray, float], np.ndarray],
    auction_format: Callable[[np.ndarray, float], np.ndarray],
) -> np.ndarray:
    """Revenue in every auction at every reserve level, on one set of values.

    The same value draws are used at every reserve, so any two reserves can be
    compared auction by auction.

    Args:
        values: Array of shape (n_auctions, n_bidders) of private values.
        reserves: Reserve prices to try, such as ``np.linspace(0, 1, 101)``.
        strategy: Bidding strategy with signature ``(values, reserve) -> bids``.
        auction_format: Auction format with signature
            ``(bids, reserve) -> revenue``.

    Returns:
        Array of shape (len(reserves), n_auctions). Row i holds the revenue of
        every auction under ``reserves[i]``.
    """
    return np.stack(
        [auction_format(strategy(values, reserve), reserve) for reserve in reserves]
    )

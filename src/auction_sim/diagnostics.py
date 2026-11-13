"""Diagnostics for comparing simulated results with theory."""

from collections.abc import Sequence

import numpy as np


def standard_error(x: np.ndarray) -> float:
    """Standard error of the mean of a 1-D array.

    Sample standard deviation (dividing by count minus 1) over the square root
    of the count.

    Args:
        x: 1-D array, such as revenue per auction or a per-auction difference.

    Returns:
        The standard error of ``x.mean()``.
    """
    return x.std(ddof=1) / np.sqrt(x.size)


def z_score(revenue: np.ndarray, expected: float) -> float:
    """How many standard errors the simulated mean is from an expected value.

    The standard error is the sample standard deviation divided by the square
    root of the number of auctions.

    Args:
        revenue: Array of shape (n_auctions,) of revenue, one entry per auction.
        expected: Value the mean is compared with, such as the theoretical
            expected revenue.

    Returns:
        (mean - expected) / standard error. Negative means the simulated mean
        is below ``expected``.
    """
    return (revenue.mean() - expected) / standard_error(revenue)


def best_reserve_band(
    revenue: np.ndarray,
    reserves: Sequence[float],
    n_standard_errors: float = 2.0,
) -> tuple[float, float, float]:
    """The revenue-maximizing reserve and the reserves statistically tied with it.

    Each reserve is compared with the best one auction by auction (a paired
    difference, since all reserves use the same value draws). A reserve counts
    as tied with the best if its average shortfall is within
    ``n_standard_errors`` standard errors of that paired difference.

    Args:
        revenue: Array of shape (len(reserves), n_auctions), as returned by
            ``reserve_sweep``.
        reserves: The reserve prices, in the same order as the rows.
        n_standard_errors: How many standard errors count as "tied".

    Returns:
        (best reserve, lowest tied reserve, highest tied reserve).
    """
    reserves = np.asarray(reserves)
    best = int(np.argmax(revenue.mean(axis=1)))
    shortfall = revenue[best] - revenue
    shortfall_se = shortfall.std(axis=1, ddof=1) / np.sqrt(revenue.shape[1])
    tied = shortfall.mean(axis=1) <= n_standard_errors * shortfall_se
    return float(reserves[best]), float(reserves[tied].min()), float(reserves[tied].max())


def second_price_reserve_breakdown(values: np.ndarray, reserve: float) -> dict[str, float]:
    """Where a second-price reserve's change in revenue comes from.

    Compared with no reserve, and with truthful bidding, every auction falls
    into one of three groups:

    - unsold: the highest value is below the reserve, so revenue falls from
      the second-highest value to 0;
    - sold at the reserve: the reserve lies between the second-highest and
      highest values, so revenue rises from the second-highest value to the
      reserve;
    - unaffected: the second-highest value is at or above the reserve.

    Args:
        values: Array of shape (n_auctions, n_bidders) of private values.
        reserve: Reserve price.

    Returns:
        The share of auctions in each group, and the average change in
        revenue contributed by the unsold and sold-at-reserve groups (averaged
        over all auctions, so the two contributions add up to the total change).
    """
    ordered = np.sort(values, axis=1)
    highest, second_highest = ordered[:, -1], ordered[:, -2]
    unsold = highest < reserve
    sold_at_reserve = (second_highest < reserve) & ~unsold
    n_auctions = values.shape[0]
    return {
        "share_unsold": float(unsold.mean()),
        "share_sold_at_reserve": float(sold_at_reserve.mean()),
        "share_unaffected": float(1 - unsold.mean() - sold_at_reserve.mean()),
        "change_from_unsold": float(-second_highest[unsold].sum() / n_auctions),
        "change_from_sold_at_reserve": float(
            (reserve - second_highest[sold_at_reserve]).sum() / n_auctions
        ),
    }


def paired_difference_by_reserve(
    first: np.ndarray, second: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    """Mean and standard error of a paired revenue difference at each reserve.

    Both inputs come from ``reserve_sweep`` on the same value draws, so row i
    of each is the same auctions under reserve i and the difference can be
    taken auction by auction.

    Args:
        first: Revenue array of shape (n_reserves, n_auctions).
        second: Revenue array of the same shape, on the same draws.

    Returns:
        Two arrays of length n_reserves: the mean of ``first - second`` at
        each reserve, and its standard error.
    """
    difference = first - second
    mean = difference.mean(axis=1)
    se = difference.std(axis=1, ddof=1) / np.sqrt(difference.shape[1])
    return mean, se

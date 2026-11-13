"""Bidding strategies.

Strategies without a reserve have the signature ``(values) -> bids``;
strategies for auctions with a reserve have ``(values, reserve) -> bids``.
Either way they take the (n_auctions, n_bidders) array of private values and
return an array of bids with the same shape. The simulation code takes a
strategy as an argument, so later experiments can swap in new ones.
"""

import numpy as np


def first_price_equilibrium_bid(values: np.ndarray) -> np.ndarray:
    """Symmetric equilibrium bid in a first-price auction with Uniform(0, 1) values.

    Each bidder bids ((n - 1) / n) * v, where n is the number of bidders.
    This is the equilibrium only when values are independent Uniform(0, 1).

    Args:
        values: Array of shape (n_auctions, n_bidders) of private values.

    Returns:
        Array of bids with the same shape as ``values``.
    """
    n_bidders = values.shape[1]
    return (n_bidders - 1) / n_bidders * values


def truthful_bid(values: np.ndarray) -> np.ndarray:
    """Bid one's true value, the dominant strategy in a second-price auction.

    Args:
        values: Array of shape (n_auctions, n_bidders) of private values.

    Returns:
        A copy of ``values``. It is a separate array, so code that later
        changes the bids can never change the values.
    """
    return values.copy()


def truthful_bid_with_reserve(values: np.ndarray, reserve: float) -> np.ndarray:
    """Truthful bidding in a second-price auction with a reserve.

    Bidding one's value stays a dominant strategy when there is a reserve, so
    the reserve does not change the bids. It is accepted only so that every
    reserve strategy shares the signature ``(values, reserve) -> bids``.

    Args:
        values: Array of shape (n_auctions, n_bidders) of private values.
        reserve: Reserve price announced before bidding (unused).

    Returns:
        A copy of ``values``.
    """
    return truthful_bid(values)


def first_price_equilibrium_bid_with_reserve(
    values: np.ndarray, reserve: float
) -> np.ndarray:
    """Symmetric equilibrium bid in a first-price auction with an announced reserve.

    Values are independent Uniform(0, 1). A bidder whose value is below the
    reserve cannot profitably win, so they stay out (recorded as a bid of 0).
    A bidder with value v >= r bids

        b(v) = ((n - 1) / n) * v + r**n / (n * v**(n - 1)),

    the expected value of the larger of r and the highest rival value, given
    that this bidder has the highest value. With r = 0 it reduces to
    ``first_price_equilibrium_bid``.

    Args:
        values: Array of shape (n_auctions, n_bidders) of private values.
        reserve: Reserve price announced before bidding, between 0 and 1.

    Returns:
        Array of bids with the same shape as ``values``; 0 for bidders with a
        value below the reserve.
    """
    n_bidders = values.shape[1]
    participates = values >= reserve
    # Only bidders with a positive value can have reserve**n / ... computed;
    # when the reserve is 0 that term is 0 anyway.
    reserve_term = np.divide(
        reserve**n_bidders,
        n_bidders * values ** (n_bidders - 1),
        out=np.zeros_like(values),
        where=values > 0,
    )
    bids = (n_bidders - 1) / n_bidders * values + reserve_term
    return np.where(participates, bids, 0.0)

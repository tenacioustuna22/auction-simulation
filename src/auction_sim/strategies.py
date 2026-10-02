"""Bidding strategies.

Every function here has the same signature, ``(values) -> bids``: it takes the
(n_auctions, n_bidders) array of private values and returns an array of bids
with the same shape. The simulation code takes a strategy as an argument, so
later experiments can swap in new ones.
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

"""Auction formats.

Every function here has the same signature, ``(bids) -> revenue``: it takes
the (n_auctions, n_bidders) array of bids and returns a 1-D array of length
n_auctions holding the seller's revenue in each auction.
"""

import numpy as np


def first_price_revenue(bids: np.ndarray) -> np.ndarray:
    """Revenue from a first-price sealed-bid auction.

    The highest bidder wins and pays their own bid, so revenue in each
    auction is the highest bid.

    Args:
        bids: Array of shape (n_auctions, n_bidders) of bids.

    Returns:
        Array of shape (n_auctions,) of revenue, one entry per auction.
    """
    return bids.max(axis=1)


def second_price_revenue(bids: np.ndarray) -> np.ndarray:
    """Revenue from a second-price sealed-bid auction.

    The highest bidder wins and pays the second-highest bid, so revenue in
    each auction is the second-highest bid.

    Args:
        bids: Array of shape (n_auctions, n_bidders) of bids, with at least
            two bidders.

    Returns:
        Array of shape (n_auctions,) of revenue, one entry per auction.
    """
    return np.partition(bids, -2, axis=1)[:, -2]

"""Auction formats.

Formats without a reserve have the signature ``(bids) -> revenue``; formats
with a reserve have ``(bids, reserve) -> revenue``. Either way they take the
(n_auctions, n_bidders) array of bids and return a 1-D array of length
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


def second_price_revenue_with_reserve(bids: np.ndarray, reserve: float) -> np.ndarray:
    """Revenue from a second-price sealed-bid auction with a reserve price.

    A bid below the reserve cannot win. If the highest bid is at least the
    reserve, the highest bidder wins and pays the larger of the reserve and
    the second-highest bid. Otherwise the item goes unsold and revenue is 0.

    Args:
        bids: Array of shape (n_auctions, n_bidders) of bids, with at least
            two bidders.
        reserve: Reserve price announced before bidding.

    Returns:
        Array of shape (n_auctions,) of revenue, one entry per auction.
    """
    highest = bids.max(axis=1)
    second_highest = np.partition(bids, -2, axis=1)[:, -2]
    return np.where(highest >= reserve, np.maximum(second_highest, reserve), 0.0)


def first_price_revenue_with_reserve(bids: np.ndarray, reserve: float) -> np.ndarray:
    """Revenue from a first-price sealed-bid auction with a reserve price.

    A bid below the reserve cannot win. If the highest bid is at least the
    reserve, the highest bidder wins and pays their own bid. Otherwise the
    item goes unsold and revenue is 0.

    Args:
        bids: Array of shape (n_auctions, n_bidders) of bids.
        reserve: Reserve price announced before bidding.

    Returns:
        Array of shape (n_auctions,) of revenue, one entry per auction.
    """
    highest = bids.max(axis=1)
    return np.where(highest >= reserve, highest, 0.0)

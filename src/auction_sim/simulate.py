"""Running simulated auctions.

Ties together the three swappable pieces: a value distribution
(``values.py``), a bidding strategy (``strategies.py``), and an auction
format (``formats.py``).
"""

from collections.abc import Callable

import numpy as np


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

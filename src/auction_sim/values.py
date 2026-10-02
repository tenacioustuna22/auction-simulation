"""Private-value distributions.

Every function here has the same signature,
``(rng, n_auctions, n_bidders) -> ndarray``, so the simulation code can take
any of them as an argument and later experiments can swap in new ones.
"""

import numpy as np


def uniform_values(
    rng: np.random.Generator, n_auctions: int, n_bidders: int
) -> np.ndarray:
    """Draw independent Uniform(0, 1) private values.

    Args:
        rng: Random number generator, created with ``np.random.default_rng(seed)``.
        n_auctions: Number of auctions to simulate (rows).
        n_bidders: Number of bidders in each auction (columns).

    Returns:
        Array of shape (n_auctions, n_bidders). Entry ``[i, j]`` is bidder
        j's value in auction i.
    """
    return rng.uniform(low=0.0, high=1.0, size=(n_auctions, n_bidders))

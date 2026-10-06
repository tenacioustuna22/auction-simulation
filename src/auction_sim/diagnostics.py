"""Diagnostics for comparing simulated results with theory."""

import numpy as np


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
    standard_error = revenue.std(ddof=1) / np.sqrt(len(revenue))
    return (revenue.mean() - expected) / standard_error

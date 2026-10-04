"""Theoretical benchmarks to compare simulated results against."""

import numpy as np


def theoretical_expected_revenue(
    n_bidders: int | np.ndarray,
) -> float | np.ndarray:
    """Expected revenue formula from the Experiment 1 Predictions, (n - 1) / (n + 1).

    Args:
        n_bidders: Number of bidders, either a single number or an array of
            them (for drawing a curve).

    Returns:
        Expected revenue for each number of bidders, in the same form as the
        input.
    """
    return (n_bidders - 1) / (n_bidders + 1)

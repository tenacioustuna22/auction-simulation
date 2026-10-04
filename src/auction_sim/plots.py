"""Figures for the simulation write-ups.

Each function takes simulation results and returns a matplotlib Figure. The
analysis document decides whether to show it, save it, or both.
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.figure import Figure

from auction_sim.theory import theoretical_expected_revenue

# Colors used in every figure, so each format keeps one color throughout.
FIRST_PRICE_COLOR = "#2a78d6"
SECOND_PRICE_COLOR = "#eb6834"
THEORY_COLOR = "#52514e"
GRID_COLOR = "#e1e0d9"


def plot_mean_revenue(results: dict[int, dict[str, np.ndarray]]) -> Figure:
    """Mean revenue against number of bidders, with the theoretical curve.

    First-price means are filled dots; second-price means are larger hollow
    rings, so both stay visible if they land on the same spot.

    Args:
        results: Output of ``simulate_across_n``.

    Returns:
        The figure.
    """
    bidder_counts = np.array(list(results))
    first_price_means = [results[n]["first_price"].mean() for n in bidder_counts]
    second_price_means = [results[n]["second_price"].mean() for n in bidder_counts]
    n_grid = np.arange(bidder_counts.min(), bidder_counts.max() + 1)

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(
        n_grid,
        theoretical_expected_revenue(n_grid),
        color=THEORY_COLOR,
        linestyle="--",
        linewidth=1.5,
        label="Theory: (n − 1) / (n + 1)",
    )
    ax.plot(
        bidder_counts,
        first_price_means,
        linestyle="none",
        marker="o",
        markersize=8,
        color=FIRST_PRICE_COLOR,
        label="First-price (simulated)",
    )
    ax.plot(
        bidder_counts,
        second_price_means,
        linestyle="none",
        marker="o",
        markersize=14,
        markerfacecolor="none",
        markeredgewidth=2,
        color=SECOND_PRICE_COLOR,
        label="Second-price (simulated)",
    )

    ax.set_xticks(bidder_counts)
    ax.set_ylim(0, 1)
    ax.set_xlabel("Number of bidders (n)")
    ax.set_ylabel("Mean revenue")
    ax.set_title("Mean revenue by number of bidders")
    ax.grid(color=GRID_COLOR, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False)
    return fig

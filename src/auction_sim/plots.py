"""Figures for the simulation write-ups.

Each function takes simulation results and returns a matplotlib Figure. The
analysis document decides whether to show it, save it, or both.
"""

from collections.abc import Callable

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


def plot_revenue_histograms(
    results: dict[int, dict[str, np.ndarray]], n_bidders: int = 2
) -> Figure:
    """Overlaid histograms of first-price and second-price revenue for one n.

    Both histograms use the same 50 bins across [0, 1], so their shapes can be
    compared directly. They are drawn as outlines so neither hides the other.

    Args:
        results: Output of ``simulate_across_n``.
        n_bidders: Which number of bidders to plot. Must be a key in ``results``.

    Returns:
        The figure.
    """
    bins = np.linspace(0, 1, 51)

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.hist(
        results[n_bidders]["first_price"],
        bins=bins,
        histtype="step",
        linewidth=2,
        color=FIRST_PRICE_COLOR,
        label="First-price",
    )
    ax.hist(
        results[n_bidders]["second_price"],
        bins=bins,
        histtype="step",
        linewidth=2,
        color=SECOND_PRICE_COLOR,
        label="Second-price",
    )

    ax.set_xlim(0, 1)
    ax.set_xlabel("Revenue")
    ax.set_ylabel("Number of auctions")
    ax.set_title(f"Revenue distribution, n = {n_bidders}")
    ax.grid(axis="y", color=GRID_COLOR, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False)
    return fig


def plot_revenue_variance(results: dict[int, dict[str, np.ndarray]]) -> Figure:
    """Revenue variance against number of bidders for both formats.

    Uses the sample variance (dividing by number of auctions minus 1), the
    same definition as R's ``var()``.

    Args:
        results: Output of ``simulate_across_n``.

    Returns:
        The figure.
    """
    bidder_counts = np.array(list(results))
    first_price_vars = [results[n]["first_price"].var(ddof=1) for n in bidder_counts]
    second_price_vars = [results[n]["second_price"].var(ddof=1) for n in bidder_counts]

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(
        bidder_counts,
        first_price_vars,
        marker="o",
        markersize=8,
        linewidth=2,
        color=FIRST_PRICE_COLOR,
        label="First-price",
    )
    ax.plot(
        bidder_counts,
        second_price_vars,
        marker="o",
        markersize=14,
        markerfacecolor="none",
        markeredgewidth=2,
        linewidth=2,
        color=SECOND_PRICE_COLOR,
        label="Second-price",
    )

    ax.set_xticks(bidder_counts)
    ax.set_ylim(bottom=0)
    ax.set_xlabel("Number of bidders (n)")
    ax.set_ylabel("Revenue variance")
    ax.set_title("Revenue variance by number of bidders")
    ax.grid(color=GRID_COLOR, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False)
    return fig


def plot_revenue_vs_reserve(
    reserves: np.ndarray,
    mean_revenue: dict[int, np.ndarray],
    bands: dict[int, tuple[float, float, float]],
    predicted_reserve: float | None = None,
    color: str = SECOND_PRICE_COLOR,
) -> Figure:
    """Mean revenue against the reserve price, one panel per number of bidders.

    Each panel has its own vertical scale, since revenue levels differ a lot
    across n. The shaded band marks the reserves statistically tied with the
    best one, and the dotted line marks revenue with no reserve.

    Args:
        reserves: The reserve prices tried.
        mean_revenue: Mean revenue at each reserve, keyed by number of bidders.
        bands: Output of ``best_reserve_band`` for each number of bidders.
        predicted_reserve: If given, drawn as a dashed vertical line.
        color: Line color for the revenue curve.

    Returns:
        The figure.
    """
    bidder_counts = list(mean_revenue)
    fig, axes = plt.subplots(
        1, len(bidder_counts), figsize=(4 * len(bidder_counts), 3.6), sharex=True
    )
    for ax, n_bidders in zip(np.atleast_1d(axes), bidder_counts):
        revenue = mean_revenue[n_bidders]
        best, low, high = bands[n_bidders]
        ax.axvspan(low, high, color=color, alpha=0.15, linewidth=0, label="Tied with best")
        ax.axhline(
            revenue[0], color=THEORY_COLOR, linestyle=":", linewidth=1.2, label="No reserve"
        )
        if predicted_reserve is not None:
            ax.axvline(
                predicted_reserve,
                color=THEORY_COLOR,
                linestyle="--",
                linewidth=1.2,
                label="Predicted optimum",
            )
        ax.plot(reserves, revenue, color=color, linewidth=2, label="Mean revenue")
        ax.plot(
            best,
            revenue[int(np.argmax(revenue))],
            marker="o",
            markersize=8,
            color=color,
            linestyle="none",
            label="Best reserve",
        )
        ax.set_xlim(0, 1)
        ax.set_ylim(bottom=0)
        ax.set_title(f"n = {n_bidders}")
        ax.set_xlabel("Reserve price")
        ax.grid(color=GRID_COLOR, linewidth=0.8)
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
    np.atleast_1d(axes)[0].set_ylabel("Mean revenue")
    np.atleast_1d(axes)[0].legend(frameon=False, fontsize=8, loc="lower left")
    fig.tight_layout()
    return fig


def plot_bids_with_reserve(
    reserve: float,
    bidder_counts: tuple[int, ...],
    strategy_with_reserve: Callable[[np.ndarray, float], np.ndarray],
    strategy_without_reserve: Callable[[np.ndarray], np.ndarray],
    color: str = FIRST_PRICE_COLOR,
) -> Figure:
    """Bid against value with and without a reserve, one panel per number of bidders.

    Bids are computed on a fine grid of values from 0 to 1. A faint diagonal
    marks bidding one's full value, and a dashed vertical line marks the reserve.

    Args:
        reserve: The reserve price.
        bidder_counts: Numbers of bidders, one panel each.
        strategy_with_reserve: Strategy with signature ``(values, reserve) -> bids``.
        strategy_without_reserve: Strategy with signature ``(values) -> bids``.
        color: Line color for bids with the reserve.

    Returns:
        The figure.
    """
    value_grid = np.linspace(0, 1, 1001)
    fig, axes = plt.subplots(
        1, len(bidder_counts), figsize=(4 * len(bidder_counts), 3.6), sharey=True
    )
    for ax, n_bidders in zip(np.atleast_1d(axes), bidder_counts):
        # Each grid value is one bidder; the other columns are copies so the
        # strategy sees the right number of bidders.
        values = np.repeat(value_grid[:, None], n_bidders, axis=1)
        with_reserve = strategy_with_reserve(values, reserve)[:, 0]
        without_reserve = strategy_without_reserve(values)[:, 0]
        participates = value_grid >= reserve
        ax.plot(value_grid, value_grid, color=GRID_COLOR, linewidth=1.5, label="Bid = value")
        ax.axvline(
            reserve, color=THEORY_COLOR, linestyle="--", linewidth=1.2, label="Reserve"
        )
        ax.plot(
            value_grid,
            without_reserve,
            color=THEORY_COLOR,
            linestyle=":",
            linewidth=1.5,
            label="No reserve",
        )
        ax.plot(
            value_grid[participates],
            with_reserve[participates],
            color=color,
            linewidth=2,
            label=f"With reserve {reserve:g}",
        )
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.set_title(f"n = {n_bidders}")
        ax.set_xlabel("Value")
        ax.grid(color=GRID_COLOR, linewidth=0.8)
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
    np.atleast_1d(axes)[0].set_ylabel("Bid")
    np.atleast_1d(axes)[0].legend(frameon=False, fontsize=8, loc="upper left")
    fig.tight_layout()
    return fig


def plot_format_difference_vs_reserve(
    reserves: np.ndarray,
    mean_difference: dict[int, np.ndarray],
    difference_se: dict[int, np.ndarray],
) -> Figure:
    """First-price minus second-price mean revenue against the reserve.

    One panel per number of bidders, each with its own vertical scale. The
    shaded band is plus or minus 2 standard errors of the paired difference.

    Args:
        reserves: The reserve prices tried.
        mean_difference: Mean paired difference at each reserve, keyed by n.
        difference_se: Standard error of that difference at each reserve.

    Returns:
        The figure.
    """
    bidder_counts = list(mean_difference)
    fig, axes = plt.subplots(
        1, len(bidder_counts), figsize=(4 * len(bidder_counts), 3.6), sharex=True
    )
    for ax, n_bidders in zip(np.atleast_1d(axes), bidder_counts):
        mean = mean_difference[n_bidders]
        se = difference_se[n_bidders]
        ax.axhline(0, color=THEORY_COLOR, linewidth=1)
        ax.fill_between(
            reserves,
            mean - 2 * se,
            mean + 2 * se,
            color=FIRST_PRICE_COLOR,
            alpha=0.2,
            linewidth=0,
            label="± 2 standard errors",
        )
        ax.plot(reserves, mean, color=FIRST_PRICE_COLOR, linewidth=2, label="Mean difference")
        ax.set_xlim(0, 1)
        ax.set_title(f"n = {n_bidders}")
        ax.set_xlabel("Reserve price")
        ax.grid(color=GRID_COLOR, linewidth=0.8)
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
    np.atleast_1d(axes)[0].set_ylabel("First-price minus second-price revenue")
    np.atleast_1d(axes)[0].legend(frameon=False, fontsize=8, loc="lower left")
    fig.tight_layout()
    return fig

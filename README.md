# Auction Simulation Lab

Monte Carlo simulations of auction formats, built to test auction-theory predictions against simulated data. Each experiment starts with written predictions, then compares them with simulation results. The rendered reports are at [tenacioustuna22.github.io/auction-simulation](https://tenacioustuna22.github.io/auction-simulation/).

The simulations now build toward an empirical question: **when eBay Australia moved every auction from a fixed end time to extended bidding on August 17, 2026, did auction prices change?** The simulations supply the theoretical prediction, and eBay sales data for trading cards will test it.

## Experiments

| # | Topic | Status |
|---|-------|--------|
| 1 | Revenue equivalence: first-price vs. second-price, independent Uniform(0,1) private values | Complete |
| 2 | Reserve prices: optimal reserve vs. no reserve, second-price and first-price | Complete |
| 3 | Common values and the winner's curse | Planned |
| 4 | Ending rules: hard close vs. soft close (sniping) | Planned |
| — | Empirical study: eBay Australia's switch to extended bidding | Data collection |

## Experiment 1: Revenue equivalence

**Setup.** n bidders (2, 5, 10) with independent Uniform(0,1) private values. First-price bidders use the equilibrium bid ((n − 1)/n)·v; second-price bidders bid their value. 100,000 auctions per n, with both formats run on the **same** value draws so they can be compared auction by auction. Predictions were written and committed before any simulation code existed. Read the [full report](https://tenacioustuna22.github.io/auction-simulation/analysis/01-revenue-equivalence.html), including predictions vs. results ([Quarto source](analysis/01-revenue-equivalence.qmd)).

**Findings.**

- **Mean revenue matches (n − 1)/(n + 1) for both formats** at every n, within a few standard errors (largest gap 0.0012).
- **Second-price revenue is far more variable.** At n = 2, its variance is 4× the first-price variance in theory (3.99× simulated: 0.0556 vs. 0.0139), because first-price revenue is half the higher value and Var(cX) = c²·Var(X). As n grows, second-price variance falls steeply while first-price barely moves from n = 2 to n = 5: the larger bid multiplier offsets the highest value concentrating near 1.
- **Equal on average, not auction by auction.** No auction produced identical revenue under both formats. First-price yields more exactly when the gap between the top two values exceeds the winner's shading, v₁ − v₂ > v₁/n. At n = 5 and 10, second-price wins about 60% of auctions, by small margins, while first-price wins the rest by larger ones, keeping the averages equal.
- **Robustness check.** One mean landed 2.9 standard errors from theory. Rerunning under 10 pre-chosen seeds put all 60 z-scores within ±2, centered on 0, consistent with chance.

| Mean revenue | Revenue distribution, n = 2 | Revenue variance |
|---|---|---|
| ![Mean revenue by number of bidders](output/mean-revenue.png) | ![Revenue histograms at n = 2](output/revenue-histograms-n2.png) | ![Revenue variance by number of bidders](output/revenue-variance.png) |

## Experiment 2: Reserve prices

**Setup.** Same bidders as Experiment 1: n = 2, 5, 10 with independent Uniform(0,1) private values. The seller announces a reserve price r before bidding. A bid below r cannot win, and if no bid reaches r the item goes unsold and the seller gets 0. The reserve is swept from 0 to 1 in steps of 0.01, with 100,000 auctions per n. The same value draws are used at every reserve and in both formats, so every comparison is auction by auction. Part A uses second-price auctions: bidders bid their value, and the winner pays the larger of r and the second-highest bid. Part B uses first-price auctions, with bidders following the equilibrium strategy for a known reserve. Predictions were written and committed before any simulation code existed. Read the [full report](https://tenacioustuna22.github.io/auction-simulation/analysis/02-reserve-prices.html) ([Quarto source](analysis/02-reserve-prices.qmd)).

**Findings.**

- **The revenue-maximizing reserve is 0.5 for every n, in both formats.** The best reserve on the grid was 0.50, 0.51 and 0.52 for n = 2, 5 and 10. In each case 0.5 lies inside the band of reserves whose revenue is within 2 standard errors of the best. The bands are identical for first-price and second-price.
- **The gain from a reserve shrinks quickly as n grows.** At r = 0.5, second-price revenue rose by 0.0843 ± 0.0007 at n = 2 (predicted 1/12 ≈ 0.0833) and by 0.0053 ± 0.0003 at n = 5. At n = 10 the gain, 0.00006 ± 0.00005, cannot be told apart from zero: every reserve from 0 to 0.56 is statistically tied with the best.
- **Where the gain comes from.** A reserve raises revenue only when it falls between the top two values, because the winner then pays r instead of the second-highest value. It loses the whole sale when every value is below r. At n = 2, sales at the reserve added 0.126 and unsold items (24.8% of auctions) cost 0.042. At n = 10, 98.9% of auctions were unaffected because the second-highest value was already above 0.5.
- **One prediction missed.** The n = 5 gain was predicted at about 1/99 ≈ 0.0101 but came in at 0.0053 ± 0.0003, about 19 standard errors away. Separately, the predicted probability of a sale at the reserve, r^(n−1), was wrong. The correct probability is n(1 − r)r^(n−1), which matches the simulation (5/32 ≈ 15.6% predicted, 15.66% simulated at n = 5). The two formulas agree at n = 2 only by coincidence.
- **First-price bidders bid more when there is a reserve, most of all just above it.** At n = 2, a bidder with value 0.5 bids 0.25 more than without a reserve (0.5 instead of 0.25), while a bidder with value 1 bids 0.125 more. The effect fades as n grows: at n = 10 it is +0.05 at v = 0.5 and +0.0001 at v = 1. Bidders with values below r stay out; that is built into the strategy, not something the simulation discovered.
- **Revenue equivalence holds with a reserve.** At r = 0 and r = 0.5, first-price and second-price mean revenue differ by at most 0.0002, with |z| < 1 for every n. Across the whole sweep from 0 to 1, zero stays inside the ±2 standard error band of the difference. This fits the Revenue Equivalence Theorem: both formats give the item to the same bidder (the highest value, if it reaches r), and a bidder whose value is exactly r expects zero surplus in either one.

| Second-price revenue vs. reserve | First-price revenue vs. reserve |
|---|---|
| ![Second-price revenue by reserve price](output/revenue-vs-reserve.png) | ![First-price revenue by reserve price](output/first-price-revenue-vs-reserve.png) |

| First-price bids with a reserve of 0.5 | First-price minus second-price revenue |
|---|---|
| ![First-price equilibrium bids with and without a reserve](output/bids-with-reserve.png) | ![Difference in revenue between formats by reserve price](output/format-difference-vs-reserve.png) |

## Project layout

```
src/auction_sim/   simulation functions (installed as a package)
src/ebay_study/    empirical study code
analysis/          Quarto write-ups, one per experiment
notes/             plain-English explanations of the code
output/            figures
tests/             pytest tests
```

## Setup

Requires Python 3.12 and [Quarto](https://quarto.org).

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest
quarto render
```

`quarto render` runs every analysis and writes the finished reports, as self-contained HTML files, to `docs/`, which GitHub Pages serves.

All simulations use a fixed seed through `numpy.random.default_rng`, so results are reproducible.

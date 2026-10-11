# Auction Simulation Lab

Monte Carlo simulations of auction formats, built to test auction-theory predictions against simulated data. Each experiment starts with written predictions, then compares them with simulation results.

## Experiments

| # | Topic | Status |
|---|-------|--------|
| 1 | Revenue equivalence: first-price vs. second-price, independent Uniform(0,1) private values | Complete |
| 2 | Reserve prices: optimal reserve vs. no reserve | Planned |
| 3 | Risk aversion: constant relative risk aversion (CRRA) bidders | Planned |
| 4 | Common values and the winner's curse | Planned |
| 5 | Position auctions for search ads (generalized second-price) | Planned |

## Experiment 1: Revenue equivalence

**Setup.** n bidders (2, 5, 10) with independent Uniform(0,1) private values. First-price bidders use the equilibrium bid ((n − 1)/n)·v; second-price bidders bid their value. 100,000 auctions per n, with both formats run on the **same** value draws so they can be compared auction by auction. Predictions were written and committed before any simulation code existed. The full write-up, including predictions vs. results, is in [analysis/01-revenue-equivalence.qmd](analysis/01-revenue-equivalence.qmd).

**Findings.**

- **Mean revenue matches (n − 1)/(n + 1) for both formats** at every n, within a few standard errors (largest gap 0.0012).
- **Second-price revenue is far more variable.** At n = 2, its variance is 4× the first-price variance in theory (3.99× simulated: 0.0556 vs. 0.0139), because first-price revenue is half the higher value and Var(cX) = c²·Var(X). As n grows, second-price variance falls steeply while first-price barely moves from n = 2 to n = 5: the larger bid multiplier offsets the highest value concentrating near 1.
- **Equal on average, not auction by auction.** No auction produced identical revenue under both formats. First-price yields more exactly when the gap between the top two values exceeds the winner's shading, v₁ − v₂ > v₁/n. At n = 5 and 10, second-price wins about 60% of auctions, by small margins, while first-price wins the rest by larger ones, keeping the averages equal.
- **Robustness check.** One mean landed 2.9 standard errors from theory. Rerunning under 10 pre-chosen seeds put all 60 z-scores within ±2, centered on 0, consistent with chance.

| Mean revenue | Revenue distribution, n = 2 | Revenue variance |
|---|---|---|
| ![Mean revenue by number of bidders](output/mean-revenue.png) | ![Revenue histograms at n = 2](output/revenue-histograms-n2.png) | ![Revenue variance by number of bidders](output/revenue-variance.png) |

## Project layout

```
src/auction_sim/   simulation functions (installed as a package)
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

`quarto render` runs every analysis and writes the finished reports, as self-contained HTML files, to `docs/`.

All simulations use a fixed seed through `numpy.random.default_rng`, so results are reproducible.

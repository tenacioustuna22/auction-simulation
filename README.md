# Auction Simulation Lab

Monte Carlo simulations of auction formats, built to test auction-theory predictions against simulated data. Each experiment starts with written predictions, then compares them with simulation results.

## Experiments

| # | Topic | Status |
|---|-------|--------|
| 1 | Revenue equivalence: first-price vs. second-price, independent Uniform(0,1) private values | In progress |
| 2 | Reserve prices: optimal reserve vs. no reserve | Planned |
| 3 | Risk aversion: constant relative risk aversion (CRRA) bidders | Planned |
| 4 | Common values and the winner's curse | Planned |
| 5 | Position auctions for search ads (generalized second-price) | Planned |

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
quarto render analysis/01-revenue-equivalence.qmd
```

All simulations use a fixed seed through `numpy.random.default_rng`, so results are reproducible.

# Auction Simulation Lab

When eBay Australia switched every auction from a fixed end time to extended bidding on August 17, 2026, did prices change? This project builds the theoretical prediction with Monte Carlo simulations of auction formats, then tests it against real eBay sales of trading cards. Each experiment begins with predictions I wrote before any code was run.

Code written with [Claude Code](https://claude.com/claude-code). The predictions and the interpretation of results are my own.

### [Read the reports →](https://tenacioustuna22.github.io/auction-simulation/)

| # | Experiment | Question | Status |
|---|------------|----------|--------|
| 1 | [Revenue equivalence](https://tenacioustuna22.github.io/auction-simulation/analysis/01-revenue-equivalence.html) | Do first-price and second-price auctions really earn the seller the same? | Complete |
| 2 | [Reserve prices](https://tenacioustuna22.github.io/auction-simulation/analysis/02-reserve-prices.html) | What reserve price should a seller set, and how much does it help? | Complete |
| 3 | Common values | How badly does the winner's curse hit naive bidders? | Planned |
| 4 | Ending rules | How do last-second bids play out under a hard close vs. a soft close? | Planned |
| — | eBay Australia study | Did extended bidding change auction prices? | Data collection |

## Reproducing

Requires Python 3.12 and [Quarto](https://quarto.org).

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest          # run the tests
quarto render   # rerun every analysis; reports are written to docs/
```

Every simulation uses a fixed seed, so results reproduce exactly. Code lives in `src/`, write-ups in `analysis/`, tests in `tests/`.

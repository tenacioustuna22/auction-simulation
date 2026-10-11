# Auction Simulation Lab

## What this project is
A Monte Carlo simulation lab for auction theory, written in Python. It is Phase 2 of a self-study plan in auction theory aimed at economic consulting and marketplace data science roles. The repo will become a portfolio piece, so keep it clean, reproducible, and well documented.

## Who I am and how we work
- I'm Matthew, a fourth-year managerial economics student with a statistics minor. R is my primary language. I have almost no Python experience and I am not trying to learn to write Python from scratch.
- **You write the code. I make sure I understand it.** The order for each function:
  1. You write the function and tell me only its name and file. No explanation yet.
  2. I write my own plain-English description in `notes/` first.
  3. You check it: tell me what I got right, and if I misunderstood something, ask a question that points me at the error rather than just correcting it.
  4. Once my description is accurate, explain the function in plain English, line by line where it matters, with small demos where useful. Point out anything that would surprise an R user (zero-based indexing, views vs. copies, broadcasting, mutable defaults, etc.), especially anything my description didn't cover.
  5. Ask whether I'm ready to move on before writing the next function. Don't write it until I say yes.
- Spell out abbreviations and acronyms on first use.
- Be direct. If my reasoning or understanding is wrong, say so.

## Theory I already know
Strategic equivalence of first-price/Dutch and second-price/English auctions; the symmetric equilibrium bid s(v) = ((n-1)/n)v under independent Uniform(0,1) private values; the Revenue Equivalence Theorem; optimal reserve prices (Myerson); the winner's curse; bidding under risk aversion.

## Predictions come before results
I learn by committing to predictions before seeing results. Do NOT state theoretical answers (expected revenue formulas, which format has higher variance, how distributions look, etc.) unless I ask. Before running each experiment, prompt me to write my predictions in the analysis document. After results come back, help me compare them to my predictions.

## Technical conventions
- Python virtual environment with requirements.txt; Git with a Python .gitignore.
- Libraries: NumPy (draws, vectorized operations), SciPy (scipy.stats for distributions), matplotlib (plots). No pandas for Phase 2.
- Use `numpy.random.default_rng(seed)` for reproducibility, not the legacy `np.random.seed`.
- Small, single-purpose functions with docstrings and type hints.
- Keep value distributions and bidding strategies as swappable function arguments, not hardcoded, so later experiments slot in easily.
- Notes mirror the code: each file in `src/` (and `tests/`, and each analysis `.qmd`) gets a matching file in `notes/`, with one `##` section per function (or chunk) in source order. When you add a function, add its empty heading to the matching notes file. I write every paragraph; never write or rewrite my notes for me.
- Folder structure:
  - `src/` — simulation functions
  - `analysis/` — Quarto `.qmd` write-ups with Python chunks (each starts with a Predictions section)
  - `notes/` — my plain-English explanations of the code
  - `output/` — figures
  - `tests/` — pytest tests

## Experiments
1. **Revenue equivalence (current).** n bidders, private values independent Uniform(0,1). First-price: bid ((n-1)/n)·v, highest bid wins and pays its bid. Second-price: bid true value, highest bidder pays the second-highest value. 10,000+ auctions per format for n = 2, 5, 10, using the SAME value draws for both formats (paired comparison). Plots: mean revenue vs. n for both formats with the theoretical curve; overlaid revenue histograms at n = 2; revenue variance vs. n.
2. **Reserve prices.** Optimal reserve vs. no reserve.
3. **Risk aversion.** Bidders with constant relative risk aversion (CRRA) utility.
4. **Common values.** Common-value component with noisy signals (winner's curse).
5. **Later: position auctions for search ads.** Multiple ad slots with different click-through rates, generalized second-price (GSP) auction. Harder than a parameter change: GSP isn't truthful and has multiple equilibria.

## Status
- [x] Experiment 1: project setup
- [x] Experiment 1: predictions recorded (committed before any code)
- [x] Experiment 1: simulation code, tests (19 passing), plots, and analysis chunks written; notes complete
- [x] Experiment 1: rendered; robustness check (10 seeds) added; auction-by-auction comparison added
- [x] Experiment 1: "Predictions vs. results" written; README updated with findings
- [x] Reports render into `docs/` (self-contained HTML, landing page `index.qmd`) via `quarto render`; committed
- [ ] Publish: when Matthew decides, make the repo public and enable GitHub Pages from `main` /docs (repo is private until then)
- [ ] Experiment 2: reserve prices (start with predictions)

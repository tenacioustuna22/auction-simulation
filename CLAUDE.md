# Auction Simulation Lab

## What this project is
A Monte Carlo simulation lab for auction theory, written in Python. It is Phase 2 of a self-study plan in auction theory aimed at economic consulting and marketplace data science roles. The repo will become a portfolio piece, so keep it clean, reproducible, and well documented.

## Who I am and how we work
- I'm Matthew, a fourth-year managerial economics student with a statistics minor. R is my primary language. I have almost no Python experience and I am not trying to learn to write Python from scratch.
- **You write and verify the code; I own the science.** (Changed after Experiment 1. Earlier I explained every function in `notes/`.)
  - You write all code and tests, and check them yourself (tests pass, sanity checks) before handing anything over.
  - For each piece of code, give me a short plain-English summary of *what* it computes and any modeling choice it makes, so I can trust and interpret the results. No line-by-line Python explanations unless I ask.
  - I write the predictions, decide what counts as "too far" (using standard errors), interpret the results, and write the "Predictions vs. results" section.
  - Flag any modeling decision that could change the results (e.g., grid resolution, tie handling, what "optimal" is measured against) and let me decide.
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
- Each experiment uses its own seed (Experiment 1: 2026, Experiment 2: 2027), chosen and committed before that experiment runs. Never change a seed because of the results it produces.
- Small, single-purpose functions with docstrings and type hints.
- Keep value distributions and bidding strategies as swappable function arguments, not hardcoded, so later experiments slot in easily.
- `notes/` holds my Experiment 1 explanations of the code and `notes/general.md`, my Python reference. New code no longer needs notes entries. Never write or rewrite my notes for me.
- Folder structure:
  - `src/` — simulation functions
  - `analysis/` — Quarto `.qmd` write-ups with Python chunks (each starts with a Predictions section)
  - `notes/` — my plain-English explanations of the Experiment 1 code, and my Python reference
  - `output/` — figures
  - `tests/` — pytest tests

## Experiments
1. **Revenue equivalence (done).** n bidders, private values independent Uniform(0,1). First-price: bid ((n-1)/n)·v, highest bid wins and pays its bid. Second-price: bid true value, highest bidder pays the second-highest value. 10,000+ auctions per format for n = 2, 5, 10, using the SAME value draws for both formats (paired comparison). Plots: mean revenue vs. n for both formats with the theoretical curve; overlaid revenue histograms at n = 2; revenue variance vs. n.
2. **Reserve prices (done).** Optimal reserve vs. no reserve, second-price (Part A) then first-price (Part B), on the same draws; reserve grid in steps of 0.01, best reserve reported with its band of statistically tied reserves.
3. **Risk aversion (next).** Bidders with constant relative risk aversion (CRRA) utility.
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
- [x] Experiment 2: predictions recorded; Part A (second-price) and Part B (first-price) code, tests (37 passing), plots, and render; "Predictions vs. results" written
- [ ] Experiment 2: README findings
- [ ] Experiment 3: risk aversion (start with predictions)

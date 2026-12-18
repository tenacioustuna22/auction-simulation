# Auction Simulation Lab

## What this project is
A Monte Carlo simulation lab for auction theory, written in Python, that now builds toward an empirical study: **when eBay Australia switched every auction from a fixed end time ("hard close") to extended bidding ("soft close") on August 17, 2026, did auction prices change?** The simulations produce the theoretical prediction, and real eBay data tests it. The plan comes from `planning/ebay-extended-bidding-brief.md` (December 12, 2026), with decisions since then recorded in `TODO.md`. The work is aimed at economic consulting and marketplace data science roles. The repo will become a portfolio piece, so keep it clean, reproducible, and well documented.

## Who I am and how we work
- I'm Matthew, a fourth-year managerial economics student with a statistics minor. R is my primary language. I have almost no Python experience and I am not trying to learn to write Python from scratch.
- **You write and verify the code; I own the science.** (Changed after Experiment 1. Earlier I explained every function in `notes/`.)
  - You write all code and tests, and check them yourself (tests pass, sanity checks) before handing anything over.
  - For each piece of code, give me a short plain-English summary of *what* it computes and any modeling choice it makes, so I can trust and interpret the results. No line-by-line Python explanations unless I ask.
  - I write the predictions, decide what counts as "too far" (using standard errors), interpret the results, and write the "Predictions vs. results" section.
  - Flag any modeling decision that could change the results (e.g., grid resolution, tie handling, what "optimal" is measured against) and let me decide.
- Spell out abbreviations and acronyms on first use.
- Be direct. If my reasoning or understanding is wrong, say so.
- Raise only issues that matter for the current step. Log anything for a later stage in `TODO.md` instead of listing it in a reply. Keep the "Now" section of `TODO.md` current.

## Theory I already know
Strategic equivalence of first-price/Dutch and second-price/English auctions; the symmetric equilibrium bid s(v) = ((n-1)/n)v under independent Uniform(0,1) private values; the Revenue Equivalence Theorem; optimal reserve prices (Myerson); the winner's curse; bidding under risk aversion.

## Predictions come before results
I learn by committing to predictions before seeing results. Do NOT state theoretical answers (expected revenue formulas, which format has higher variance, how distributions look, etc.) unless I ask. Before running each experiment, prompt me to write my predictions in the analysis document. After results come back, help me compare them to my predictions.

## Technical conventions
- Python virtual environment with requirements.txt; Git with a Python .gitignore.
- Libraries: NumPy (draws, vectorized operations), SciPy (scipy.stats for distributions), matplotlib (plots). No pandas in the simulations. The empirical study may use pandas, `pyarrow` (Parquet files), and `pyfixest` (regressions with fixed effects and clustered standard errors).
- Use `numpy.random.default_rng(seed)` for reproducibility, not the legacy `np.random.seed`.
- Each experiment uses its own seed (Experiment 1: 2026, Experiment 2: 2027, Experiment 3: 2028, Experiment 4: 2029), chosen and committed before that experiment runs. Never change a seed because of the results it produces.
- Small, single-purpose functions with docstrings and type hints.
- Keep value distributions and bidding strategies as swappable function arguments, not hardcoded, so later experiments slot in easily.
- `notes/` holds my Experiment 1 explanations of the code and `notes/general.md`, my Python reference. New code no longer needs notes entries. Never write or rewrite my notes for me.
- Folder structure:
  - `src/auction_sim/` — simulation functions
  - `src/ebay_study/` — empirical study code (e.g., the parser for pasted eBay Product Research results)
  - `data/` — raw and intermediate data; git-ignored, never committed (raw eBay data must not be published)
  - `analysis/` — Quarto `.qmd` write-ups with Python chunks (each starts with a Predictions section)
  - `notes/` — my plain-English explanations of the Experiment 1 code, and my Python reference
  - `output/` — figures
  - `tests/` — pytest tests

## Experiments
1. **Revenue equivalence (done).** n bidders, private values independent Uniform(0,1). First-price: bid ((n-1)/n)·v, highest bid wins and pays its bid. Second-price: bid true value, highest bidder pays the second-highest value. 10,000+ auctions per format for n = 2, 5, 10, using the SAME value draws for both formats (paired comparison). Plots: mean revenue vs. n for both formats with the theoretical curve; overlaid revenue histograms at n = 2; revenue variance vs. n.
2. **Reserve prices (done).** Optimal reserve vs. no reserve, second-price (Part A) then first-price (Part B), on the same draws; reserve grid in steps of 0.01, best reserve reported with its band of statistically tied reserves.
3. **Common values and the winner's curse (next simulation).** True common value V; each bidder sees a noisy signal. Second-price format (as on eBay). Naive bidders vs. smarter bidding rules; the curse is measured by the winner's average profit, how often the winner loses money, and the average loss when they do. Anchor parameters to the Kagel–Levin lab experiments where possible.
4. **Ending rules: hard close vs. soft close.** Incremental bidders and snipers; a late bid fails with probability p under a hard close. Deliverable: the predicted direction and rough size of the price change from hard to soft close, which the eBay data then tests. Anchor inputs to published figures (Ariely, Ockenfels & Roth 2005; Roth & Ockenfels 2002; Ockenfels & Roth 2006).

Dropped: risk aversion (doesn't bear on ending rules) and position auctions for search ads (they run inside closed ad platforms).

## Empirical study: eBay Australia's switch to extended bidding
- **Outcome data:** eBay Product Research, reached through Matthew's free US seller account with the site set to ebay.com.au and the format set to Auction. It has no export, so tables are copied from the browser into `data/raw/ebay/` and read by `src/ebay_study/product_research.py`. Prices are shown in US dollars at about the sale-date market rate, so they are compared directly with TCGplayer's US dollar prices.
- **Benchmark:** TCGplayer market price per card, from the TCGCSV daily archive.
- **Main model:** a triple difference on ln(eBay price / market price), with card fixed effects and standard errors clustered by card: 2026 vs. 2025, before vs. after August 17. A 2026-only before/after comparison is reported alongside it.
- **First gate:** the feasibility check. Data are collected and joined; the smallest detectable effect is about 5.3% (before clustering). The decision (and whether to wait for February 2027 data) is on hold until Experiments 3 and 4 are done. **Never run the before/after (treatment) estimate before Matthew has made that decision and written his predictions.**

## Status
- [x] Experiment 1: project setup
- [x] Experiment 1: predictions recorded (committed before any code)
- [x] Experiment 1: simulation code, tests (19 passing), plots, and analysis chunks written; notes complete
- [x] Experiment 1: rendered; robustness check (10 seeds) added; auction-by-auction comparison added
- [x] Experiment 1: "Predictions vs. results" written; README updated with findings
- [x] Reports render into `docs/` (self-contained HTML, landing page `index.qmd`) via `quarto render`; committed
- [x] Published: repo is public; GitHub Pages serves `main` /docs at https://tenacioustuna22.github.io/auction-simulation/ and the README links to the rendered reports
- [x] Experiment 2: predictions recorded; Part A (second-price) and Part B (first-price) code, tests (37 passing), plots, and render; "Predictions vs. results" written
- [x] Experiment 2: README findings
- [x] Project redirected to the eBay extended-bidding study (December 2026); experiments renumbered
- [x] Product Research access confirmed (free US account, ebay.com.au); currency conversion checked against Reserve Bank of Australia rates; parser for pasted results written (tests: 47 passing)
- [x] Feasibility data: 18 Pokémon cards pasted and cleaned (title flags, 2× outlier rule against market price); TCGplayer daily prices downloaded from TCGCSV and joined to every sale (`python -m ebay_study.tcgplayer_prices`, then `python -m ebay_study.panel`); tests: 88 passing
- [ ] Feasibility decision: on hold until Experiments 3 and 4 are done. No before/after estimate until then.
- [ ] Experiment 3: common values (decisions pending, then predictions)
- [ ] Experiment 4: ending rules

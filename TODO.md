# To-do

Working checklist for the eBay extended-bidding study and the remaining simulations. **Now** is the only section that needs attention; everything below it waits until its stage comes up.

## Now

- [ ] **Feasibility counts (Matthew pastes, Claude counts).** Status on December 17, 2026: 6 Pokémon cards give 304 / 152 / 182 / 113 auction sales (2025 before / 2025 after / 2026 before / 2026 after). Magic is too thin (1–10 per period per card) and has been dropped. Next (December 18): Matthew pastes about 10 more Pokémon cards. Claude reports counts per period, raw and after removing obvious non-product rows (fakes, lots, damaged cards), and an updated detectable effect. Full cleaning rules come after feasibility passes. For each candidate card, paste the Product Research auction table for each of the four periods into `data/raw/ebay/`, one file per card per period. The parser does the counting. Keep adding cards until the total reaches several hundred auction sales in each period.
- [ ] **Experiment 3 decisions (Matthew).** (a) Compare naive bidders with one or both of the smarter bidding rules (recommended: all three). (b) Uniform value and noise as the main run, Normal/Normal as a robustness check?
- [ ] **Housekeeping (Claude).** Update CLAUDE.md, the README, and `index.qmd` to the new plan.
- [ ] **TCGplayer price-download script (Claude).** Build it and test it on 2–3 dates. Hold off on the full download until feasibility passes.

## Decided

- One repo. Python throughout, with `pyfixest` for regressions. Pandas is allowed in the empirical half only. Data is saved as Parquet.
- Experiments renumbered: 3 = common values, 4 = ending rules. Risk aversion and position auctions are dropped.
- Common values: second-price format. The curse is measured as the winner's average profit, plus how often the winner loses money and the average loss when they do.
- Simulation inputs are anchored to published figures wherever possible.
- No currency conversion. Product Research shows ebay.com.au prices in US dollars, converted at about the sale-date market rate. It updates daily and stays within about 0.5% of the Reserve Bank of Australia (RBA) rate, tested December 10–11, 2026. Its prices are compared directly with TCGplayer's US dollar prices. RBA rates (`data/raw/rba/`) are used only for checks.
- Pokémon only. Magic is dropped because it has too few Australian auctions.
- Graded cards are kept and counted separately from ungraded ones.
- Four periods, matched across years: "before" is February 1 – August 16 and "after" is August 17 – December 16, in both 2025 and 2026. Collect each card over February 1, 2025 – December 16, 2026 in one search.
- `data/` is git-ignored. Raw eBay data is never committed.
- eBay data comes from Product Research through the free US account, with the site filter set to ebay.com.au. Results are collected by copy-paste and read by `src/ebay_study/product_research.py`.

## Later: data collection

- [ ] Define which sales count as "Australian auctions": sellers located in Australia only, or any auction on ebay.com.au? Then apply the same seller-location filter to every Product Research search.
- [ ] Product Research's format-filter count can be larger than the table: 184 auctions vs. 157 rows for Charizard ex 223/197. The table is complete (4 pages of 50, last page 7), so the extra sales are ones Product Research doesn't show. If the gap varies a lot between cards or periods, look into it.
- [ ] Keep searches for different cards from overlapping. Pasted rows have no item ID, so duplicates can't be detected.
- [ ] The currency test only covers recent sales (the public sold search reaches back about 90 days). We assume Product Research converted 2025 sales the same way.
- [ ] Check eBay's User Agreement and Product Research terms on publishing results drawn from its data.

## Later: matching and cleaning (milestone 5)

- [ ] Match titles to TCGplayer products by card number, set, and finish. Drop Japanese and Chinese versions, lots, and titles without a card number.
- [ ] Removed listings (title replaced by the item number): drop, or keep because the search was for one card?
- [ ] Graded cards: read the grading company and grade from the title. Decide whether to pool them with ungraded sales (using a card × grade fixed effect) or analyze ungraded only.
- [ ] Drop listings that aren't the product before any outlier rule: fakes and novelty cards (e.g., "HP1500 GOLD FOIL" at $3.51), lots containing several cards (these also appear in more than one card's search), and damaged cards ("HEAVILY PLAYED").
- [ ] Outlier rule for prices far below market (for example, a $19.74 "Charizard" sale with 1 bid).
- [ ] eBay's condition field is unreliable. Optional robustness check: restrict to titles containing "NM" or "Near Mint".
- [ ] No seller ID: repeated sellers (seen as identical titles) can't be clustered. Decide how to handle this.
- [ ] Rows labeled "eBay shipping" show $0.00 shipping, which may not mean the buyer paid nothing. Check what the buyer actually paid before treating them as free.
- [ ] Shipping: total cost is the main outcome. Robustness: item price only, and a free-shipping control.

## Later: benchmark (TCGplayer via TCGCSV)

- [ ] Daily or weekly prices? Decide after the card list exists.
- [ ] Which benchmark date to match to each sale (proposed: the most recent price date on or before the sale).
- [ ] Unpacking the archives: try the `py7zr` Python package first; ask before installing 7-Zip.
- [ ] Measure one archive's size and estimate total disk use before the full download.

## Later: design and estimation

- [ ] Card selection: released before February 2025; not hit by bans or major reprints.
- [ ] Use heteroskedasticity-robust standard errors (clustered by card) by default. A test on December 17, 2026 found the spread of prices differs a lot between cards (Brown–Forsythe p < 0.001). Across periods the core spread is similar; the only significant result came from the Breusch–Pagan test, and it was driven by a few outliers.
- [ ] With few cards, standard errors clustered by card are unreliable. Use a wild cluster bootstrap, or report standard errors that are not clustered alongside the clustered ones.
- [ ] Outliers drive the power estimate: the spread of log prices within card and quarter is 0.15 with the extreme 10% of sales trimmed, and 0.35 without trimming.
- [ ] Windows: keep the February 1 start? Unequal before/after lengths, or about 4 months each?
- [ ] Did Australian auctions have extended bidding before August 17, 2026 (the "limited pilot")? Read eBay Australia's August 3, 2026 announcement.
- [ ] Possible "donut": exclude about August 3–30 in both years, if there was a pilot or sellers reacted to the announcement.
- [ ] Other eBay Australia changes near August 17, 2026 (fees, buyer protection).
- [ ] Exchange-rate threat: plot AUD/USD over both windows, and control for it.
- [ ] Format switching: did auction counts change relative to fixed-price listings after the switch?
- [ ] Secondary outcomes: number of bids is available. Bid timing probably is not.
- [ ] Statistical power, estimated from the collected data.
- [ ] Validate the estimation code on simulated panels with a known effect.
- [ ] Main triple difference, the 2026-only comparison, the event study, the 2025 placebo test, and shipping robustness checks.

## Later: simulations

- [ ] Experiment 3 (common values): seed 2028, committed before running. Predictions first. Confirm the Kagel–Levin (and Kagel–Levin–Harstad) parameters from the papers.
- [ ] Experiment 4 (ending rules): seed 2029. Anchor inputs to Ariely, Ockenfels & Roth (2005), Roth & Ockenfels (2002), and Ockenfels & Roth (2006). Vary any input with no published value over a range.

## Later: write-up and publishing

- [ ] Verify that Bapna, Gu & Gupta (2026) exists (check the DOI). Use its 7% as context only: it measures sniping under a hard close, not the rule change.
- [ ] Verify the eBay Australia timeline against the sources listed in the brief.
- [ ] Decide when to make the repo public and turn on GitHub Pages.

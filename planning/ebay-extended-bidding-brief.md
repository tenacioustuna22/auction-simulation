# Project brief: Auction simulations → eBay extended-bidding study

*Context handoff for Claude Code. Written December 12, 2026.*

---

## 1. The big picture

The auction simulation project (Monte Carlo simulations of auction theory) is being extended into an **empirical study of a real rule change**:

> **Research question:** When eBay switched from a fixed auction end time ("hard close") to extended bidding ("soft close"), did auction prices change?

Here's the plan in one sentence: **the simulations produce the theoretical prediction, and real eBay data tests it.** This gives the simulation project a concrete endpoint. The original endpoint was an ad-auction simulation, and that has been dropped.

---

## 2. Simulation project: revised plan

Original plan and what happens to each item:

| # | Topic | Status | Decision |
|---|---|---|---|
| 1 | Revenue equivalence: first-price vs. second-price, independent Uniform(0,1) private values | Complete | Baseline. If every bidder used eBay's proxy bidding truthfully, the ending rule wouldn't matter. Sniping is a departure from that baseline. |
| 2 | Reserve prices: optimal reserve vs. no reserve | Complete | Done. **The README still lists it as planned, so update it.** Relevant to eBay because starting prices and reserves affect how many bidders enter. |
| 3 | Risk aversion: constant relative risk aversion (CRRA) bidders | Planned | **Skip.** It doesn't bear on ending rules. |
| 4 | Common values and the winner's curse | Planned | **Do it. Matthew wants this.** It matters for eBay: collectible cards are partly common-value goods (resale value), and one leading explanation for sniping is that early bids reveal information to rivals. |
| 5 | Position auctions for search ads (generalized second-price, GSP) | Planned | **Drop.** Ad auctions happen inside platforms' closed systems and aren't useful to Matthew. |
| 6 | **New: ending rules (hard close vs. soft close)** | Not started | **This is the bridge to the eBay study.** |

### 2a. Common values and winner's curse (item 4): suggested design

- Each item has a true common value $V$. Each bidder $i$ gets a noisy private signal $s_i = V + \varepsilon_i$, with $\varepsilon_i \sim \mathcal{N}(0, \sigma^2)$ or uniform noise.
- Simulate **naive bidders**, who bid their signal as if it were the true value, and show that the winner systematically overpays: $\mathbb{E}[V \mid s_i \text{ is the highest signal}] < s_i$. That's the winner's curse.
- Then simulate **equilibrium or "shaded" bidders**, who bid the expected value conditional on having the highest signal. Show that shading removes the curse.
- Show how the curse grows with the number of bidders $n$ and the noise $\sigma$.
- **Link to eBay:** in a common-value setting, seeing other bids is informative. Bidders have a reason to hide their interest until the end, which is sniping. Keep this connection in mind for item 6.

### 2b. Ending rules (item 6): suggested design (Ockenfels & Roth logic)

eBay is effectively a second-price auction run through proxy bidding: you enter a maximum, and eBay raises your bid automatically in increments. Simulate two types of bidder:

- **Incremental bidders**, who bid up step by step over the course of the auction, reacting to being outbid.
- **Snipers**, who submit one bid at the last moment. Under a **hard close**, a last-second bid has probability $p$ of failing to register. Under a **soft close** (any bid in the final 60 seconds resets the clock to 60 seconds; this is Australia's rule), last-second bids leave time for others to respond, so sniping loses its advantage.

Compare expected final price, winner surplus, and the timing of bids under each rule, while varying $p$, the share of snipers, and the number of bidders. **The deliverable is a predicted direction and rough size for the price change when going from hard close to soft close.** That prediction is what the eBay data tests.

---

## 3. The real-world rule change (facts to build on)

- **July 2025:** eBay began testing extended bidding on **select trading card auctions** in the US. Under the original test, a bid in the last 2 minutes extended the auction by 2 minutes. The current US help page describes a 60-second reset.
- **Early 2026:** vehicles were added to the US test.
- **August 17, 2026:** **eBay Australia moved every auction to extended bidding.** Each bid in the last 60 seconds adds 60 seconds. Sellers apparently had no choice of format. eBay claims the pilot produced stronger bidding and higher final prices on many high-demand listings. **That claim is unverified, and checking it is the point of this study.**
- **The US test is not labeled.** eBay doesn't show on a listing or in its bid history whether an auction is in the test. So US card auctions are a mix of both formats, and that makes them a contaminated control group.
- **Verify:** coverage describes the Australia expansion as coming "after a limited pilot." If some Australian card auctions already had extended bidding before August 17, the "before" period is partly treated. Read eBay Australia's original announcement post (August 3, 2026, on the eBay Australia community announcements board).

### Existing research (none studies the 2025–26 eBay change itself)

- **Ockenfels & Roth:** eBay's hard close produced much more last-second bidding than Amazon's auto-extending soft close.
- **Hard vs. soft close field experiment (Houser and coauthors):** theory predicts lower seller revenue under a hard close, but the sample was too small to say much.
- **Overstock study:** sniping still happened under a soft close.
- **Bapna, Gu & Gupta (2026):** using Xbox 360 auctions on eBay, sniping lowered final prices by about $33, roughly 7% of item value. **This gives a testable prediction: removing sniping should raise prices by something like 7%.**

---

## 4. Empirical design

### Sample
- **One card game only**, either **Pokémon or Magic: The Gathering**, whichever has more Australian eBay auction volume. Don't pool genres.
- Choose **30–100 frequently traded cards**, all in **one condition (near mint)**, because the benchmark has no breakdown by condition.
- What matters is volume *per card*: each card needs many Australian auction sales both before and after August 17, 2026.

### Benchmark (the control)
Use the **TCGplayer Market Price** for the same card on the same date. TCGplayer is a separate US marketplace, not eBay, so eBay's rule change can't affect it. It tracks the overall card market. Convert it to Australian dollars at each sale date's exchange rate.

### Main model (Matthew's design: market-price benchmark plus a year-earlier comparison)
The outcome is the Australian auction price relative to the market price. It is compared before and after August 17 in 2026, *net of the same before/after change in 2025*. The 2025 change captures normal seasonal movement in the ratio. For card $i$ sold at time $t$:

$$\ln\!\left(\frac{P^{\text{AU}}_{it}}{M_{it}}\right) = \alpha_i + \gamma\,\text{Y2026}_t + \lambda\,\text{PostAug}_t + \delta\,(\text{Y2026}_t \times \text{PostAug}_t) + \varepsilon_{it}$$

- $P^{\text{AU}}_{it}$: Australian eBay auction price **including shipping**, i.e., the buyer's total cost (winning bid + shipping), in AUD. See "Shipping" below.
- $M_{it}$: TCGplayer market price, converted to AUD. TCGplayer's market price excludes shipping. That's fine because the card fixed effect absorbs the steady gap (see below).
- $\alpha_i$: card fixed effect. It absorbs any steady Australian premium or discount (shipping, import costs, a thinner market).
- $\text{Y2026}_t$: 1 for sales in the 2026 window, 0 for sales in the 2025 window. Each window runs roughly February through December.
- $\text{PostAug}_t$: 1 for sales on or after August 17 *in either year*.
- $\delta$: the effect of extended bidding. Cluster standard errors by card.

$$\hat{\delta} = \big(\overline{r}_{2026,\text{post}} - \overline{r}_{2026,\text{pre}}\big) - \big(\overline{r}_{2025,\text{post}} - \overline{r}_{2025,\text{pre}}\big), \qquad r = \ln(P/M)$$

This is a triple difference: before/after, 2026 vs. 2025, and eBay vs. the benchmark. **It needs Australian auction data for both 2025 and 2026.**

**Simpler version, reported alongside it:** a 2026-only before/after comparison, $\ln(P/M)_{it} = \alpha_i + \delta\,\text{Post}_t + \varepsilon_{it}$, where $\text{Post}_t = \mathbf{1}[t \geq \text{August 17, 2026}]$. If both versions agree, the result is stronger.

### Shipping
- **Use total cost on the eBay side.** Buyers bid with shipping in mind, and sellers choose how to split the price between the item and shipping. A "free shipping" listing has the shipping built into the item price. If you compare item prices only, free-shipping and paid-shipping listings aren't measured the same way. Total cost (bid + shipping) puts every listing on the same footing.
- **A steady gap between eBay and TCGplayer doesn't bias $\delta$.** Suppose shipping makes the eBay total, say, 10% higher than TCGplayer's item-only price. In logs that's a constant added to $\ln(P/M)$ for that card, so the card fixed effect $\alpha_i$ absorbs it. The triple difference also cancels anything that is the same in both years.
- **What would bias $\delta$:** shipping costs or fees that *changed* around August 17, 2026, but not around August 17, 2025. For example, an eBay Australia fee change or an Australia Post rate change at that time. Check for these (see Checks, item 5).
- **Minor caveat:** a flat-dollar shipping charge is a larger share of a cheap card's price. If a card's price moves a lot over time, its log gap moves a little. This is small for cards with stable prices, and the robustness check below catches it.

### Checks
1. **Event study:** estimate the price ratio month by month in each year. In 2026 it should match the 2025 pattern before August and diverge afterward.
2. **2025-only placebo test:** run the simple 2026-only model on 2025 data, with a pretend switch date of August 17, 2025. The result should be close to zero. If it isn't, there is a seasonal pattern, which is exactly why the main model includes 2025.
3. **Secondary outcomes**, which are closer to the theory: number of bids, share of bids in the final minute, sell-through rate.
4. **Format switching:** compare auction counts before and after. Sellers moving between auctions and fixed-price listings would change which cards get auctioned.
5. **Confounds:** look for other eBay Australia changes near August 17, 2026, such as seller fees or buyer protection fees.
6. **Shipping robustness:** rerun with item-only price, and add a free-shipping indicator as a control. If the results hold up, shipping isn't driving the finding.
7. **Robustness (optional):** use Australian fixed-price sales of the same cards as an alternative control, and a narrow window of a few weeks around the switch date.

**Power:** estimate it from the actual data once it's collected. Use the observed spread of $\ln(P/M)$ in the pre-period and the sample size in each group.

---

## 5. Data sources

### 5a. TCGplayer price history via TCGCSV (the benchmark)
- TCGplayer itself doesn't provide historical prices. **TCGCSV** (tcgcsv.com) is a free mirror that saves TCGplayer prices **daily**, with an archive back to **February 8, 2024**.
- **Archive URL pattern:** `https://tcgcsv.com/archive/tcgplayer/prices-YYYY-MM-DD.ppmd.7z`
- Each archive is **one day, covering all games and sets**. It's compressed with 7-Zip using the PPMd method. Inside, the folders run date → category (game) → group (set). Example: `2024-02-08/3/3170/prices` is Pokémon (category 3), set 3170, on that date.
- **Category IDs:** 1 = Magic, 3 = Pokémon.
- Prices are per **product × subTypeName** (Normal / Foil / Holofoil, etc.). **There's no breakdown by condition.**
- The CSV files on TCGCSV's front page are **current snapshots only** and have no dates. The `modifiedOn` column is when the product's listing details were last edited, **not** a price date. Don't use it as a time variable.
- **Data quality:** use `marketPrice` only. `highPrice` contains junk values (e.g., 999.0), and some `marketPrice` values are blank, so drop those.
- Product names and set details come from TCGCSV's current product files (`https://tcgcsv.com/tcgplayer/{categoryId}/{groupId}/products` and the matching CSV). Join to prices on `productId`.
- **Don't scrape TCGplayer directly.** Their official API isn't granting new access, and collecting data without permission isn't allowed. TCGCSV is the sanctioned route.

### 5b. eBay Australia auction sales (the outcome)
- **eBay Product Research** (formerly called Terapeak), in Seller Hub: up to **3 years** of sold data. You can filter by **listing format (auction), condition, buyer and seller location, and eBay marketplace (ebay.com.au)**. It also reports average shipping costs.
- **Access is unclear.** eBay Australia's help page says Product Research is only for Pro sellers, while its seller centre says it's free to all sellers. Matthew needs to log in and check.
- **Bulk export is unclear.** It may require manual collection. **Check eBay's terms before automating anything, and don't scrape eBay.**
- **You need shipping cost for each individual sale, not just the average.** Check whether Product Research shows the shipping on each sold listing.
- **This is the pass/fail feasibility check for the whole project.** It needs to show a meaningful number of Australian auction sales in each of the four groups (2025 and 2026, before and after August 17) across the candidate cards. Formal power comes from the data afterward.

---

## 6. Task for Claude Code: TCGCSV weekly download script

**Goal:** build a weekly panel of TCGplayer market prices for Magic and Pokémon, covering the 2025 placebo window and the 2026 before/after window.

**Spec:**
1. **Dates:** every **Monday from 2025-02-03 through the most recent available Monday**, about 95 files. If a date's archive is missing (HTTP 404), try the next day, up to Sunday, and log the substitution.
2. **Download** each `prices-YYYY-MM-DD.ppmd.7z` into `data/raw/tcgcsv/`.
   - Skip files that already exist, so the script can be rerun safely.
   - Retry on errors with backoff, and wait between requests (a few seconds). Be polite to a free service.
   - Log every date: downloaded, skipped, substituted, or failed.
3. **Extract** only categories **1 and 3** from each archive.
   - Use the `7z` command-line tool (Matthew may need to install 7-Zip). Python's `py7zr` with `pyppmd` may handle PPMd, but test it on one file first.
   - Extract to a temporary folder and delete it after parsing, so the disk doesn't fill up.
4. **Inspect one extracted `prices` file before writing the parser.** It is probably JSON with a list of records (`productId`, `lowPrice`, `midPrice`, `highPrice`, `marketPrice`, `directLowPrice`, `subTypeName`), but confirm the actual structure.
5. **Output** one tidy table, saved as Parquet (or CSV if Matthew prefers). Columns:
   `date, categoryId, groupId, productId, subTypeName, marketPrice, lowPrice, midPrice`
   Drop rows with a missing `marketPrice`.
6. **Product names:** fetch the current product files for every group in categories 1 and 3 once, save them to `data/raw/tcgcsv/products/`, and join on `productId` to add `name`, `groupName`, `extNumber`, and `extRarity`.
7. **Report at the end:** number of dates covered, rows per category, number of unique products, and any failed dates.
8. **Start small:** run it on 2–3 dates first, show Matthew the output, then run the full download. Check the size of one archive first and estimate total disk use before downloading everything.

**Note:** the claude.ai cloud workspace can't reach tcgcsv.com, so this script must run on Matthew's machine. That's where Claude Code runs.

---

## 7. Milestones (each with a measurable finish line)

| # | Milestone | Done when |
|---|---|---|
| 1 | eBay data feasibility check (Matthew, in Product Research) | He knows whether he can see Australian auction sales by card back to early 2025, and has a rough count in each of the four groups (2025 and 2026, before and after August 17) |
| 2 | TCGCSV download script | The weekly panel file exists and the summary report is printed |
| 3 | Common values / winner's curse simulation | Naive vs. shaded bidding comparison done, with how the curse grows with $n$ and $\sigma$ |
| 4 | Choose genre and card list | 30–100 card product IDs selected, based on Australian auction volume |
| 5 | Build the analysis dataset | One row per Australian auction sale (total cost including shipping, item price, shipping, free-shipping flag), with the matched benchmark price in AUD |
| 6 | Ending-rule simulation | A predicted direction and size of the price change from hard close to soft close |
| 7 | Main estimate plus checks | Triple-difference $\hat{\delta}$ with clustered standard errors, the 2026-only comparison, event-study plot, 2025 placebo, shipping robustness |
| 8 | Write-up | Short report comparing the estimate with eBay's claim, the simulation's prediction, and the roughly 7% sniping effect from Bapna, Gu & Gupta |

Milestones 2–3 can run in parallel with milestone 1. **Milestone 1 decides whether the empirical half is viable**, so it has priority.

---

## 8. Open questions to resolve

- Can Matthew access eBay Product Research on eBay Australia, and can results be exported?
- Did Australian card auctions have extended bidding before August 17, 2026 (the "limited pilot")?
- Which game has more Australian auction volume: Pokémon or Magic?
- Were there other eBay Australia policy or fee changes near August 17, 2026?
- Which language should the analysis use: R or Python?

---

## 9. Sources

- eBay US, "How bidding works" (current extended-bidding wording): https://www.ebay.com/help/buying/bidding/bidding?id=4003
- Wayback Machine snapshots of that page, to see how the wording changed: https://web.archive.org/web/*/https://www.ebay.com/help/buying/bidding/bidding?id=4003
- eBay Australia announcements board (the "Introducing Extended Bidding" post, dated August 3, 2026): https://community.ebay.com.au/t5/eBay-Announcements/bg-p/eBayAnnouncements
- Value Added Resource, on eBay Australia expanding extended bidding to all auctions: https://www.valueaddedresource.net/ebay-expands-extended-bidding-auctions/
- Value Added Resource, on the 2025 trading card test: https://www.valueaddedresource.net/ebay-tests-extended-bidding-trading-card-auctions/
- EcommerceBytes, including the note that the test isn't labeled on listings: https://www.ecommercebytes.com/82vk
- Shopifreaks, on the August 17 Australia switch: https://www.shopifreaks.com/ebay-applies-extended-bidding-to-every-auction-in-australia-on-august-17-and-ends-the-fixed-close-that-enabled-sniping/
- TCGCSV FAQ (price archive): https://tcgcsv.com/faq
- TCGplayer, what its price points mean: https://help.tcgplayer.com/hc/en-us/articles/222376867-What-do-the-different-price-points-on-TCGplayer-com-mean
- eBay Australia, Product Research help: https://www.ebay.com.au/help/selling/selling-tools/terapeak-research?id=4853
- Ockenfels & Roth, late bidding on eBay vs. Amazon: https://web.stanford.edu/~alroth/papers/equilibrium.geb.pdf
- Hard vs. soft close field experiment: https://mason.gmu.edu/~dhouser/hard.pdf
- Sniping in soft-close auctions (Overstock): https://www.researchgate.net/publication/332402193_Sniping_in_soft-close_online_auctions_empirical_evidence_from_overstock
- Bapna, Gu & Gupta (2026), returns to sniping on eBay: https://doi.org/10.1177/10591478261485795

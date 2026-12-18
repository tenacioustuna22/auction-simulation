"""Build the sales panel: every eBay Australia auction sale joined to its market price.

For each sale of an included card, the panel records the study period, the
grade read from the title, the title flags, and TCGplayer's market price for
that card on the sale date. If there's no price for the sale date itself, the
most recent earlier price is used, as long as it is no more than
``MAX_STALE_DAYS`` days old. The outcome is the log of the eBay price over that
market price:

    log_ratio = ln(eBay price / TCGplayer market price)

and ``log_ratio_total`` uses the price plus shipping instead.

Run as a script, after ``ebay_study.tcgplayer_prices``:

    python -m ebay_study.panel
"""

from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

from ebay_study.cards import CARDS_BY_SLUG
from ebay_study.product_research import parse_file
from ebay_study.title_flags import DROP_FLAGS, grade, title_flags

RAW_DIR = Path("data/raw/ebay")
PRICES_PATH = Path("data/interim/tcgplayer_prices.parquet")
OUT_PATH = Path("data/interim/sales_panel.parquet")

SWITCH_MONTH_DAY = (8, 17)  # eBay Australia switched to extended bidding on August 17, 2026
PERIOD_START = (2, 1)       # "before" runs February 1 – August 16
PERIOD_END = (12, 16)       # "after" runs August 17 – December 16
PERIODS = ("2025 before", "2025 after", "2026 before", "2026 after")
MAX_STALE_DAYS = 7
MARKET_SUB_TYPE = "Holofoil"


def period_of(day: date) -> str | None:
    """The study period a sale date falls in, or None if it falls between periods.

    Periods are matched across years: "before" is February 1 – August 16 and
    "after" is August 17 – December 16, in 2025 and 2026.
    """
    if day.year not in (2025, 2026):
        return None
    month_day = (day.month, day.day)
    if month_day < PERIOD_START or month_day > PERIOD_END:
        return None
    return f"{day.year} {'after' if month_day >= SWITCH_MONTH_DAY else 'before'}"


def load_sales(raw_dir: Path = RAW_DIR) -> pd.DataFrame:
    """Parse every pasted file and keep the included cards' auction sales."""
    records = []
    for path in sorted(raw_dir.glob("*.txt")):
        records.extend(parse_file(path))
    sales = pd.DataFrame.from_records(records)
    sales = sales[sales["listing_format"] == "Auction"]
    included = {slug for slug, card in CARDS_BY_SLUG.items() if card.excluded is None}
    unknown = set(sales["search"]) - set(CARDS_BY_SLUG)
    if unknown:
        raise ValueError(f"Files for cards not listed in ebay_study.cards: {sorted(unknown)}")
    sales = sales[sales["search"].isin(included)].rename(columns={"search": "slug"})
    return sales.reset_index(drop=True)


def add_title_fields(sales: pd.DataFrame) -> pd.DataFrame:
    """Add the period, grade, flags, and whether each sale is dropped by its flags."""
    out = sales.copy()
    out["date_sold"] = pd.to_datetime(out["date_sold"])
    out["period"] = [period_of(d.date()) for d in out["date_sold"]]
    out["grade"] = [grade(t) for t in out["title"]]
    bids = [None if pd.isna(b) else int(b) for b in out["bids"]]
    flags = [title_flags(t, CARDS_BY_SLUG[s], bool(r), b)
             for t, s, r, b in zip(out["title"], out["slug"], out["removed"], bids)]
    out["title_flags"] = ["; ".join(f) for f in flags]
    out["dropped_by_flags"] = [bool(set(f) & DROP_FLAGS) for f in flags]
    return out


def attach_market_price(sales: pd.DataFrame, prices: pd.DataFrame,
                        max_stale_days: int = MAX_STALE_DAYS) -> pd.DataFrame:
    """Join each sale to its card's most recent market price on or before the sale date.

    Prices older than ``max_stale_days`` are not used (the market price is left
    empty). Adds ``market_price``, ``market_date``, ``log_ratio`` and
    ``log_ratio_total``.
    """
    market = (prices[prices["sub_type"] == MARKET_SUB_TYPE]
              .dropna(subset=["marketPrice"])
              .loc[:, ["slug", "date", "marketPrice"]]
              .rename(columns={"date": "market_date", "marketPrice": "market_price"})
              .sort_values("market_date"))
    market["market_date"] = market["market_date"].astype("datetime64[ns]")
    left = sales.sort_values("date_sold").reset_index().rename(columns={"index": "_row"})
    left["date_sold"] = left["date_sold"].astype("datetime64[ns]")
    joined = pd.merge_asof(left, market, left_on="date_sold", right_on="market_date", by="slug",
                           direction="backward", tolerance=pd.Timedelta(days=max_stale_days))
    joined = joined.sort_values("_row").drop(columns="_row").reset_index(drop=True)
    joined["log_ratio"] = np.log(joined["price"] / joined["market_price"])
    joined["log_ratio_total"] = np.log((joined["price"] + joined["shipping"]) / joined["market_price"])
    return joined


def build_panel(raw_dir: Path = RAW_DIR, prices_path: Path = PRICES_PATH) -> pd.DataFrame:
    """Parse the pasted sales, add title fields, and join market prices."""
    sales = add_title_fields(load_sales(raw_dir))
    prices = pd.read_parquet(prices_path)
    return attach_market_price(sales, prices)


def main() -> None:
    """Build the panel, write it to Parquet, and print counts by period."""
    panel = build_panel()
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    panel.to_parquet(OUT_PATH, index=False)
    kept = panel[~panel["dropped_by_flags"] & panel["period"].notna()]
    print(f"Wrote {len(panel)} sales to {OUT_PATH}")
    print(f"Kept after title flags, inside the four periods: {len(kept)}")
    print(kept.groupby("period").size().reindex(PERIODS).to_string())
    print(f"Sales without a market price: {int(kept['market_price'].isna().sum())}")


if __name__ == "__main__":
    main()

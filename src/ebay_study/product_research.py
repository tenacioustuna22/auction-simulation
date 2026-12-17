"""Parse eBay Product Research results that were copied from the browser.

Product Research has no export button, so results are collected by selecting
the results table, copying it, and pasting it into a text file in
``data/raw/ebay/``. Each file holds one search over one date range, named

    {search-slug}_{YYYY-MM-DD}_{YYYY-MM-DD}.txt

for example ``charizard-ex-obf-223_2025-08-17_2025-12-13.txt``. Every file is
assumed to be filtered to the ebay.com.au site; the listing format is read
from each row.

In the pasted text, every row of the table ends its title with a line that
reads ``Edit`` (the Actions column), followed by eight values: average sold
price, listing format, average shipping, free-shipping share, total sold,
item sales, bids, and date last sold. The parser anchors on those ``Edit``
lines.

Run as a script to parse every file and write one CSV:

    python -m ebay_study.product_research
"""

import csv
import re
from dataclasses import asdict, dataclass
from datetime import date, datetime
from pathlib import Path

REMOVED_MARKER = "This listing has been removed for a policy violation."
VALUES_PER_ROW = 8
NO_BIDS = {"–", "-", "—"}
EBAY_SHIPPING = "eBay shipping"

_MONEY = re.compile(r"^\$([\d,]+\.\d{2})$")
_FREE_SHIPPING = re.compile(r"^(\d+)% Free shipping$")
_FILENAME = re.compile(r"^(?P<search>.+)_(?P<start>\d{4}-\d{2}-\d{2})_(?P<end>\d{4}-\d{2}-\d{2})$")


@dataclass(frozen=True)
class SoldListing:
    """One row of a Product Research "Sold" table.

    For an auction, a row is a single sale, so the "average" price and
    shipping are that sale's price and shipping. For a multi-quantity
    fixed-price listing, they are averages over ``total_sold`` sales.
    """

    title: str
    removed: bool
    price: float
    listing_format: str
    shipping: float
    free_shipping_pct: int | None
    ebay_shipping: bool
    total_sold: int
    item_sales: float
    bids: int | None
    date_sold: date


def parse_money(text: str) -> float:
    """Convert a value such as ``$1,437.28`` to a float."""
    match = _MONEY.match(text)
    if match is None:
        raise ValueError(f"Expected a dollar amount, got {text!r}")
    return float(match.group(1).replace(",", ""))


def parse_free_shipping_pct(text: str) -> int | None:
    """Convert a value such as ``100% Free shipping`` to the integer 100.

    Some rows show ``eBay shipping`` (eBay's own shipping program) instead of
    a free-shipping share; those return None.
    """
    if text == EBAY_SHIPPING:
        return None
    match = _FREE_SHIPPING.match(text)
    if match is None:
        raise ValueError(f"Expected 'N% Free shipping', got {text!r}")
    return int(match.group(1))


def parse_bids(text: str) -> int | None:
    """Convert the Bids column to an integer, or None when it shows a dash."""
    if text in NO_BIDS:
        return None
    return int(text)


def parse_date(text: str) -> date:
    """Convert a value such as ``Aug 31, 2025`` to a date."""
    return datetime.strptime(text, "%b %d, %Y").date()


def _previous_nonblank(lines: list[str], index: int, stop: int) -> int:
    """Return the index of the last non-blank line before ``index``, not before ``stop``."""
    for i in range(index - 1, stop - 1, -1):
        if lines[i]:
            return i
    raise ValueError(f"No title found before line {index + 1}")


def _next_values(lines: list[str], index: int, count: int) -> tuple[list[str], int]:
    """Return the next ``count`` non-blank lines after ``index`` and the index of the last one."""
    values: list[str] = []
    i = index
    while len(values) < count:
        i += 1
        if i >= len(lines):
            raise ValueError(f"Row starting at line {index + 1} is cut off")
        if lines[i]:
            values.append(lines[i])
    return values, i


def parse_product_research(text: str) -> list[SoldListing]:
    """Parse pasted Product Research results into one record per table row.

    Args:
        text: The pasted results table, as plain text.

    Returns:
        One ``SoldListing`` per row, in the order they appear.

    Raises:
        ValueError: If a row does not have the expected eight values.
    """
    lines = [line.strip() for line in text.splitlines()]
    rows: list[SoldListing] = []
    row_start = 0
    for i, line in enumerate(lines):
        if line != "Edit":
            continue
        title_index = _previous_nonblank(lines, i, row_start)
        removed = REMOVED_MARKER in lines[row_start:title_index]
        values, last = _next_values(lines, i, VALUES_PER_ROW)
        try:
            rows.append(
                SoldListing(
                    title=lines[title_index],
                    removed=removed,
                    price=parse_money(values[0]),
                    listing_format=values[1],
                    shipping=parse_money(values[2]),
                    free_shipping_pct=parse_free_shipping_pct(values[3]),
                    ebay_shipping=values[3] == EBAY_SHIPPING,
                    total_sold=int(values[4]),
                    item_sales=parse_money(values[5]),
                    bids=parse_bids(values[6]),
                    date_sold=parse_date(values[7]),
                )
            )
        except ValueError as err:
            raise ValueError(f"Row titled {lines[title_index]!r}: {err}") from err
        row_start = last + 1
    return rows


def parse_filename(path: Path) -> tuple[str, date, date]:
    """Read the search slug and date range from a file name.

    Returns:
        ``(search, window_start, window_end)``.
    """
    match = _FILENAME.match(path.stem)
    if match is None:
        raise ValueError(
            f"{path.name}: expected '{{search}}_{{YYYY-MM-DD}}_{{YYYY-MM-DD}}.txt'"
        )
    start = date.fromisoformat(match.group("start"))
    end = date.fromisoformat(match.group("end"))
    return match.group("search"), start, end


def check_rows(rows: list[SoldListing], window_start: date, window_end: date) -> list[str]:
    """List any rows that break what a single-sale auction row should look like.

    Checks that each auction row records exactly one sale, that its item
    sales equal its price, and that every sale date falls inside the
    search's date range.

    Returns:
        One message per problem; an empty list means every row passed.
    """
    problems = []
    for row in rows:
        if not window_start <= row.date_sold <= window_end:
            problems.append(f"{row.title!r}: sold {row.date_sold}, outside the search range")
        if row.listing_format == "Auction":
            if row.total_sold != 1:
                problems.append(f"{row.title!r}: auction with total sold {row.total_sold}")
            if abs(row.item_sales - row.price) > 0.005:
                problems.append(f"{row.title!r}: item sales differ from price")
    return problems


def parse_file(path: Path) -> list[dict]:
    """Parse one pasted file and attach its search name and date range.

    Raises:
        ValueError: If the file name or any row is malformed, or a row fails
            ``check_rows``.
    """
    search, start, end = parse_filename(path)
    rows = parse_product_research(path.read_text(encoding="utf-8"))
    problems = check_rows(rows, start, end)
    if problems:
        raise ValueError(f"{path.name}:\n  " + "\n  ".join(problems))
    return [
        {"source_file": path.name, "search": search, "window_start": start,
         "window_end": end, **asdict(row)}
        for row in rows
    ]


def write_csv(records: list[dict], path: Path) -> None:
    """Write parsed records to a CSV file, creating its folder if needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)


def main(raw_dir: Path = Path("data/raw/ebay"),
         out_path: Path = Path("data/interim/ebay_product_research.csv")) -> None:
    """Parse every pasted file in ``raw_dir`` and write them to one CSV."""
    records: list[dict] = []
    for path in sorted(raw_dir.glob("*.txt")):
        file_records = parse_file(path)
        print(f"{path.name}: {len(file_records)} rows")
        records.extend(file_records)
    if not records:
        print(f"No .txt files found in {raw_dir}")
        return
    write_csv(records, out_path)
    print(f"Wrote {len(records)} rows to {out_path}")


if __name__ == "__main__":
    main()

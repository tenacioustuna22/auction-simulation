"""Download daily TCGplayer market prices for the study's cards from TCGCSV.

TCGCSV (https://tcgcsv.com) saves a full copy of TCGplayer's prices once a day
and keeps every day in an archive:

    https://tcgcsv.com/archive/tcgplayer/prices-{YYYY-MM-DD}.ppmd.7z

Each archive is a 7-Zip file of about 3–4 MB holding one JSON price file per
set, at ``{YYYY-MM-DD}/{category}/{group}/prices``. Pokémon is category 3.

For each day, this script downloads the archive, reads the price files for the
sets our cards come from, keeps only our cards' rows, and saves them as one
small JSON file per day in ``data/raw/tcgcsv/card_prices/``. Days already
saved are skipped, so an interrupted run resumes where it stopped. Archives
are deleted after reading unless ``keep_archives`` is set. Finally all days
are combined into ``data/interim/tcgplayer_prices.parquet``.

Run as a script (takes about an hour for the full range; TCGCSV rate-limits fast requests):

    python -m ebay_study.tcgplayer_prices
"""

import json
import tempfile
import time
import urllib.error
import urllib.request
from collections.abc import Callable, Iterable
from datetime import date, timedelta
from pathlib import Path

import pandas as pd
import py7zr

from ebay_study.cards import POKEMON_CATEGORY, Card, included_cards

ARCHIVE_URL = "https://tcgcsv.com/archive/tcgplayer/prices-{day}.ppmd.7z"
USER_AGENT = "auction-research-script/0.1"
PRICE_FIELDS = ("marketPrice", "lowPrice", "midPrice", "highPrice", "directLowPrice")

START = date(2025, 2, 1)
END = date(2026, 12, 16)
ARCHIVE_DIR = Path("data/raw/tcgcsv/archive")
CACHE_DIR = Path("data/raw/tcgcsv/card_prices")
OUT_PATH = Path("data/interim/tcgplayer_prices.parquet")


def daterange(start: date, end: date) -> list[date]:
    """Every day from ``start`` to ``end``, inclusive."""
    return [start + timedelta(days=i) for i in range((end - start).days + 1)]


def archive_url(day: date) -> str:
    """The TCGCSV archive URL for one day."""
    return ARCHIVE_URL.format(day=day.isoformat())


def retry_wait(err: urllib.error.HTTPError, attempt: int) -> float:
    """Seconds to wait before retrying a rate-limited or failed request.

    Uses the server's Retry-After header when it gives one in seconds;
    otherwise waits 30, 60, 120, ... seconds, capped at 10 minutes.
    """
    header = err.headers.get("Retry-After") if err.headers else None
    if header and header.strip().isdigit():
        return float(header.strip())
    return min(30.0 * 2 ** attempt, 600.0)


def download_archive(day: date, dest_dir: Path, timeout: float = 60.0, max_attempts: int = 6,
                     sleep: Callable[[float], None] = time.sleep) -> Path | None:
    """Download one day's archive into ``dest_dir``.

    Rate limiting (HTTP 429) and server errors (5xx) are retried after a wait
    (see ``retry_wait``), up to ``max_attempts`` tries in all.

    Returns:
        The saved path, or None if TCGCSV has no archive for that day (HTTP 404).
        A file already on disk is reused without downloading again.
    """
    dest_dir.mkdir(parents=True, exist_ok=True)
    path = dest_dir / f"prices-{day.isoformat()}.ppmd.7z"
    if path.exists() and path.stat().st_size > 0:
        return path
    request = urllib.request.Request(archive_url(day), headers={"User-Agent": USER_AGENT})
    for attempt in range(max_attempts):
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                data = response.read()
            break
        except urllib.error.HTTPError as err:
            if err.code == 404:
                return None
            if (err.code == 429 or err.code >= 500) and attempt < max_attempts - 1:
                wait = retry_wait(err, attempt)
                print(f"{day}: HTTP {err.code}, waiting {wait:.0f}s before retrying", flush=True)
                sleep(wait)
                continue
            raise
    tmp = path.with_suffix(".part")
    tmp.write_bytes(data)
    tmp.replace(path)
    return path


def extract_card_prices(archive: Path, day: date, cards: Iterable[Card]) -> list[dict]:
    """Read our cards' price rows from one day's archive.

    Only the price files for the cards' sets are unpacked, into a temporary
    folder that is deleted afterwards.

    Returns:
        One record per (card, price sub-type) found, with the day, the card's
        slug and product ID, the sub-type (e.g. "Holofoil"), and the price
        fields. Cards missing from that day's file are simply absent.
    """
    by_product = {card.product_id: card for card in cards}
    groups = sorted({card.group_id for card in by_product.values()})
    targets = [f"{day.isoformat()}/{POKEMON_CATEGORY}/{group}/prices" for group in groups]
    records = []
    with tempfile.TemporaryDirectory() as tmp:
        with py7zr.SevenZipFile(archive) as z:
            present = set(z.getnames())
            wanted = [t for t in targets if t in present]
            if wanted:
                z.extract(path=tmp, targets=wanted)
        for target in wanted:
            rows = json.loads(Path(tmp, target).read_text(encoding="utf-8"))["results"]
            for row in rows:
                card = by_product.get(row.get("productId"))
                if card is None:
                    continue
                records.append({
                    "date": day.isoformat(),
                    "slug": card.slug,
                    "product_id": card.product_id,
                    "sub_type": row.get("subTypeName"),
                    **{field: row.get(field) for field in PRICE_FIELDS},
                })
    return records


def collect_day(day: date, cards: list[Card], cache_dir: Path, archive_dir: Path,
                download: Callable[[date, Path], Path | None] = download_archive,
                keep_archives: bool = False) -> bool:
    """Download, read and cache one day, unless it is already cached.

    The cache file records ``{"missing": true}`` when TCGCSV has no archive for
    that day, so missing days are not requested again.

    Returns:
        True if the day was fetched now, False if it was already cached.
    """
    cache_dir.mkdir(parents=True, exist_ok=True)
    cache = cache_dir / f"{day.isoformat()}.json"
    if cache.exists():
        return False
    archive = download(day, archive_dir)
    if archive is None:
        payload: dict = {"missing": True, "records": []}
    else:
        payload = {"missing": False, "records": extract_card_prices(archive, day, cards)}
        if not keep_archives:
            archive.unlink()
    cache.write_text(json.dumps(payload), encoding="utf-8")
    return True


def load_cache(cache_dir: Path) -> tuple[pd.DataFrame, list[str]]:
    """Combine every cached day into one table.

    Returns:
        ``(prices, missing_days)``: one row per card, sub-type and day, and the
        list of days TCGCSV had no archive for.
    """
    records, missing = [], []
    for path in sorted(cache_dir.glob("*.json")):
        payload = json.loads(path.read_text(encoding="utf-8"))
        if payload["missing"]:
            missing.append(path.stem)
        records.extend(payload["records"])
    prices = pd.DataFrame.from_records(records, columns=["date", "slug", "product_id", "sub_type", *PRICE_FIELDS])
    prices["date"] = pd.to_datetime(prices["date"])
    return prices.sort_values(["slug", "sub_type", "date"]).reset_index(drop=True), missing


def main(start: date = START, end: date = END, pause: float = 3.0, keep_archives: bool = False) -> None:
    """Collect every day from ``start`` to ``end`` and write the combined table."""
    cards = included_cards()
    days = daterange(start, end)
    began = time.time()
    for i, day in enumerate(days, start=1):
        fetched = collect_day(day, cards, CACHE_DIR, ARCHIVE_DIR, keep_archives=keep_archives)
        if fetched:
            time.sleep(pause)
        if i % 25 == 0 or i == len(days):
            print(f"{i}/{len(days)} days done ({time.time() - began:.0f}s)", flush=True)
    prices, missing = load_cache(CACHE_DIR)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    prices.to_parquet(OUT_PATH, index=False)
    print(f"Wrote {len(prices)} rows for {prices['slug'].nunique()} cards to {OUT_PATH}")
    if missing:
        print(f"No archive for {len(missing)} days: {', '.join(missing)}")


if __name__ == "__main__":
    main()

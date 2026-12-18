"""Tests for the TCGplayer price download and the join to eBay sales."""

import json
from datetime import date

import numpy as np
import pandas as pd
import py7zr
import pytest

from ebay_study.cards import CARDS_BY_SLUG
from ebay_study.panel import attach_market_price, period_of
from ebay_study.tcgplayer_prices import archive_url, collect_day, daterange, extract_card_prices, load_cache

CHARIZARD = CARDS_BY_SLUG["charizard-ex-151-199"]
LUGIA = CARDS_BY_SLUG["lugia-v-sit-186"]
DAY = date(2025, 3, 1)


def make_archive(path, day, files):
    """Write a small 7-Zip archive laid out like TCGCSV's: {day}/3/{group}/prices."""
    with py7zr.SevenZipFile(path, "w") as z:
        for group, rows in files.items():
            z.writestr(json.dumps({"results": rows}), f"{day.isoformat()}/3/{group}/prices")
    return path


def price_row(product_id, market, sub_type="Holofoil"):
    return {"productId": product_id, "subTypeName": sub_type, "marketPrice": market, "lowPrice": market * 0.9,
            "midPrice": market, "highPrice": market * 2, "directLowPrice": None}


def test_daterange_and_url():
    days = daterange(date(2025, 2, 27), date(2025, 3, 2))
    assert days == [date(2025, 2, 27), date(2025, 2, 28), date(2025, 3, 1), date(2025, 3, 2)]
    assert archive_url(DAY) == "https://tcgcsv.com/archive/tcgplayer/prices-2025-03-01.ppmd.7z"


def test_extract_keeps_only_our_cards(tmp_path):
    archive = make_archive(tmp_path / "a.7z", DAY, {
        CHARIZARD.group_id: [price_row(CHARIZARD.product_id, 250.0), price_row(999, 1.0)],
        LUGIA.group_id: [price_row(LUGIA.product_id, 300.0)],
        12345: [price_row(888, 5.0)],  # a set we don't use
    })
    records = extract_card_prices(archive, DAY, [CHARIZARD, LUGIA])
    assert {(r["slug"], r["marketPrice"]) for r in records} == {(CHARIZARD.slug, 250.0), (LUGIA.slug, 300.0)}
    assert all(r["date"] == "2025-03-01" for r in records)


def test_collect_day_caches_and_records_missing_days(tmp_path):
    archive_dir, cache_dir = tmp_path / "archive", tmp_path / "cache"
    archive_dir.mkdir()
    calls = []

    def fake_download(day, dest):
        calls.append(day)
        if day == date(2025, 3, 2):
            return None  # no archive that day
        return make_archive(dest / f"prices-{day}.ppmd.7z", day, {CHARIZARD.group_id: [price_row(CHARIZARD.product_id, 250.0)]})

    for day in (DAY, date(2025, 3, 2)):
        assert collect_day(day, [CHARIZARD], cache_dir, archive_dir, download=fake_download) is True
    assert collect_day(DAY, [CHARIZARD], cache_dir, archive_dir, download=fake_download) is False  # cached
    assert calls == [DAY, date(2025, 3, 2)]
    assert not any(archive_dir.iterdir())  # archives deleted after reading
    prices, missing = load_cache(cache_dir)
    assert missing == ["2025-03-02"]
    assert list(prices["marketPrice"]) == [250.0]


def test_download_retries_after_rate_limit(tmp_path, monkeypatch):
    import io
    import urllib.error
    from email.message import Message

    from ebay_study import tcgplayer_prices

    responses = []

    def fake_urlopen(request, timeout):
        responses.append(request.full_url)
        if len(responses) == 1:
            headers = Message()
            headers["Retry-After"] = "5"
            raise urllib.error.HTTPError(request.full_url, 429, "Too Many Requests", headers, io.BytesIO())
        return io.BytesIO(b"archive bytes")

    monkeypatch.setattr(tcgplayer_prices.urllib.request, "urlopen", fake_urlopen)
    waits = []
    path = tcgplayer_prices.download_archive(DAY, tmp_path, sleep=waits.append)
    assert waits == [5.0]  # honored the server's Retry-After
    assert len(responses) == 2
    assert path.read_bytes() == b"archive bytes"


def test_retry_wait_without_header_backs_off():
    import urllib.error

    from ebay_study.tcgplayer_prices import retry_wait

    err = urllib.error.HTTPError("u", 429, "Too Many Requests", None, None)
    assert [retry_wait(err, a) for a in range(6)] == [30.0, 60.0, 120.0, 240.0, 480.0, 600.0]


@pytest.mark.parametrize("day, expected", [
    (date(2025, 1, 31), None), (date(2025, 2, 1), "2025 before"), (date(2025, 8, 16), "2025 before"),
    (date(2025, 8, 17), "2025 after"), (date(2025, 12, 16), "2025 after"), (date(2025, 12, 17), None),
    (date(2026, 8, 17), "2026 after"), (date(2026, 12, 16), "2026 after"), (date(2027, 3, 1), None),
])
def test_period_of(day, expected):
    assert period_of(day) == expected


def test_attach_market_price_uses_latest_earlier_price():
    prices = pd.DataFrame({
        "slug": [CHARIZARD.slug] * 3 + [LUGIA.slug],
        "date": pd.to_datetime(["2025-03-01", "2025-03-03", "2025-03-20", "2025-03-01"]),
        "sub_type": ["Holofoil"] * 4,
        "marketPrice": [200.0, 250.0, 300.0, 100.0],
    })
    sales = pd.DataFrame({
        "slug": [CHARIZARD.slug, CHARIZARD.slug, CHARIZARD.slug, LUGIA.slug],
        "date_sold": pd.to_datetime(["2025-03-03", "2025-03-04", "2025-03-15", "2025-03-02"]),
        "price": [250.0, 125.0, 300.0, 100.0],
        "shipping": [0.0, 0.0, 0.0, 10.0],
    })
    out = attach_market_price(sales, prices, max_stale_days=7)
    assert list(out["slug"]) == list(sales["slug"])  # original order kept
    assert out["market_price"].tolist()[:2] == [250.0, 250.0]  # same day, then the day before
    assert np.isnan(out["market_price"].iloc[2])  # last price 12 days old: too stale
    assert out["market_price"].iloc[3] == 100.0  # each card uses its own prices
    assert out["log_ratio"].iloc[1] == pytest.approx(np.log(0.5))
    assert out["log_ratio_total"].iloc[3] == pytest.approx(np.log(1.1))

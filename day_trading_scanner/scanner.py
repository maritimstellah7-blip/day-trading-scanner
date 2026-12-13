from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

import pandas as pd
import yfinance as yf


@dataclass(frozen=True)
class ScanResult:
    symbol: str
    price: float
    change_pct: float
    relative_volume: float
    range_pct: float
    score: float


def fetch_bars(symbol: str, period: str = "5d", interval: str = "5m") -> pd.DataFrame:
    bars = yf.download(
        symbol,
        period=period,
        interval=interval,
        auto_adjust=True,
        progress=False,
        threads=False,
    )
    if bars.empty:
        raise ValueError(f"No market data returned for {symbol}")

    if isinstance(bars.columns, pd.MultiIndex):
        bars = bars.droplevel("Ticker", axis=1)

    return bars.dropna()


def calculate_score(bars: pd.DataFrame) -> dict[str, float]:
    if len(bars) < 2:
        raise ValueError("At least two bars are required")

    latest = bars.iloc[-1]
    previous = bars.iloc[-2]
    price = float(latest["Close"])
    change_pct = (price / float(previous["Close"]) - 1) * 100

    volume = bars["Volume"].dropna()
    relative_volume = (
        float(latest["Volume"]) / float(volume.iloc[:-1].mean())
        if len(volume) > 1 and float(volume.iloc[:-1].mean()) > 0
        else 0.0
    )

    range_pct = (
        (float(latest["High"]) - float(latest["Low"])) / price * 100
        if price > 0
        else 0.0
    )

    # Simple momentum/liquidity score. It is a filter, not a prediction or recommendation.
    score = abs(change_pct) * 2 + relative_volume * 10 - range_pct
    return {
        "price": price,
        "change_pct": change_pct,
        "relative_volume": relative_volume,
        "range_pct": range_pct,
        "score": score,
    }


def scan(symbols: Iterable[str]) -> list[ScanResult]:
    results: list[ScanResult] = []
    for raw_symbol in symbols:
        symbol = raw_symbol.strip().upper()
        if not symbol:
            continue
        try:
            metrics = calculate_score(fetch_bars(symbol))
            results.append(ScanResult(symbol=symbol, **metrics))
        except (ValueError, KeyError, TypeError) as error:
            print(f"{symbol}: skipped ({error})")
    return sorted(results, key=lambda result: result.score, reverse=True)

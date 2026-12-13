import pandas as pd
import pytest

from day_trading_scanner.scanner import calculate_score


def test_calculate_score():
    bars = pd.DataFrame(
        {
            "Close": [100.0, 101.0, 102.0],
            "High": [100.5, 101.5, 103.0],
            "Low": [99.5, 100.5, 101.0],
            "Volume": [1000.0, 1100.0, 2200.0],
        }
    )

    metrics = calculate_score(bars)

    assert metrics["price"] == 102.0
    assert metrics["change_pct"] == 100 * (102.0 / 101.0 - 1)
    assert metrics["relative_volume"] == pytest.approx(2200.0 / 1050.0)

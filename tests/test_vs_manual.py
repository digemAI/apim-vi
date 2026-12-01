"""Check strategies and metrics against hand-calculated results.

Prices (6 trading days, 3 months) and capital are chosen so every
number can be verified by hand.
"""
import pandas as pd
import pytest

from engine.buy_hold import simulate_buy_hold
from engine.dca import simulate_dca
from engine.lump_sum import simulate_lump_sum
from metrics.performance import max_drawdown, summarize, total_return

CAPITAL = 3_000.0


@pytest.fixture
def prices() -> pd.Series:
    dates = pd.to_datetime([
        "2024-01-02", "2024-01-16",
        "2024-02-01", "2024-02-15",
        "2024-03-01", "2024-03-15",
    ])
    return pd.Series([100, 110, 100, 120, 125, 150], index=dates, dtype=float)


def test_buy_hold_matches_manual(prices):
    # 3000 / 100 = 30 shares, held until the end
    result = simulate_buy_hold(prices, CAPITAL)
    assert result.tolist() == pytest.approx(
        [3000, 3300, 3000, 3600, 3750, 4500]
    )


def test_lump_sum_equals_buy_hold(prices):
    lump = simulate_lump_sum(prices, CAPITAL)
    hold = simulate_buy_hold(prices, CAPITAL)
    assert lump.tolist() == pytest.approx(hold.tolist())


def test_dca_matches_manual(prices):
    # Contribution of 1000 on Jan 2 (@100), Feb 1 (@100) and Mar 1 (@125)
    # Shares: 10 -> 20 -> 28. Cash: 2000 -> 1000 -> 0
    result = simulate_dca(prices, CAPITAL)
    assert result.tolist() == pytest.approx(
        [3000, 3100, 3000, 3400, 3500, 4200]
    )


def test_total_return_matches_manual(prices):
    # Buy & Hold: 4500 / 3000 - 1 = 0.5
    # DCA:        4200 / 3000 - 1 = 0.4
    assert total_return(simulate_buy_hold(prices, CAPITAL)) == pytest.approx(0.5)
    assert total_return(simulate_dca(prices, CAPITAL)) == pytest.approx(0.4)


def test_max_drawdown_matches_manual(prices):
    # Peak 3300 (Jan 16) -> trough 3000 (Feb 1): 3000 / 3300 - 1 = -1/11
    result = max_drawdown(simulate_buy_hold(prices, CAPITAL))
    assert result == pytest.approx(-1 / 11)


def test_summarize_keys(prices):
    summary = summarize(simulate_buy_hold(prices, CAPITAL))
    assert set(summary) == {"final_value", "total_return", "max_drawdown"}
    assert summary["final_value"] == pytest.approx(4500)


@pytest.mark.parametrize(
    "simulate", [simulate_buy_hold, simulate_dca, simulate_lump_sum]
)
def test_invalid_inputs_raise(simulate, prices):
    with pytest.raises(ValueError):
        simulate(pd.Series(dtype=float), CAPITAL)
    with pytest.raises(ValueError):
        simulate(prices, 0)
"""Lump sum strategy: invest all capital at once, as the DCA benchmark."""
import pandas as pd

from engine.buy_hold import simulate_buy_hold


def simulate_lump_sum(
    prices: pd.Series,
    initial_capital: float = 10_000.0,
) -> pd.Series:
    """Return the daily portfolio value of a lump sum strategy.

    Invests all capital on the first available day. It exists as a
    direct comparison against DCA, which spreads the same capital
    over time.

    Raises:
        ValueError: if prices is empty or capital is not positive.
    """
    portfolio_value = simulate_buy_hold(prices, initial_capital)
    portfolio_value.name = "lump_sum"
    return portfolio_value
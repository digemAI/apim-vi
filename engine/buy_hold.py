"""Buy & Hold strategy: invest everything on day one and never sell."""
import pandas as pd


def simulate_buy_hold(
    prices: pd.Series,
    initial_capital: float = 10_000.0,
) -> pd.Series:
    """Return the daily portfolio value of a Buy & Hold strategy.

    All capital is invested at the first available price.
    Fractional shares are allowed.

    Raises:
        ValueError: if prices is empty or capital is not positive.
    """
    if prices.empty:
        raise ValueError("prices is empty")
    if initial_capital <= 0:
        raise ValueError("initial_capital must be positive")

    shares = initial_capital / prices.iloc[0]
    portfolio_value = shares * prices
    portfolio_value.name = "buy_hold"
    return portfolio_value
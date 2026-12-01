"""Dollar-Cost Averaging (DCA) strategy: invest a fixed amount every month."""
import pandas as pd


def simulate_dca(
    prices: pd.Series,
    initial_capital: float = 10_000.0,
) -> pd.Series:
    """Return the daily portfolio value of a monthly DCA strategy.

    The capital is split into equal contributions, one on the first
    trading day of each month. Cash not yet invested earns 0%.
    Fractional shares are allowed.

    Raises:
        ValueError: if prices is empty or capital is not positive.
    """
    if prices.empty:
        raise ValueError("prices is empty")
    if initial_capital <= 0:
        raise ValueError("initial_capital must be positive")

    # True on the first trading day of each month
    is_buy_day = pd.Series(
        ~prices.index.to_period("M").duplicated(), index=prices.index
    )
    contribution = initial_capital / is_buy_day.sum()

    bought_shares = pd.Series(0.0, index=prices.index)
    bought_shares.loc[is_buy_day] = contribution / prices.loc[is_buy_day]

    shares = bought_shares.cumsum()
    cash = initial_capital - contribution * is_buy_day.cumsum()

    portfolio_value = shares * prices + cash
    portfolio_value.name = "dca"
    return portfolio_value
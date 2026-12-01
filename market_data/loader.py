"""Historical price loader for the simulator."""
import pandas as pd
import yfinance as yf

DEFAULT_START = "2000-01-01"
DEFAULT_END = "2025-12-31"


def load_prices(
    ticker: str,
    start: str = DEFAULT_START,
    end: str = DEFAULT_END,
) -> pd.Series:
    """Return the daily adjusted close price series for a ticker.

    Raises:
        ValueError: if no data is available for the ticker and date range.
    """
    df = yf.download(
        ticker, start=start, end=end, auto_adjust=True, progress=False
    )
    if df.empty:
        raise ValueError(f"No data for {ticker} between {start} and {end}")

    prices = df["Close"]
    # Recent yfinance versions return a MultiIndex DataFrame
    if isinstance(prices, pd.DataFrame):
        prices = prices.iloc[:, 0]

    prices = prices.dropna()
    prices.name = ticker
    return prices
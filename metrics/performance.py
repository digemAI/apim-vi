"""Performance metrics for a daily portfolio value series."""
import pandas as pd


def total_return(portfolio_value: pd.Series) -> float:
    """Return the total return as a fraction (0.25 means +25%)."""
    _validate(portfolio_value)
    return portfolio_value.iloc[-1] / portfolio_value.iloc[0] - 1


def drawdown_curve(portfolio_value: pd.Series) -> pd.Series:
    """Return the daily drawdown from the running peak (0 or negative)."""
    _validate(portfolio_value)
    running_peak = portfolio_value.cummax()
    return portfolio_value / running_peak - 1


def max_drawdown(portfolio_value: pd.Series) -> float:
    """Return the maximum drawdown as a negative fraction (-0.34 is -34%)."""
    return drawdown_curve(portfolio_value).min()


def summarize(portfolio_value: pd.Series) -> dict[str, float]:
    """Return the final value, total return and maximum drawdown."""
    return {
        "final_value": portfolio_value.iloc[-1],
        "total_return": total_return(portfolio_value),
        "max_drawdown": max_drawdown(portfolio_value),
    }


def _validate(portfolio_value: pd.Series) -> None:
    if portfolio_value.empty:
        raise ValueError("portfolio_value is empty")
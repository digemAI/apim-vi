"""Streamlit app: simulate an investment strategy and understand the result."""
from datetime import date

import streamlit as st

from data.loader import load_prices
from engine.buy_hold import simulate_buy_hold
from engine.dca import simulate_dca
from engine.lump_sum import simulate_lump_sum
from metrics.performance import drawdown_curve, summarize

STRATEGIES = {
    "Buy & Hold": simulate_buy_hold,
    "DCA (monthly)": simulate_dca,
    "Lump sum": simulate_lump_sum,
}

DESCRIPTIONS = {
    "Buy & Hold": "Invest everything on the first day and never sell.",
    "DCA (monthly)": "Invest the same amount on the first trading day of each month.",
    "Lump sum": "Invest everything on the first day. Same result as Buy & Hold, "
    "shown here as the direct comparison against DCA.",
}

MIN_DATE = date(2000, 1, 1)
MAX_DATE = date(2025, 12, 31)


@st.cache_data(show_spinner="Downloading prices...")
def get_prices(ticker: str, start: str, end: str):
    return load_prices(ticker, start, end)


st.set_page_config(page_title="Apim", page_icon="📈")
st.title("Apim")
st.caption(
    "Educational simulation with historical data. "
    "Not financial advice. No real money involved."
)

with st.sidebar:
    st.header("Setup")
    ticker = st.text_input("Ticker", value="SPY").strip().upper()
    strategy_name = st.selectbox("Strategy", list(STRATEGIES))
    st.caption(DESCRIPTIONS[strategy_name])
    date_range = st.date_input(
        "Date range",
        value=(MIN_DATE, MAX_DATE),
        min_value=MIN_DATE,
        max_value=MAX_DATE,
    )
    capital = st.number_input(
        "Initial capital ($)", min_value=100.0, value=10_000.0, step=500.0
    )
    run = st.button("Simulate", type="primary")

if run:
    if len(date_range) != 2:
        st.warning("Please select both a start and an end date.")
        st.stop()

    start, end = (d.isoformat() for d in date_range)

    try:
        prices = get_prices(ticker, start, end)
        portfolio_value = STRATEGIES[strategy_name](prices, capital)
    except ValueError as error:
        st.error(str(error))
        st.stop()

    summary = summarize(portfolio_value)

    col1, col2, col3 = st.columns(3)
    col1.metric("Final value", f"${summary['final_value']:,.2f}")
    col2.metric("Total return", f"{summary['total_return']:+.1%}")
    col3.metric("Max drawdown", f"{summary['max_drawdown']:.1%}")

    st.subheader("Portfolio value")
    st.line_chart(portfolio_value)

    st.subheader("Drop from the previous peak")
    st.area_chart(drawdown_curve(portfolio_value) * 100)
else:
    st.info("Choose a strategy and a date range, then press **Simulate**.")
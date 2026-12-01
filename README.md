## What it does today

**v1: Base simulator.** Pick a strategy and a date range, and see what
would have happened with historical data (2000–2025).

- **Strategies:** Buy & Hold, monthly DCA, and lump sum (as a direct
  comparison against DCA).
- **Results:** final value, total return, maximum drawdown, and the
  portfolio and drawdown curves.
- **Verified:** all strategies and metrics are tested against
  hand-calculated results.

Educational simulation only. No real money and no financial advice.

**Run it:**

    pip install -r requirements.txt
    streamlit run app.py
# GPT Trader

A terminal trading simulator that replays about one year of real Apple (AAPL) closing prices, one trading day at a time. Each day GPT suggests a trade, and you decide whether to follow it.

```text
=============== DAY 251 of 501 ==================
Your Wallet: $10000.0 | Shares Owned: 0 shares
Your Average Cost: $0
---------------------------------------------
5-Day Average: $... | 20-Day Average: $...
[AI Suggests] buy 10 shares — ...
What would you like to do? Press 'Enter' to accept the AI suggestion.
```

*Layout of one turn. The prices and the suggestion depend on the day you run it.*

## How it works

1. **Data:** `yfinance` downloads two years of AAPL prices. Rows without a closing price are skipped. The first year only feeds the moving averages, and the game covers roughly the last 250 trading days.
2. **Dashboard:** each turn shows cash, shares, average cost, the last five closes, and the 5-day and 20-day averages.
3. **Suggestion:** the program sends the same numbers to an OpenAI model and asks for JSON with `action`, `shares` and `reason`. The prompt gives the largest number of shares you can afford or sell.
4. **Your decision:** press Enter to accept, or choose buy, sell or hold yourself. `Portfolio` refuses any order that your cash or shares cannot cover, including one suggested by the model.
5. **Result:** at the end, the remaining shares are valued at the last closing price and you see your profit or loss.

## Run it

You need Python 3.10 or later and your own OpenAI API key. Each simulated day makes one API call.

```bash
pip install -r requirements.txt
export OPENAI_API_KEY="your-key"      # PowerShell: $env:OPENAI_API_KEY="your-key"
python trader.py
```

Set `OPENAI_MODEL` to use a different model. Run the tests with `python -m unittest`.

## Files

| File | Purpose |
|---|---|
| `trader.py` | Price data, daily dashboard, GPT suggestion and game loop |
| `portfolio.py` | Cash, shares, average cost and order checks |
| `test_portfolio.py` | Tests for `portfolio.py` |

## Limits

- One stock, closing prices only, with no fees or slippage.
- The suggestions have not been backtested. This is a learning project, not investment advice.

## Background

I started this as a self-chosen extension while taking CS106A at Stanford in summer 2026. It grew from a five-day game with random prices to real market data, then a `Portfolio` class, then GPT suggestions. The first GPT version used a client provided by the course. This version uses the official OpenAI SDK.

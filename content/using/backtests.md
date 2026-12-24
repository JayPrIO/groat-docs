---
title: Backtests
code: BT
description: Test three Bitcoin strategies with QuantConnect's LEAN engine, running on your Mac.
weight: 10
---
{{< shot name="backtests" alt="A finished backtest study comparing a strategy with holding Bitcoin, over two years and on six unseen months." >}}

LEAN is the open source engine behind QuantConnect. Groat includes it, so there is nothing to install and no account.

## The three strategies

| Strategy | Buys | Sells | Settings tried |
|---|---|---|--:|
| Average cross | A fast average crosses above a slow one | It crosses back | 48 |
| Breakout | A close above the highest price of recent hours | A close below the recent low | 36 |
| Dip recovery | RSI climbs back above a low level | RSI reaches a high level | 36 |

All use hourly BTC/USDT candles from OKX, start with $10,000, risk 1% of the account on each trade, pay 0.1% per order and use a trailing stop. They only buy; they never bet on a fall.

## Run a study

Pick a strategy and click **Run the study**. It takes a minute or two, plus a two-year download the first time. The study:

1. runs the usual setting over the whole two years
2. runs every setting on all but the last six months
3. takes the best of those, by Sharpe ratio, and runs it on the six months it has not seen

**Step 3 is the one that counts.** With dozens of settings, one will look good by luck. If the best one fails on unseen months, that is the honest answer. Compare it with the grey line, which is simply holding Bitcoin.

## Limits

A backtest assumes your orders fill at the prices in the data. It ignores slippage, exchange outages and tax. Two years of one coin is a small sample.

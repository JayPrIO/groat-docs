---
title: Order flow
code: FLOW
description: Bitcoin's order book, large orders, funding rates and liquidations.
weight: 5
---
{{< shot name="flow" alt="The Order flow page: a candle chart over a heatmap of waiting orders, with tables of walls, funding and liquidations." >}}

## The heatmap

Behind the candles, colour shows orders waiting at each price: teal for buyers, purple for sellers. Brighter means bigger. The order book is Kraken's, grouped into $50 steps.

**The app records this itself,** once every 10 seconds while it is open. It starts empty on a new Mac, and there is a gap whenever the app was closed. The last 14 days are kept.

Labelled lines mark a past day's high, low or busiest price that Bitcoin has not touched since.

## Walls

A wall is the largest group of waiting orders on each side, at least 0.15% away from the price. You get an alert when one that stood for three minutes or more is:

- **Pulled:** cancelled before the price reached it. It fell below 30% of its largest size while the price was still away.
- **Eaten:** the price traded through it.

Big orders are often placed and cancelled to mislead others, so a wall is not a promise.

## The one-hour view

{{< shot name="flow-hour" alt="The one-hour order flow view with a lower pane showing buying minus selling and open interest compared with normal." >}}

The lower pane compares each hour with the 48 hours before it:

- **Bars:** buying minus selling, as a multiple of what is normal.
- **Dots:** the change in open interest, which is the total value of open futures positions.

An hour is unusual when a value is at least 3.25 times normal. A mark such as **2/3** means that buying or selling was unusual, along with one of the other two (open interest and volume). **3/3** means all of them. These numbers are for the OKX perpetual future.

## Funding and open interest

Funding is a regular payment between traders who are long and short on futures. When it is positive, longs pay shorts. Exchanges use different intervals, so every rate is converted to 8 hours. Sources are OKX, Gate, Deribit, Kraken Futures and Hyperliquid.

## Liquidations

A liquidation is a futures position that an exchange closed by force because the trader ran out of margin. The list combines OKX, Gate, Deribit and Kraken Futures. You get an alert when more than $5 million on one side goes in a minute.

The list covers what these exchanges reported while the app was open, plus a short stretch before that. Binance and Bybit are not included. Treat the 24-hour totals as a minimum.

> [!NOTE]
> **Estimated liquidation levels** are a guess, not exchange data. They assume each new position is half long and half short, spread evenly over 10x, 25x, 50x and 100x leverage. Nobody outside the exchanges knows the real figures.

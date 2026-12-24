---
title: How fresh the data is
linkTitle: Freshness
description: How often each part refreshes, and how late prices can be before they reach you.
weight: 2
---
Two things decide how current a number is: how often Groat asks, and how late the source itself is.

## How often the app asks

| Data | Refreshed |
|---|---|
| BTC order book and trades | Live |
| Crypto prices | Every 5 seconds |
| Liquidations | Every 6 seconds |
| Paper bot prices | Every 15 seconds |
| Stocks, indices, currencies, goods | Every 30 seconds |
| Funding, signals | Every 30 seconds |
| BTC chart on Markets | Every 45 seconds |
| Hourly buying, selling and open interest | Every minute |
| News | Every 2 minutes |
| BTC forecast | About every 10 minutes |
| Strategy lab | Every hour |
| Screener | Every 15 minutes while New York trades, otherwise twice a day |
| Scanner | Twice each weekday, before the open and after the close |
| Research | About once a day |
| Signal and bot track records | Once a week |

## How late the source is

- **Crypto** is live.
- **US stocks from Yahoo** can be up to 15 minutes late. With a free [Finnhub key](/data/keys), your watchlist becomes real time.
- **Foreign indices and futures** can also be late. How much depends on the exchange.
- **The US 10-year yield** from FRED is an official daily figure, so it is a day or more old. Without that key, the app shows Yahoo's market price.

Check the **Time** column in a price table to see how old a price is.

## Closed candles

Signals, patterns and rankings ignore the candle that is still forming, because its values keep changing. A signal can therefore come up to one candle after the move that caused it, but it does not vanish later.

## When a source fails

The page's red bar shows a warning and the last good numbers stay on screen. The app keeps trying. See [Fix a problem](/help/troubleshooting).

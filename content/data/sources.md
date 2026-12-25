---
title: Where the data comes from
linkTitle: Sources
description: Every source the app contacts, and what it is used for.
weight: 1
---
## Prices and companies

| Source | Used for |
|---|---|
| Yahoo Finance | Stock, index, currency and commodity prices, candles, four years of financials, some headlines. For widgets also company descriptions, analyst ratings, earnings, dividends, options, holders, fund holdings and similar companies |
| SEC EDGAR | Ten years of annual figures and the latest filings. Only if you [add a contact](/data/keys) |
| Finnhub | Real-time US stock prices. Only with your key |
| FRED | The official US 10-year yield. Only with your key |
| US Treasury | The yield curve |
| Nasdaq | The earnings calendar and new listings |
| Forex Factory | The economic calendar |

## Crypto

| Source | Used for |
|---|---|
| Kraken | Live prices for four coins, the BTC order book and trades, BTC candles on Markets and Order flow, and order books and trades of other coins for widgets |
| OKX | Candles for signals, the paper bot and backtests, hourly buying and selling, open interest |
| OKX, Gate, Deribit, Kraken Futures | Funding, open interest and liquidations |
| Hyperliquid | Funding and open interest |

These are the exchanges' public feeds. They need no account.

## News

CNBC, MarketWatch, BBC Business, Cointelegraph, Investing.com and Yahoo Finance. The app reads their public feeds and shows the headline, the source and a link.

## Built into the app

| Data | Origin |
|---|---|
| About 4,700 US stocks with sectors | FinanceDatabase, an open source list |
| S&P 500 members | A fixed list from when the app was built |
| Forecast and scanner models | See [Models](/methods/models) |
| Country shapes for the map | Natural Earth, a free map dataset |

Built-in lists change only when you update the app.

## Yahoo Finance is unofficial

> [!NOTE]
> Yahoo does not offer these feeds as a public service. They can change or stop without notice, and they are meant for personal use. Groat is a personal tool, not a product to build a business on.

Several free sources refuse programs they do not recognise, so the app identifies itself to them as a normal web browser. It does not add anything about you.

## Why prices differ from other apps

- **Different exchanges.** Bitcoin on Kraken and on OKX can differ by a few dollars. One is priced in dollars and the other in USDT.
- **Adjusted prices.** Charts are adjusted for splits and dividends.
- **Another starting point.** Crypto changes here count from 00:00 GMT, while many apps use the last 24 hours.
- **Delays.** See the [next page](/data/freshness).

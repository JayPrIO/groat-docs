---
title: Charts
code: GP
description: Two years of daily candles for any ticker, with averages and headlines.
weight: 4
---
{{< shot name="chart" alt="A two-year daily candle chart of Nvidia with its 50-day and 200-day averages and a list of headlines." >}}

Press `⌘K` and type a ticker, such as `TSLA GP`.

## What it shows

- **Candles:** one per trading day, adjusted for splits and dividends.
- **Gold line:** the average of the last 50 closes.
- **Blue line:** the average of the last 200 closes.
- **Dashed gold lines:** your waiting [price alerts](/using/alerts#price-alerts) for this ticker.
- **Headlines:** recent stories about that ticker from Yahoo Finance.

Choose 3 months, 6 months, 1 year or 2 years at the top right. Drag to move, pinch to zoom, and double-click to reset.

Because old prices are adjusted for dividends, they can be lower than the price people paid at the time.

## Rebuilt days

Yahoo sometimes leaves out a recent day. When that happens, Groat rebuilds the candle from hourly prices and names the date under the chart. The latest day gets its official close. An older rebuilt close can differ slightly from the official one.

## Go further

**Alert** sets a price alert. **Financials** opens the company in [Research](/using/research). **Report** opens or writes its [AI report](/using/reports).

For shorter or longer periods, a line in place of candles, volume, RSI or MACD, use the price chart [widget](/using/widgets) on a dashboard. It covers one day to all time.

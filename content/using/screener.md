---
title: Screener
code: EQS
description: A map of the S&P 500, and filters over about 4,700 US stocks.
weight: 11
---
{{< shot name="screener" alt="A map of S&P 500 companies, sized by market value and coloured by today's change." >}}

## The map

Each box is a company. Size is its market value and colour is today's change, with the strongest colours at 3% or more. Point at a box for details and click it for the chart.

## Filters

Choose **Screener** at the top left. Fill in only the limits you need:

| Filter | Example |
|---|---|
| Market cap, $B | from `10` finds companies worth over $10 billion |
| P/E | to `20` |
| Change today, % | from `3` finds stocks up 3% or more |
| Above 50-day or 200-day average, % | from `0` finds stocks above their average |
| From 52-week high, % | from `-5` finds stocks within 5% of their high |
| RSI 14 | to `30` finds weak momentum |
| Relative volume | from `2` finds twice the usual trading |

You can also choose a sector or limit it to the S&P 500. A stock with no value for a filter is left out. RSI is only available for S&P 500 stocks, because it comes from the scanner's prices.

## Save a screen

Name it and click **Save**. After each refresh you get an alert when a stock enters or leaves it.

Prices refresh every 15 minutes while New York is open, and twice a day otherwise. The list of companies and sectors is built into the app, so a company that listed very recently may be missing.

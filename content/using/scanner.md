---
title: Scanner
code: SCAN
description: A daily machine-learning ranking of the S&P 500, with the ten highest and ten lowest.
weight: 8
---
{{< shot name="scanner" alt="The Scanner page with a top ten long list, a top ten short list and charts of the model's record." >}}

> [!WARNING]
> This ranking has no usable edge. On 996 days the model had never seen, January 2023 to December 2026, the lists made 3.8% a year before costs and **lost 27.2% a year** after costs of 0.1% per trade. The average S&P 500 stock made 20.1%.

Use it as a way to find stocks to look at, and to see what a realistic test of a stock-picking model looks like.

## Reading the lists

**Top 10 long** are the stocks the model expects to do best at the next close compared with the others. **Top 10 short** are the ones it expects to do worst. Under each name are the three measurements that pushed it there most, and whether each was high or low for that day. Click a row for the chart.

## When it runs

On weekdays the list is made after 09:00 in New York, and again after 16:25 with that day's closing prices. The app must be open. Each run downloads prices for about 500 stocks. **Refresh** runs it at any time.

## How past lists did

Each list is scored after the next trading day: bought at the close it was made on and sold at the next. **Gap** is the longs minus the shorts. **Right** counts how many of the 20 picks beat, or for shorts trailed, the average.

The model was trained once, on 2015 to 2021, and does not learn inside the app. [More on the method](/methods/models#the-stock-scanner).

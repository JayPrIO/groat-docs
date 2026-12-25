---
title: A quick tour
linkTitle: Quick tour
description: What you see first, how to get around, and what runs in the background.
weight: 2
---
## The welcome screen

The first launch shows two short steps. The first explains the basics. The second lets you [choose an AI model](/start/ai-model), which you can skip: only stock reports use it. You can bring this screen back from **Help > Welcome to Groat**.

## The window

{{< shot name="dashboard" alt="The Groat window with the sidebar on the left, the command line at the top and the dashboard open." >}}

- **Top bar:** the command line, three live prices (S&P 500, Nasdaq 100 and Bitcoin) and the time in GMT.
- **Sidebar:** every tool, grouped. Press `⌃⌘S` to shrink it to icons.
- **Red bar:** the name of the page. If a data source has a problem, a warning shows at its right end. Hover over it for details.

All times in the app are GMT unless a page says otherwise.

## Your dashboard

The first page is a [dashboard](/using/dashboard) of widgets. Click a row in its watchlist, and the chart, quote and news change to that ticker. Drag a widget by its title to move it, and drag an edge to resize it. **Add widget** shows everything there is.

## Two ways to move

Click a page in the sidebar, or press `⌘K` and type. `NVDA GP` opens a chart of Nvidia, `NVDA OMON` its options, and `FLOW` the order flow page. The full list is on [Commands and shortcuts](/start/commands).

Most rows can be clicked. On the dashboard, a row changes the ticker. On other pages, a price or a stock opens its chart. A headline opens in your browser, and an alert opens the page it came from.

## What runs while the app is open

Some parts only work while Groat is running:

- the [paper bot](/using/paper-bot) and its trades
- [alerts](/using/alerts), including the price alerts you set
- the recorded [order book heatmap](/using/order-flow)

With **Show Bitcoin in the menu bar** switched on, which is the default, closing the window leaves the app running. Quit it from the menu bar or with `⌘Q`.

Groat does not stop your Mac from going to sleep. While it sleeps, nothing is recorded, traded or checked, and there will be a gap.

## Set it up in five minutes

1. Put your own tickers in the dashboard's watchlist: point at it, click the sliders, and add or remove them.
2. Put the stocks you want on the Markets page in **Settings > Watchlists**.
3. Set a [price alert](/using/alerts#price-alerts), and allow notifications when macOS asks.
4. Optionally add free [data keys](/data/keys) for real-time stock prices or ten years of company filings.

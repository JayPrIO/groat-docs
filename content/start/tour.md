---
title: A quick tour
linkTitle: Quick tour
description: What you see first, how to get around, and what runs in the background.
weight: 2
---
## The welcome screen

The first launch shows two short steps. The first explains the basics. The second lets you [choose an AI model](/start/ai-model), which you can skip: only stock reports use it. You can bring this screen back from **Help > Welcome to Groat**.

## The window

{{< shot name="markets" alt="The Groat window with the sidebar on the left, the command line at the top and the Markets page open." >}}

- **Top bar:** the command line, three live prices (S&P 500, Nasdaq 100 and Bitcoin) and the time in GMT.
- **Sidebar:** every tool, grouped. Press `⌃⌘S` to shrink it to icons.
- **Red bar:** the name of the page. If a data source has a problem, a warning shows at its right end. Hover over it for details.

All times in the app are GMT unless a page says otherwise.

## Two ways to move

Click a page in the sidebar, or press `⌘K` and type. `NVDA GP` opens a chart of Nvidia, `NVDA FA` its financials, and `FLOW` the order flow page. The full list is on [Commands and shortcuts](/start/commands).

Most rows can be clicked. A price or a stock in the screener opens its chart, a headline opens in your browser, and an alert opens the page it came from.

## What runs while the app is open

Some parts only work while Groat is running:

- the [paper bot](/using/paper-bot) and its trades
- [alerts](/using/alerts)
- the recorded [order book heatmap](/using/order-flow)

With **Show Bitcoin in the menu bar** switched on, which is the default, closing the window leaves the app running. Quit it from the menu bar or with `⌘Q`.

Groat does not stop your Mac from going to sleep. While it sleeps, nothing is recorded or traded, and there will be a gap.

## Set it up in five minutes

1. Put your own stocks in **Settings > Watchlists**.
2. Turn on notifications if you want alerts while you use other apps.
3. Optionally add free [data keys](/data/keys) for real-time stock prices or ten years of company filings.

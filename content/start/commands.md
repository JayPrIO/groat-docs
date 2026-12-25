---
title: Commands and shortcuts
linkTitle: Commands
description: Press ⌘K, type a ticker and a code, then press Return.
weight: 3
---
## A ticker and a code

| Type | What happens |
|---|---|
| `NVDA` | On the dashboard, the gold widgets show Nvidia. Anywhere else, its chart opens |
| `NVDA GP` | A two-year chart opens |
| `NVDA FA` | The company's financials open |
| `NVDA RPT` | The AI report opens. If there is none yet, one is written, provided you have [chosen a model](/start/ai-model) |
| `NVDA ALRT 130` | A [price alert](/using/alerts#price-alerts) is set |

`FA` and `RPT` work for US companies. `GP` works for anything Yahoo Finance has prices for.

## Look up one thing

Any [widget](/using/widgets) can fill the page without being on your dashboard. These follow a ticker:

| Type | Opens | Type | Opens |
|---|---|---|---|
| `NVDA DES` | Description | `NVDA OMON` | Options chain |
| `NVDA CN` | News | `NVDA HDS` | Holders and insiders |
| `NVDA ERN` | Earnings | `NVDA RV` | Peers |
| `NVDA ANR` | Analyst ratings | `NVDA TECH` | Technicals |
| `KO DVD` | Dividends | `SPY ETF` | What a fund owns |

Others stand alone, such as `ECO` for the economic calendar, `YCRV` for the yield curve or `WEI` for world indices. Press `Esc` to go back.

## Page codes

| Code | Page | Code | Page |
|---|---|---|---|
| `HOME` | [Dashboard](/using/dashboard) | `FA` | [Research](/using/research) |
| `MKT` | [Markets](/using/markets) | `EQS` | [Screener](/using/screener) |
| `FLOW` | [Order flow](/using/order-flow) | `BT` | [Backtests](/using/backtests) |
| `SIG` | [Signals](/using/signals) | `RPT` | [Reports](/using/reports) |
| `BOT` | [Paper bot](/using/paper-bot) | `ALRT` | [Alerts](/using/alerts) |
| `SCAN` | [Scanner](/using/scanner) | `SET` | [Settings](/using/settings) |
| `LAB` | [Strategy lab](/using/strategy-lab) | | |

Page names work too, such as `SCREENER`. As you type, suggestions appear under the command line, including widgets, and companies by name.

`FA`, `RPT` and `EQS` are also US tickers. Typed alone they open the page. For the stock, add a code: `RPT GP`.

## Writing tickers

- **US stocks:** the usual ticker. Share classes use a hyphen: `BRK-B`.
- **Built-in names:** `SPX`, `NDX`, `INDU`, `VIX`, `BTCUSD`, `ETHUSD`, `GC1` (gold), `CL1` (oil), `DXY`, `EURUSD` and the others on the Markets page. `BTC`, `ETH`, `SOL` and `XRP` work as well.
- **Everything else:** Yahoo Finance's own symbol. For example `VOD.L` for London, `7203.T` for Tokyo, or `DOGE-USD` for a coin.

## Shortcuts

| Keys | Action |
|---|---|
| `⌘K` | Go to the command line |
| `Esc` | Leave the command line, or a widget that fills the page |
| `⌘1` to `⌘9` | Dashboard, Markets, Charts, Order flow, Signals, Paper bot, Scanner, Strategy lab, Research |
| `⌃⌘S` | Show or shrink the sidebar |
| `⌘,` | Settings |

## On a chart

| Do this | To |
|---|---|
| Drag, or swipe sideways | Move through time |
| Pinch, or hold `⌘` and scroll | Zoom |
| Double-click | Reset the view |
| Point at a candle | Read its prices |

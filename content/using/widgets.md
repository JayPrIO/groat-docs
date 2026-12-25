---
title: Widgets
description: All 47 widgets, their codes, and which tickers they work for.
weight: 2
---
{{< shot name="gallery" alt="The widget gallery, with a search box and widgets grouped by what they show." >}}

You add these to a [dashboard](/using/dashboard). You can also type a code in the command line. For a widget that follows a ticker, put the ticker first, such as `KO DVD`.

## One ticker

These follow the ticker of their colour.

| Widget | Code | Shows | Works for |
|---|---|---|---|
| Quote | `QUOT` | Price, day and year range, volume and key numbers | Anything |
| Price chart | `GP`* | One day to all time, as candles or a line, with averages and volume, RSI or MACD | Anything |
| Description | `DES` | What it is, its industry, size and valuation | Anything |
| News | `CN` | Headlines for the ticker, or for a whole market | Anything |
| Financials | `FA`* | Four years of sales, margins, profit and cash | Companies |
| Earnings | `ERN` | The next report, and the last four against expectations | Companies |
| Analyst ratings | `ANR` | Buy, hold and sell counts, price targets and recent changes | Companies |
| Dividends | `DVD` | Yield, dates and ten years of payments | Stocks and funds |
| Options chain | `OMON` | Calls and puts for every expiry date | US stocks, funds and some indices |
| Holders | `HDS` | The biggest institutions, and what insiders bought and sold | Companies |
| Fund holdings | `ETF` | What a fund owns, its sectors and its yearly fee | Funds |
| Peers | `RV` | Similar companies side by side | Companies |
| Technicals | `TECH` | Common indicators in plain words | Anything |
| Seasonality | `SEAG` | The change in every month of the last ten years | Anything |
| Volatility | `HVG` | How much the price has been moving, over one and three months | Anything |
| Risk | `RISK` | Beta, biggest fall, and best and worst days in a year | Anything |
| Order book | `MBD` | Buy and sell orders waiting on Kraken | Coins |
| Trades | `QR` | The latest trades on Kraken | Coins |

> [!NOTE]
> Technicals and Seasonality describe the past. Groat has not tested them as trading signals.

## Lists and markets

| Widget | Code | Shows |
|---|---|---|
| Watchlist | `WLST` | Your own list. Edit it in the widget's settings |
| Compare | `CMPR` | Up to eight tickers on one chart, all starting from zero |
| Correlation | `CORR` | How closely up to ten tickers moved together over a year |
| Movers | `MOST` | Today's biggest gains, falls and unusual volumes. Leaves out companies under $2 billion unless you change that |
| Sectors | `SECT` | The 11 parts of the US market, measured by their sector funds |
| Market map | `IMAP` | The S&P 500 by size and today's change |
| World map | `WMAP` | Each country's main index |
| World indices | `WEI` | Eleven, from the S&P 500 to the KOSPI |
| Currencies | `FXC` | Eight major currencies against each other |
| Yield curve | `YCRV` | US Treasury rates now, a month ago and a year ago |
| Commodities | `GLCO` | Energy, metals and crops |
| Crypto | `CRYP` | Ten large coins |

## Calendars

| Widget | Code | Shows |
|---|---|---|
| Economic calendar | `ECO` | This week's releases, with what was expected and the figure before |
| Earnings calendar | `EVTS` | Companies reporting over the next five trading days |
| New listings | `IPO` | Companies going public this month |

## Bitcoin

| Widget | Code | Shows |
|---|---|---|
| Bitcoin forecast | `FCST` | The last day and 100 [simulated paths](/methods/models#the-bitcoin-forecast) |
| Order book heatmap | `FLOW`* | Where large orders have been waiting |
| Funding | `FUND` | Funding rates and open interest on five exchanges |
| Liquidations | `LIQ` | Positions closed by force |
| Signals | `SIG`* | Three indicators, a score, and how often it was right |
| Paper bot | `BOT`* | The bot's pretend account |

## Yours

| Widget | Code | Shows |
|---|---|---|
| Portfolio | `PRTU` | What you own and how it is doing |
| Price alerts | `ALRT`* | Your [price alerts](/using/alerts#price-alerts) and how far away they are |
| Alert log | `LOG` | Everything the app has flagged |
| AI reports | `RPT`* | Your reports and their ratings |
| Scanner | `SCAN`* | The daily ranking of the S&P 500 |
| Notes | `NOTE` | Your own text |
| Market hours | `TIME` | Local time in six cities, and which markets are open. It does not know public holidays |
| Converter | `FXCA` | Between currencies, Bitcoin, Ethereum and gold |

\* This code opens the full page instead of the widget.

## The portfolio

Click **Add**, choose what you own, and type how many you have and the average price you paid, in the currency it trades in. Click a row later to change or delete it.

- Everything is converted to US dollars and added up.
- What you paid is converted at today's exchange rate, so gains and losses from currencies are not included. Dividends and fees are not either.
- It stays on your Mac. Groat has no link to your broker or your wallet, and sends the amounts to nobody.

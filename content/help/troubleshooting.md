---
title: Fix a problem
linkTitle: Troubleshooting
description: The usual causes and what to do about each.
weight: 1
---
## The app will not open

**“Groat” cannot be opened because Apple cannot check it.** This is expected the first time. Follow [the first launch](/start/install#the-first-launch).

**You can’t use this version of the application with this version of macOS.** You need macOS 15 or later.

**Not supported on this Mac.** Groat needs Apple Silicon. Intel Macs cannot run it.

## A feed has a problem

The warning in the red bar names the source. Hover over it to see all of them.

1. Wait a minute. The app retries on its own, and most problems pass.
2. Check your internet connection. A VPN, a firewall or an ad blocker can also block a source.
3. Some exchanges are not available in every country, so their numbers may stay empty where you are. The rest of the app still works.

**Yahoo did not accept the connection.** Yahoo limits how often it can be asked. Quit the app, wait 15 minutes and open it again.

**No prices were found for a ticker.** Check the spelling against [how to write tickers](/start/commands#writing-tickers).

**The economic calendar's source is busy.** It limits how often it can be read. Groat tries again by itself, waiting longer each time.

**Finnhub or FRED: check the key.** Paste the key again, without spaces before or after it.

## A price alert did not go off

Work through these in order:

1. Was Groat running and your Mac awake?
2. Was the market open? Prices before the open and after the close do not count.
3. Did it go off already? Look for it under **Everything flagged** on the [Alerts](/using/alerts) page. An alert works once, unless you ticked **Keep watching after it goes off**.
4. Did you see nothing while you used another app? Check **System Settings > Notifications > Groat**.
5. Was the move very short, or is the stock price up to 15 minutes late? See [When an alert cannot go off](/using/alerts#when-an-alert-cannot-go-off).

## Something is empty

| What | Why |
|---|---|
| Order book heatmap | It is recorded while the app is open. Give it a few minutes |
| Liquidations | None were reported recently |
| How past lists did | A scanner list is scored after the next trading day |
| Paper bot trades | It is waiting for a sharp dip, which can take weeks |
| A widget | It says why. Often the ticker has none, such as dividends for a company that pays none |
| Earnings calendar | No large company reports in the next five trading days. Its settings can include smaller ones |
| RSI in the screener | It covers S&P 500 stocks only, after the scanner has run |

## The dashboard

**A widget cannot be moved or resized.** The layout is locked. Click the lock at the top right.

**I removed something by accident.** Click the undo arrow at the top right. It works until you quit.

**My dashboards are gone.** If their file could not be read, Groat starts a new one and keeps the old one as `dashboards-unreadable.json` in the [data folder](/data/privacy#where-data-is-kept). [Report it](https://github.com/JayPrIO/groat-app/issues) if this happens.

## AI reports

**The report stops with a message about checking its own work, or too few sentences.** The model was not careful enough, so nothing was saved. Try again, or choose a stronger model.

**It is very slow, or the Mac becomes slow.** The model is too large for your memory. Choose a smaller one, and close other large apps while it writes.

**The model download stopped.** Click **Download** again. It continues from where it was.

**The cloud test fails.** Check the key, that the model name is exactly as the service writes it, and that your account has credit.

## Still stuck

[Open an issue on GitHub](https://github.com/JayPrIO/groat-app/issues) with the version from **Settings > About**, your macOS version, and what you did. Leave out API keys.

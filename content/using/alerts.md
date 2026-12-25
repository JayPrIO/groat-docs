---
title: Alerts
code: ALRT
description: Price alerts you set yourself, and everything else the app flags.
weight: 14
---
{{< shot name="alerts" alt="The Alerts page with three price alerts on the left and a list of everything flagged on the right." >}}

## Price alerts

Groat can tell you when a price rises or falls to a level you choose, or moves by a percentage in one day.

You can set one in several places:

- **On a widget:** point at it and click the bell.
- **On the Charts page:** click **Alert**.
- **On this page:** click **New alert**.
- **In the command line:** type it, as below.

| Type | Tells you when Nvidia |
|---|---|
| `NVDA ALRT 130` | reaches 130, from whichever side it is on now |
| `NVDA ALRT >130` | is at 130 or higher |
| `NVDA ALRT <130` | is at 130 or lower |
| `NVDA ALRT +5%` | is up 5% today |
| `NVDA ALRT -5%` | is down 5% today |

`NVDA ALRT` without a price opens the form, where you can also add a note.

Waiting alerts appear as dashed lines on charts. When one goes off, you see it in the corner of the window, or as a macOS notification if you are using another app. macOS asks for permission when you set your first alert.

An alert goes off once. Tick **Keep watching after it goes off** to use it again: it stays quiet until the price has moved half a percent away, or half a percentage point for daily moves, and then waits for the next time.

> [!WARNING]
> Do not rely on an alert to protect money. It is a reminder, not an order at an exchange, and it can come late or not at all.

### When an alert cannot go off

- **Groat is not running, or your Mac is asleep.** Nothing is checked. Closing the window is fine if Bitcoin is shown in the menu bar.
- **The market is closed.** Only fresh prices count, so a stock alert waits until trading starts again. Prices before the open and after the close are ignored.
- **The price touched the level only briefly.** Groat checks stocks every 30 seconds and the four main coins every 5 seconds. It can miss a spike in between.
- **The source is late.** US stock prices can be up to 15 minutes old. A free [Finnhub key](/data/keys) makes those on your Settings watchlist real time.

## What else is flagged

These appear by themselves:

| From | When |
|---|---|
| Order flow | A wall is pulled or eaten, an hour of unusual buying or selling, or over $5 million liquidated on one side in a minute |
| Signals | All three indicators agree, or the score reaches 3 |
| Paper bot | It buys or sells, and a summary each evening after 20:00 in New York |
| Strategy lab | A new pattern on the latest closed candle |
| Screener | A stock enters or leaves a saved screen |
| Reports | A report is ready |

Each one shows in the corner of the window for a few seconds and stays in the list. A number in the sidebar shows how many are new. Click one to open the page it came from. **Clear** empties the list, but keeps your price alerts.

To get macOS notifications for these as well, tick **Notify me in the background**. If you refused permission earlier, change it in **System Settings > Notifications**.

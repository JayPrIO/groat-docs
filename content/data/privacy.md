---
title: Privacy and storage
linkTitle: Privacy
description: No account, no analytics and no server of ours. What is saved, where, and what leaves your Mac.
weight: 3
---
## What leaves your Mac

Groat contains no analytics, tracking or crash reporting, and it does not check for updates. It does send requests to the [data sources](/data/sources), as any app that shows live prices must. That means:

| Who | Learns |
|---|---|
| Every source you use | Your internet address and what you asked for. Yahoo, for example, sees the tickers on your lists, in your portfolio and in your price alerts, but not the amounts or levels |
| sec.gov | The contact you typed, if you added one |
| Finnhub, FRED | Your key, if you added one |
| Your cloud AI service | The report's facts, headlines and debate, if you chose a cloud model |
| Ollama's model library | Which model you downloaded |

With a local AI model, reports are written entirely on your Mac.

## Where keys are kept

API keys are stored in the macOS Keychain, never in a file. They can be read only on this Mac, while it is unlocked. The app does not write keys to its logs or error messages.

> [!NOTE]
> Groat never asks for exchange keys. It cannot trade or withdraw, so it has no use for them. If something claiming to be Groat asks for one, it is not genuine.

## Where data is kept

Everything else is in one folder, apart from the window's size and the converter's last amount, which macOS keeps with its own app preferences:

```
~/Library/Application Support/Groat
```

| Item | Contains |
|---|---|
| `settings.json` | Your options, watchlists and SEC contact |
| `dashboards.json` | Your dashboards, including the text in notes |
| `portfolio.json` | What you typed into the portfolio widget |
| `price-alerts.json` | Your price alerts |
| `groat.sqlite` | Everything flagged, the recorded order book (14 days) and liquidations (30 days) |
| `bot.json` | The paper bot's account |
| `models` | Downloaded AI models. By far the largest |
| `reports`, `research`, `backtests`, `lab` | Saved results |
| `candles`, `lean` | Downloaded price history |

Open it from **Settings > Show data folder**. Quit the app before you copy or change anything in it.

## Delete it

**Settings > Delete all data** removes the folder, those preferences and your saved keys. To remove the app as well, see [Uninstall](/help/uninstall).

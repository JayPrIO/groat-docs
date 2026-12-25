---
title: Optional data keys
linkTitle: Data keys
description: Three free extras. The app works without any of them.
weight: 4
---
Add these under **Settings > Data keys**.

## Finnhub: real-time US stocks

Without a key, US stock prices from Yahoo can be up to 15 minutes late. With one, the stocks on your list in **Settings > Watchlists** are real time, also on your dashboard and for price alerts.

1. Create a free account at [finnhub.io](https://finnhub.io) and copy the API key.
2. Paste it next to **Finnhub** and click **Save**.

The heading of **Your stocks** on the Markets page then says *Finnhub*. The free plan is for personal use and covers US stocks. Indices and other prices still come from Yahoo.

## FRED: the official 10-year yield

FRED is the data service of the Federal Reserve Bank of St. Louis. Its figure is official but published daily, so it is steadier and older than a live market price.

1. Create a free account at [fred.stlouisfed.org](https://fred.stlouisfed.org) and request an API key.
2. Paste it next to **FRED** and click **Save**.

If you prefer a price that moves during the day, leave this empty.

## SEC contact: ten years of filings

This is not a key. The SEC asks every program to say who is using it, so it can get in touch if there is a problem. Type a name and an email address, like this:

```
Your Name you@example.com
```

It is sent only to sec.gov, with each request. [Research](/using/research) and [Reports](/using/reports) then use figures from the companies' own filings, going back up to ten years.

## Remove a key

Click **Remove** next to it. To remove the SEC contact, empty the field.

---
title: Paper bot
code: BOT
description: A dip-buying bot that trades $5,000 of pretend money, with an honest two-year test beside it.
weight: 5
---
{{< shot name="bot" alt="The Paper bot page with its pretend account, open positions and a two-year test." >}}

The bot has no exchange account and no keys, and the app contains no code to place a real order. It uses live OKX prices for BTC, ETH and SOL.

## The rules

| | |
|---|---|
| Buys | When an hourly candle closes back above its 20-hour average, within a day of RSI being under 30 |
| Adds | Up to three more buys, each 2% lower and 1.5 times bigger than the last |
| Takes profit | 3% above its average cost, after fees |
| Stops | 20% below the first buy |
| Fee | 0.1% on every order |

Money is split evenly between the three coins, and each has one position at most. The rules are fixed. The page is there to show how this popular kind of bot behaves.

## Why the test matters

A bot like this wins most of its trades and can still lose money: many 3% gains, then a few 20% losses. The **2-year test** replays the same rules on past candles and compares the result with simply holding the three coins. It is refreshed weekly, or when you click **Run again**.

## Controls

- **Pause buying** stops new positions. Open ones are still managed.
- **Start over** resets the account to $5,000 and clears its history.

The bot checks prices every 15 seconds, only while the app is open. If a stop price is passed while your Mac is asleep, it sells at the price it sees when it wakes. It ignores buy signals more than two hours old.

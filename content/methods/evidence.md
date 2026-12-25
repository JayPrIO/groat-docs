---
title: Does any of this make money?
linkTitle: The evidence
description: Mostly not. Here is what was tested, how, and how to read a result without fooling yourself.
weight: 1
---
Many trading tools show their signals and leave out the record. Groat shows both. **Most of the signals in this app have no proven edge.**

## The stock scanner

Tested on 996 trading days from January 2023 to December 2026, which the model did not see in training:

| | Return per year | Largest fall |
|---|--:|--:|
| Longs and shorts, before costs | +3.8% | −16.5% |
| Longs and shorts, after 0.1% per trade | **−27.2%** | −73.5% |
| Longs only, after costs | −7.0% | −34.5% |
| The average S&P 500 stock | +20.1% | −17.7% |

There is a faint signal, but the list changes so much each day that costs swallow it. The test uses today's S&P 500 members, which leaves out companies that did badly and dropped out. That makes every line look better than it was.

## The other tools

These are tested on your own Mac with current data, so the numbers change. See them on each page:

- **[Signals](/using/signals):** how often each one was right over two years.
- **[Paper bot](/using/paper-bot):** two years of its rules against holding the same coins.
- **[Strategy lab](/using/strategy-lab):** breakouts on five years of any symbol.
- **[Backtests](/using/backtests):** three strategies in a professional engine.

The [Bitcoin forecast](/methods/models#the-bitcoin-forecast) and the ratings in [reports](/using/reports) have no measured record in the app. Neither do the Technicals and Seasonality [widgets](/using/widgets), which only describe the past. Treat them all as untested.

## How to read a test

**Was it judged on data it had not seen?** Try enough settings and one will look brilliant by chance. The only fair result comes from a period that played no part in choosing the setting. The app labels these *unseen*.

**Does it beat doing nothing?** A strategy that made 40% while holding made 80% was a bad strategy. The app always shows holding next to it.

**Are costs included?** Fees turn many small gains into a loss, as the scanner shows.

**How many trades?** Ten lucky trades prove nothing. Several hundred begin to mean something.

**How bad was the worst fall?** You would have had to sit through it.

> [!NOTE]
> Nothing in Groat or in these docs is financial advice.

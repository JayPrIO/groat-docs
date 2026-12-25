---
title: Signals
code: SIG
description: Three Bitcoin indicators and a score, shown next to how often they have been right.
weight: 6
---
{{< shot name="signals" alt="The Signals page with a verdict, a volume hologram, a liquidity map, a trend band and a table of hit rates." >}}

> [!WARNING]
> These signals are close to a coin flip. The page tests them on two years of hourly candles and shows the result, before fees. Read **How often these were right** before anything else.

All signals use closed candles of BTC/USDT on OKX. A signal never changes after its candle closes.

## Do all three agree?

| Indicator | Candles | What it looks at |
|---|---|---|
| Waves | 1 hour | A band that trails the price. It changes side when a candle closes through it |
| Liquidity | 5 minutes | A quick move past an old high or low that then closes back inside. It counts for two hours |
| Hologram | 1 day | Whether the last two swing highs and lows are both rising or both falling |

The verdict shows a side only when all three match. You get an alert when they do.

## The panels

- **Hologram:** eight overlapping volume profiles, each covering 24 days, over the last 80 days. Wider means more was traded at that price.
- **Liquidity map:** bright lines are highs and lows that have not been touched since. Grey ones have.
- **Waves:** the trailing band with three targets, at 2, 4 and 6 times the usual hourly range. The band itself is the stop.
- **Signal log:** every recent signal with its entry, stop and result.

## The score

Each hour gets a score from 0 to 3. It gets one point each for:

1. the trend, from a second trailing band
2. a *squeeze release* in the trend's direction: the price breaking out after a quiet spell
3. an *RSI divergence* on the same side: the price making a new high or low that momentum does not confirm

The last two count for 12 hours. You get an alert when the score reaches 3.

## How often these were right

*Right* means the price moved by its usual hourly range in the signal's direction before it moved that far against it, within 12 hours. If both happened in the same hour, it counts as wrong. 50% is a coin flip, and fees would lower every result.

The table is worked out on your Mac and refreshed weekly.

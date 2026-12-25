---
title: Strategy lab
code: LAB
description: Automatic trendlines and chart patterns, and a breakout test that is judged on data it has not seen.
weight: 9
---
{{< shot name="lab" alt="The Strategy lab with a chart and trendlines, a list of pattern signals and a strategy test below." >}}

It follows up to ten symbols, set in **Settings > Watchlists**. Crypto is written like `BTC-USD`. Each is scanned hourly on daily and hourly candles.

## Trendlines and patterns

The gold line joins the last two swing highs (resistance) and the blue line the last two swing lows (support). The app also flags:

| Signal | Meaning |
|---|---|
| Line broken | A close clearly beyond a trendline |
| Double top or bottom | Two similar highs or lows, then a close through the level between them |
| Higher lows into flat top | Buyers stepping up under a price that keeps holding |
| Inside bar at a level | A candle within the range of the one before, next to an old high or low |

Click a signal to see the candles that formed it. **Away** is the distance from the price to the signal's level, measured in ATR, which is the usual range of a candle. A swing high or low is only known five candles later, so signals never appear with hindsight.

## The strategy test

It asks: would buying breakouts have worked on this symbol? The strategy buys the day after a close above the highest high of the last *N* days, then sells at a stop or a target. The app tries 240 combinations on five years of prices, with a 0.05% fee on each side.

**Look at the unseen record.** For each six-month period, the app picks the best setting from the three years before it, then trades those six months with it. That is what you could really have done. The best five-year result is also shown, but nobody could have known in advance to choose that setting.

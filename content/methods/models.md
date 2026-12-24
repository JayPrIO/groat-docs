---
title: The models
linkTitle: Models
description: Three kinds of model run inside the app, all on your Mac unless you choose a cloud service.
weight: 2
---
## The Bitcoin forecast

The coloured paths on the Markets page come from **Kronos-small**, an open source model trained on price candles in the way a language model is trained on text. Groat runs it in Swift, on your Mac.

It reads the last 400 five-minute candles, about 33 hours. Then it draws 100 possible continuations of 44 candles each, or 3 hours 40 minutes.

- A wide fan means the model is unsure. A narrow one does not mean it is right.
- The *middle path* is simply the median end price of the 100.
- The model sees only price and volume. It knows nothing about news or the order book.

Its accuracy has not been measured in this app, so do not rely on it.

## The stock scanner

The scanner describes each S&P 500 stock with 158 measurements of its recent prices and volume, such as momentum, volatility and position within its range. The set is called **Alpha158** and comes from Microsoft's open source Qlib project.

A **LightGBM** model, which combines decision trees, turns them into one score. It was trained on 2015 to 2021 to predict how a stock does compared with the others over the next day. The three reasons shown for each pick are SHAP values, a standard way to split a prediction into the contribution of each input.

The model is small, with only six trees, and it [does not make money after costs](/methods/evidence).

## Report models

Reports use a general language model that you [choose](/start/ai-model). Language models write fluently even when they are wrong, so the app does not trust them with facts. It collects the numbers itself, and removes sentences whose numbers do not match. [Reports](/using/reports) describes each check.

The model gives its reason before its rating, because a model that names a rating first tends to defend it afterwards.

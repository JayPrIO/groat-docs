---
title: Questions and answers
linkTitle: Questions
description: Short answers to what people ask first.
weight: 2
---
### Is it really free?

Yes, for noncommercial use, which includes following your own investments. You only pay if you choose a cloud AI model, and then you pay that company.

### Is it open source?

Not quite. Anyone can read the code, but the licence does not allow changing it or sharing copies. You may make separate extensions for it. See [Credits and licences](/about/credits).

### Can it trade for me?

No. The app has no code to place an order and never asks for exchange keys. The paper bot uses pretend money.

### Is it connected with Bloomberg?

No. It borrows the look of a classic trading terminal and nothing else. It does not contain Bloomberg data.

### Can I use it at work, or sell something built on it?

Not without a separate licence from the copyright owner. You would also need licensed data: Yahoo Finance's feeds and others are for personal use under their own terms.

### Does it work on Intel Macs, Windows or iPhone?

No. It is a native app for Apple Silicon Macs.

### Do I need Ollama, Python or a QuantConnect account?

No. Everything is inside the app.

### Why is the app about 700 MB?

Most of that is the engine that runs AI models. The backtest engine and the forecast model take up most of the rest.

### Does it work without internet?

You can read saved reports, research and backtests, and write nothing new. Prices need a connection.

### How do I add a price alert?

Press `⌘K` and type something like `NVDA ALRT 130`, or click the bell on a widget. It works while Groat is running. See [Price alerts](/using/alerts#price-alerts).

### Can it follow my portfolio?

Yes, if you type it in. The [portfolio widget](/using/widgets#the-portfolio) keeps it on your Mac. Groat cannot connect to a broker or a wallet.

### What is missing compared with a professional terminal?

Anything that needs paid data or a network of its own: live order books for stocks, bond and credit prices, supply chains, live TV and chat. Stock prices can also be up to 15 minutes late.

### Can I change the paper bot's rules?

No. They are fixed, so its results can be compared with the two-year test.

### Who writes the reports?

An AI model that you choose. The app gathers the facts and removes sentences whose numbers do not match them. See [Reports](/using/reports).

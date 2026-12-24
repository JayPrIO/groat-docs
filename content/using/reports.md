---
title: Reports
code: RPT
description: AI-written stock reports in which the app checks every number against its source.
weight: 11
---
You need to [choose an AI model](/start/ai-model) first.

## Write one

Type up to five tickers on the Reports page, such as `NVDA AMD MSFT`, or use `NVDA RPT` in the command line. A report takes from 15 seconds to a few minutes, depending on the model and your Mac. You can keep using the app meanwhile.

## How a report is made

1. **Facts.** The app collects numbered facts: financials, price, valuation, analyst estimates and recent headlines.
2. **Analysts.** The model reads them as a fundamentals analyst, a market analyst and a news analyst.
3. **Debate.** It argues for the company, then against it, then answers the strongest objections.
4. **Judge.** It gives a rating with its reason, from Buy to Sell.
5. **Page.** It writes the business, the bull case, the bear case, and what would change the view.
6. **Checks.** The app removes sentences that fail.

## What the checks do

Every sentence in the four main sections must name the facts it rests on. The app removes a sentence when:

- it cites no source
- it contains a number that is not in its sources
- it says something rose when it fell, or the reverse
- it mixes up this year and next year in an analyst estimate

What is left is read a second time by the model, compared with its sources. To test that reading, the app hides one true and one false claim in every batch. If the model misjudges either, its answers are thrown away and it is asked again. If it keeps failing, no report is saved.

**Cut from the report** shows every sentence that was removed, and why.

## Read it critically

> [!WARNING]
> The rating is an AI model's opinion, not advice. It can change if you write the report again.

- The checks catch wrong numbers. They cannot tell whether the reasoning is good.
- The judge's reason and **The full debate** are not checked. Numbers there may be wrong.
- Reports do not cover revenue by segment or management's own forecasts.
- Headlines are used as they are, and some may be about another company.

Numbers in brackets lead to **Numbers and sources** on the right, with links to the originals.

## Ranking

With two or more reports, the model ranks the newest five by how well the bull case survives the bear's. It does this three times in different orders. If the three places differ a lot, the ranking means little.

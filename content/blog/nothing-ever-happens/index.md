+++
title = "Hacker News' best predictions for 2027"
date = "2026-12-31T12:48:00-06:00"
slug = "hacker-news-best-predictions-for-2027"
aliases = ["/blog/nothing-ever-happens/"]
draft = false
showFooter = true
+++

The annual [Hacker News thread for New Year predictions](https://news.ycombinator.com/item?id=50977627) happened recently. After reading it, I was left wondering if HN is any good at predicting the future.

To look into this, I scraped the annual threads from 2009 through 2025 and used DeepSeek V4.1 Flash to pull out 4,923 individual claims. Google’s Gemini Decision 2 could grade 3,619 of them. I plotted how often those predictions came true against the rank of the top-level comment they came from.

[![Hit rates rose from 38.6% in the bottom fifth of the thread to 43.5% in the top fifth.](rank-hits.png)](rank-hits.svg)

It looks like HN *might* have some predictive value!

(Is Gemini Decision 2 any good at knowing what actually happened? I checked it against [889 Metaculus questions](metaculus-check.csv). It got 814 outcomes right, compared with 694 for Jev 1.16.)

Next, I checked if HN was just predicting consensus. Here’s how it did after controlling for how widely each prediction was expected at the time.

[![After adjusting for Gemini’s consensus labels, the bottom fifth scored 40.4% and the top fifth 39.5%.](rank-controlled.png)](rank-controlled.svg)

It does look like HN was mostly predicting consensus. (The elephant in the room is that Gemini has to reconstruct what people believed at the time. On Metaculus, it tended to rate events that actually happened as more widely expected, so I’d consider this merely suggestive.)

## Filtering the 2027 thread

Since rank doesn’t tell us much, I thought I’d tag the predictions and see what else might tell us which ones would come true.

I then fit a regression on only non-consensus predictions. Here are the features that the model ended up with

[![Best predictors among non-consensus predictions. The 2009–25 model has six predictors. At consensus 3/5, predicting that an event won’t happen has a log-odds coefficient of +0.50 and multiple conditions have a coefficient of −0.64. Whiskers show 95% confidence intervals.](best-predictors.png)](best-predictors.svg)

Then, I ran the model on the 2027 thread, only on predictions tagged as non-consensus. Here were the best non-consensus predictions for 2027:

### 1. [RickS](https://news.ycombinator.com/user?id=RickS)

[“And we still don't get the Epstein files”](https://news.ycombinator.com/item?id=50979126)

### 2. [noovd](https://news.ycombinator.com/user?id=noovd)

[“80% Ukraine - Russia will (unfortunately) not be having an indefinite ceasefire.”](https://news.ycombinator.com/item?id=50994237)

### 3. [mmaksym](https://news.ycombinator.com/user?id=mmaksym)

[“AI models will be not far from current state. Mostly tuning but not a new breakout.”](https://news.ycombinator.com/item?id=50978715)

### 4. [AFF87](https://news.ycombinator.com/user?id=AFF87)

[“Openai does not IPO”](https://news.ycombinator.com/item?id=50977675)

### 5. [romellem](https://news.ycombinator.com/user?id=romellem)

[“There will be an event triggered by AI (cyber attack, misaligned agents, etc) that cause a mass casualty event. This will finally cause more serious discussion of regulation of the industry, but ultimately nothing will come of it.”](https://news.ycombinator.com/item?id=50981722)

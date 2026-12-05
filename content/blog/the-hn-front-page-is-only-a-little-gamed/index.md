+++
title = "The HN front page is not (mostly) not gamed"
date = "2026-12-05T09:00:00-06:00"
slug = "the-hn-front-page-is-only-a-little-gamed"
draft = true
showFooter = true
+++

This morning, [a story about paid X launches](https://news.ycombinator.com/item?id=50772169) hit the front page of HN. This made me wonder: how often are HN posts gamed to hit the front page?

Luckily, [someone has collected data](https://github.com/social-protocols/hacker-news-data) on the 1,500 newest HN submissions every minute for a period of just over four months, from November 23, 2021 to April 3, 2022. Here’s the first 12 hours of every submission I saw cross five points on day one, with the estimated median for all 111,394 eligible stories in orange.

[![First 12 hours of submission scores; estimated median of all stories in orange.](trajectories.webp)](trajectories.webp)

To get at whether there is gaming, first I cleaned the data of Launch HNs (because some are YC company launches) and stories promoted from the second chance pool. Then I normalized the data by each hour of a full week (because vote volumes vary a lot). Here’s the full week vote counts and normalization:

[![Smoothed early and later points per story across all 168 hours of the week.](weekly.webp)](weekly.webp)

[![Early and later points after normalization by submission hour.](normalized.webp)](normalized.webp)

Now, to look at gaming, I look at outliers that had fast votes before hitting the front page but slow votes after. (The assumption being that gamed stories will underperform.)

[![Early vote rarity versus later voting, with the fitted middle 80% of historical outcomes.](fitted.webp)](fitted.webp)

It does look like there’s some gaming! Normal mean reversion would expect 7 of 112 fast-starting front-page stories to finish in the bottom quarter for later votes (95% predictive range: 2 to 16), but we see 15.

Here’s a similar chart by ratio of early votes to late votes

[![Ratio of early votes to later votes for earlier and holdout bursts.](ratio.webp)](ratio.webp)

So in general we see perhaps 8 gamed stories hitting the front page in 1.3 months, or about 0.2 per day, if gaming explains all eight excess cases. This isn’t actually that bad given the incentives.

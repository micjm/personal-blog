+++
title = "The HN front page is (mostly) not gamed"
date = "2026-12-05T09:00:00-06:00"
slug = "the-hn-front-page-is-mostly-not-gamed"
draft = false
showFooter = true
+++

This morning, [a story about paid X launches](https://news.ycombinator.com/item?id=50772169) hit the front page of HN. This made me wonder: how often are HN posts gamed to hit the front page?

Luckily, the [Every Minute of Hacker News](https://github.com/social-protocols/hacker-news-data) project has collected data on HN submissions every minute for a period of just over four months, starting in Nov 2021!

Here’s the first 12 hours of every submission that cross five points from the data:

[![First 12 hours of submission scores, with the estimated all-story mean in purple and median in orange.](trajectories.webp)](trajectories.webp)

To get at whether there is gaming, first I cleaned the data of Launch HNs (because some are YC company launches) and stories promoted from the second chance pool. Then I normalized the data by each hour of a full week (because vote volumes vary a lot). Here’s the full week vote counts and normalization:

[![Smoothed early and later points per story across all 168 hours of the week.](weekly.webp)](weekly.webp)

[![Early and later points after normalization by submission hour.](normalized.webp)](normalized.webp)

## Outlier analysis

Now, to look at gaming, I look at outliers that had fast votes before hitting the front page but slow votes after. (The assumption being that gamed stories will underperform.)

[![Early vote rarity versus later voting, with the fitted middle 80% of historical outcomes.](fitted.webp)](fitted.webp)

It does look like there’s some gaming! Normal mean reversion would expect 7 of 112 fast-starting front-page stories to finish in the bottom quarter for later votes (95% confidence interval: 2 to 16), but we see 15.

Here’s a similar chart by ratio of early votes to late votes

[![Ratio of early votes to later votes for earlier and holdout bursts.](ratio.webp)](ratio.webp)

To get a sense of volume, I held out the last 40 days of data, and applied the above outlier detection.

[![Cumulative count of holdout outliers: 15 observed versus 7 expected, an excess of 8.](holdout.svg)](holdout.svg)

I see perhaps 8 gamed stories hitting the front page, or about 0.2 per day. Not bad! I can live with a gamed story on front page every 5 days.

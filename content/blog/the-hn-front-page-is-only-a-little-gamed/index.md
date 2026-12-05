+++
title = "The HN front page is only a little gamed"
date = "2026-12-05T09:00:00-06:00"
slug = "the-hn-front-page-is-only-a-little-gamed"
draft = true
showFooter = true
description = "I looked for Hacker News stories that took off before reaching the front page and then ran out of votes. How many more were there than chance would predict?"
+++

This morning, [a story about paying $100k for attention on X](https://news.ycombinator.com/item?id=50772169) hit the front page of HN. This made me wonder: how often are HN posts gamed to hit the front page?

Luckily, the [Every Minute of Hacker News project](https://github.com/social-protocols/hacker-news-data) took snapshots of the 1,500 newest stories about once a minute. I used just over four months of [their data](https://osf.io/bnysw/), from November 23, 2021 to April 3, 2022. Here’s the first day of every eligible submission I saw cross five points. That’s 24,135 stories. A line stops if the story drops out of the archive.

[![First-day score trajectories for 24,135 submissions observed above five points. Scores are on a log scale.](trajectories.webp)](trajectories.webp)

## What does a fast start look like?

First I removed Launch HNs and stories I could identify as promoted from the second-chance pool or invited to repost. A moderator putting a story back in front of readers is a perfectly good explanation for a strange vote trajectory. HN publishes [lists of these stories](https://news.ycombinator.com/lists), though some interventions are invisible from the outside.

Then there’s the clock. An extra point at 9 a.m. on Tuesday means something different from an extra point at 11 p.m. on Friday. Across all submissions, those two hours averaged 0.59 and 0.28 extra points in the first ten minutes. Here’s what a full week looks like. Each line follows the **time the story was submitted**, in Pacific time.

[![Four weekly lines showing mean points in the first ten minutes and after minute ten, for all submissions and for stories that reached page one.](weekly.webp)](weekly.webp)

One thing I didn’t expect: weekend submissions earned **21 later points on average**, versus **17** on weekdays. But once a story made the front page, weekdays won, **170 to 149**. A bigger share of weekend submissions made it onto the page in the first place.

I gave each of the week’s 168 hours its own baseline, smoothing with nearby hours so a single hit wouldn’t set the standard for Sunday at 3 a.m. To check it, I used the preceding six weeks to estimate each hour’s average and divided the observed points by that estimate. On this chart, **1× means stories earned as many points as expected for that hour**. The remaining wiggles show how much a new week can differ from the old ones.

[![Observed points divided by the average expected for the submission hour. A dashed line marks one times expected.](normalized.webp)](normalized.webp)

## Who starts fast and then runs out of votes?

My assumption is simple. If a handful of friends vote a story onto the front page, the much larger audience that sees it next might give it a cooler reception. The trick is that plenty of ordinary stories get lucky early, too. How much cooling off should I expect?

I flagged a story if it earned at least two extra points in its first ten minutes **before it touched the front page**, and that gain was in the rarest 1% of snapshots for its age and time of week. I could do this without knowing its final score. Of 34,454 submissions I could check, 550 triggered the flag and 133 subsequently made page one. I had enough follow-up to measure later voting for 112 of them.

For later votes I used the 90 minutes from minute 30 to minute 120 after the later of front-page entry and the ten-minute mark. I compared each story with 100 historical stories of the same type that had spent similar amounts of time at similar ranks. Getting five points near the bottom of page one is a different reception from getting five at number one.

[![Early vote rarity versus later vote percentile. The shaded band shows the middle 80% of earlier outcomes for comparable starts. Orange dots fall below it.](fitted.webp)](fitted.webp)

The place to look is the **upper left**. The higher a dot is, the rarer its early burst. The farther left it is, the weaker the later votes. The shaded band shows where the middle 80% of earlier stories with a similarly fast start ended up. Of the 101 holdout burst stories where I could fit that range, **18 fell below its lower edge**. A perfectly calibrated 10th-percentile cutoff would catch about 10.

For a simpler check on mean reversion, I went back to an earlier set of **112 front-page stories that also started with a burst**. Only **7** went on to finish in the bottom quarter for later votes. In the next 112, **15** did. That’s eight more than the historical rate would predict. With a reference sample this small, the 95% predictive range was **2 to 16**. Fifteen is interesting, but ordinary variation could still get us there.

## What if we just divide early points by late points?

Here’s the same idea without adjusting later votes for rank. Pick a ratio on the horizontal axis. At **1:2**, a story earned at least one early point for every two later points. At **1:1**, it earned as many points in its short early burst as it did in the entire 90-minute follow-up. The height of each line is the share of burst stories that cleared that bar.

[![Share of earlier and holdout burst stories above each early-to-late point ratio, from one early point per 50 late points to two early points per late point.](ratio.webp)](ratio.webp)

At **1:2**, the two groups tied exactly: **13 of 112** each. At **1:1**, it was **5** in the holdout versus **7** earlier. So the raw ratio gives me little reason to suspect an increase. The hint of gaming shows up when I ask how many votes a story earned *given how much exposure it got*.

My back-of-the-envelope answer is **eight excess cases in 40½ days**, or **about 0.2 a day**. If gaming explained the whole excess, that would be one extra front-page story every five days in this sample. The historical baseline could already contain gaming, and a coordinated push behind a genuinely good story could sail through this test. Given the incentives, I expected to see a lot more stories get onto the front page and then fall flat.

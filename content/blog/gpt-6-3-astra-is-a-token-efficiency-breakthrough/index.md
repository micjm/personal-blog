+++
title = "GPT 6.3 Astra is a breakthrough in terms of efficient high performance"
date = "2026-12-18T14:39:27-06:00"
slug = "gpt-6-3-astra-is-a-token-efficiency-breakthrough"
draft = false
showFooter = true
+++

I was wrong about GPT 6.3 Astra and Hacker News user [jtrn](https://news.ycombinator.com/item?id=50860859) won’t have to eat their hat.

When 6.3 Astra was released, I [confidently predicted](https://news.ycombinator.com/item?id=50860108) that it would underperform. My logic was based on [a previous analysis](/blog/openai-is-falling-behind/) that showed 6.2 Astra was underperforming due to low output tokens, and a finding that 6.3 was also not outputting a lot of tokens.

jtrn replied saying that actually Astra was great in their experience, and if it turned out to not be a top release, they’d eat their hat. To this, [I replied](https://news.ycombinator.com/item?id=50860924), well, in that case Astra 6.3 would be a breakthrough!

Well, now 6.3 Astra is on top of the [Agent Duel leaderboard](https://agentduel.com/leaderboard) AND outputting 0.43× as many tokens as its opponents. Breakthrough confirmed. Here is leaderboard Elo on the Y axis and tokens compared to opponents on the X axis:

[![Battle Elo vs. median output relative to the opponent. Astra moves from 0.51× to 0.43× while gaining 96 Elo.](output.png)](output.svg)

Even more striking is how few reasoning tokens Astra uses while winning battles. Here’s the same chart with the reasoning token ratio on the X axis:

[![Battle Elo vs. median reported reasoning tokens relative to the opponent. Astra moves from 0.29× to 0.07×.](reasoning.png)](reasoning.svg)

## So what changed?

It looks like 6.3 Astra got dramatically better at non-coding tasks and small tasks compared to 6.2, without regressing on tasks asking for building stuff or hard tasks. Here is the change in Elo for various categories between 6.2 and 6.3:

[![Change in Elo from 6.2 Astra to 6.3 for discussion, answer only, small tasks, build and hard tasks, with 95% confidence intervals.](categories.png)](categories.svg)

Behaviorally, 6.3 also changed in a few significant ways:

[![Changes in Astra behavior scores from 6.2 to 6.3 in percentage points, with 95% confidence intervals. Subagent use on changes over 488 lines fell 64.0 points. The JEV missed-defect score rose 9.3 points.](behavior.png)](behavior.svg)

## Explaining 6.3 Astra’s overperformance {#explaining-63-astra-overperformance}

So do the features that have changed here help explain why I was wrong about 6.3 Astra? Probably not! To look into this, I charted each against the residuals of the [model I had used to predict GPT 6.2 underperformance](/blog/openai-is-falling-behind/):

[![Six plots of 6.3 Astra’s behavior scores relative to its opponent against the actual vote minus the original model’s predicted win probability. Larger dots represent more battles. All six correlations are between −0.11 and +0.12.](residuals.png)](residuals.svg)

It looks like 6.3 Astra is still an outlier. Here is a chart of our best predictive model for what users vote for on the X axis, and their actual win rate on the Y axis:

[![Predicted versus actual win rates with each model held out of training. 6.3 Astra won 62.1% of completed battles against a prediction of 44.1%. The arrow runs from 6.2 Astra to 6.3.](forecast.png)](forecast.svg)

In conclusion, I can't explain exactly what magic OpenAI put into GPT 6.3 Astra but it genuinely does seem to be a breakthrough in terms of efficient high performance.

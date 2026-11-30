+++
title = "Opus 5.5 is the most condescending model"
date = "2026-11-30T16:53:25-06:00"
slug = "opus-5.5-most-condescending"
draft = false
showFooter = true
+++

[Today on Hacker News](https://news.ycombinator.com/item?id=50699928), a user complained that Opus 5.5 was condescending. Wondering if this was true, I sent final agent text from 3k battles [^1] to Jev, and asked for which side was more condescending. (I removed agent identity beforehand, of course).

Then I treated each rating as a "battle" to calculate an Elo board. Indeed, Opus 5.5 is the condescension king! Here is the result:

[![Condescension Elo for the 12 active models, with 95% intervals. Claude Opus 5.5 is highest and GPT-6.2 Sol lowest.](condescension-elo.png)](condescension-elo.svg)

One interesting thing about this Elo chart is that there seems to be a relationship between which models are condescending and which do well on our [leaderboard](https://agentduel.com/leaderboard). Here are both charted together:

[![Condescension Elo against leaderboard Elo for the 12 active models, coloured by lab.](condescension-vs-leaderboard.png)](condescension-vs-leaderboard.svg)

The correlation here is 0.57 and the p-value is 0.052, so it looks real. There are a few explanations I can see for this effect:

1. Voters prefer confident answers and Jev scores confidence as condescension
2. Voters like to be condescended to
3. Smarter models condescend more

To rule out #1, I ran the same Jev scoring on "confidence", then fit both against leaderboard Elo:

[![Condescension Elo and confidence Elo against leaderboard Elo for the 12 active models, with a fitted line for each. Condescension rises with leaderboard Elo; confidence does not.](condescension-and-confidence.png)](condescension-and-confidence.svg)

## Are models condescending in general?

The above is about relative condescension. What about on an absolute basis?

When Jev was allowed to return "neither" for which model was more condescending, it used that label 95% of the time. So models are not *massively* condescending, only subtly so.

[![Pie chart: Jev answered neither 95% of the time and picked a side 5% of the time.](neither.png)](neither.svg)

In summary, Opus is the most condescending model, but in general most models aren't that condescending and there's a relationship between condescension and what users vote for.

[^1]: Data is from our open source arena system built on OpenCode: [github.com/bottomless/agent-duel](https://github.com/bottomless/agent-duel). Leaderboard here: [Agent Duel](https://agentduel.com/leaderboard).

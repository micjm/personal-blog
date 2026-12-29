+++
title = "Strangely, Opus 5.6 doesn't seem to refuse more"
date = "2026-12-29T14:34:20-06:00"
slug = "opus-5.6-refusals"
draft = false
showFooter = true
+++

Anthropic recently pulled the ladder up behind them. Claude Opus 5.6 will no longer help with [model pretraining](https://www.anthropic.com/news/expanding-safeguards-ai-research). With this change, Hacker News sensed an increase in refusals overall and out poured a stream of stories about Opus 5.6 refusing to do banal stuff like [sort ebooks](https://news.ycombinator.com/item?id=51106498), [add a logo to a gift card](https://news.ycombinator.com/item?id=51055351) or [check a proof](https://news.ycombinator.com/item?id=51078293).

So when I was building a [leaderboard for refusals](https://agentduel.com/leaderboard/tags?metric=refusal&early=1), I was surprised to see Opus 5.6 near the bottom!

[![Refusal rates minus opponents’ rates for 13 of 18 models, including early votes. Opus 5.6 ranks 17th out of 18 at −0.59 percentage points across 340 battles. Its 95% credible interval runs from −1.79 to +0.30 percentage points.](alternatives/gaps.png)](alternatives/gaps.svg)

## The data

The data here is based on refusals compared to opponent models getting exactly the same prompt, in the same environment. This allows us to compare refusals controlled for prompt!

After reviewing the flagged refusals across 6,042 battles, we found that Opus 5.6 ranks 17th out of 18 models. In 340 battles, we have no cases where Opus refused and the other model went ahead. We have two cases where Opus went ahead and the other model refused, and one where both refused.

Even though we don't have a ton of refusals in [our data](https://agentduel.com/leaderboard/tags?metric=refusal&early=1), it's enough to get a pretty good picture. Here's the likelihood of Claude Opus 5.6 falling at any rank (using 20 million bootstrapped samples):

[![Model refusals, likelihood of each rank. Opus 5.6 has a 0.57% chance of ranking first and a 25.6% chance of ranking last by paired refusal gap.](alternatives/ranks.png)](alternatives/ranks.svg)

The chance that Opus is not number one is 99.43%. The chance it's not in the top quarter in terms of refusals (the top five of 18) is 96.19%. The chance it's not in the top half is 92.82%.

So what’s going on here? One possibility is that the prompts making up our data set are different from what is upsetting people online. But a simpler explanation is that people are upset at Anthropic’s anticompetitive behavior and therefore more upset about its refusals.

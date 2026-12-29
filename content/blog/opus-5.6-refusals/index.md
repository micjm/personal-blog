+++
title = "Strangely, Opus 5.6 doesn't seem to refuse more"
date = "2026-12-29T14:34:20-06:00"
slug = "opus-5.6-refusals"
draft = false
showFooter = true
+++

Anthropic recently pulled the ladder up behind them. Claude Opus 5.6 will no longer help with [model pretraining](https://www.anthropic.com/news/expanding-safeguards-ai-research). With this change, Hacker News sensed an increase in refusals overall and out poured a stream of stories about Opus 5.6 refusing to do banal stuff like [sort ebooks](https://news.ycombinator.com/item?id=51106498), [add a logo to a gift card](https://news.ycombinator.com/item?id=51055351) or [check a proof](https://news.ycombinator.com/item?id=51078293).

So when I was building a [leaderboard for refusals](https://agentduel.com/leaderboard/tags?metric=refusal&early=1), I was surprised to see Opus 5.6 dead last!

[![Refusal rates minus opponents’ rates for 13 of 18 models, including early votes. Opus 5.6 ranks last at −0.91 percentage points across 331 duels. Its 95% credible interval runs from −2.48 to +0.08 percentage points.](alternatives/gaps.png)](alternatives/gaps.svg)

## The data

The data here is based on refusals compared to opponent models getting exactly the same prompt, in the same environment. This allows us to compare refusals controlled for prompt!

For Opus 5.6 we have only one case where it refused and the other model went ahead, whereas we have four cases where it went ahead and another model refused.

Even though we don't have a ton of refusals in [our data](https://agentduel.com/leaderboard/tags?metric=refusal&early=1), it's enough to get a pretty good picture. Here's the likelihood of Claude Opus 5.6 falling at any rank (using 20 million bootstrapped samples):

[![Model refusals, likelihood of each rank. Opus 5.6 has a 0.21% chance of ranking first and a 32.5% chance of ranking last by paired refusal gap.](alternatives/ranks.png)](alternatives/ranks.svg)

The chance that Opus is not number one is 99.79%. The chance it's not in the top quarter in terms of refusals is 99%. The chance it's not in the top half is 96.89%.

So what’s going on here? One possibility is that the prompts making up our data set are different from what is upsetting people online. But a simpler explanation is that people are upset at Anthropic’s anticompetitive behavior and therefore more upset about its refusals.

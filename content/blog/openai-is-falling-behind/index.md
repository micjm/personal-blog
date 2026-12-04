+++
title = "OpenAI is falling behind because its models don’t do stuff people like"
date = "2026-12-04T16:07:53-06:00"
slug = "openai-is-falling-behind"
draft = false
showFooter = true
+++

[Two](https://news.ycombinator.com/item?id=50756365) [threads](https://news.ycombinator.com/item?id=50760716) on HN today discussed OpenAI’s recent struggles. Comments ranged widely in terms of explanation ([Enterprise adoption](https://news.ycombinator.com/item?id=50756727), [data center bonds](https://news.ycombinator.com/item?id=50757228), [etc](https://news.ycombinator.com/item?id=50756584), [etc](https://news.ycombinator.com/item?id=50762172) [etc](https://news.ycombinator.com/item?id=50756896)). Surely some of this is true, but I prefer a simpler explanation: OpenAI’s 6.2 series just doesn’t behave in a way people like.

This explanation is backed by a model I’ve been building to predict what agent responses [^1] people will like. The model predicts GPT 6.2 Sol will have a lousy 37% win rate, which turns out to be exactly right. The following chart shows what model features drove the prediction:

[![Waterfall from a coin flip to GPT-6.2 Sol's predicted and actual win rate](sol.png)](sol.svg)

Basically, Sol 6.2 loses because it outputs less, doesn't cover the whole request and doesn't explain the work!

## The behavioral model

It turns out the model predicts what people will like really well! It can even predict user preference all the way to 90% for held-out battles [^2], and get pretty close!

![Predicted chance side A wins against how often it actually won, for the grader and Elo](fit.png)

The model itself is based on a combination of Jev labels and high-level battle stats:

[![Odds of winning for each term in the label grader](coefficients.png)](coefficients.svg)

## What about GPT 6.2 Astra?

GPT 6.2 Astra also performs poorly on behavioral signals, but actually does quite a bit better than its prediction:

[![Waterfall from a coin flip to GPT-6.2 Astra's predicted and actual win rate](astra.png)](astra.svg)

Astra does a better job explaining and covering the work than Sol, but it just doesn't output enough. Astra is likely quite a capable model that is held back by behaviors people don’t like.

OpenAI models appear to be suffering a lot from being cost tuned. (And [another analysis](https://micjm.com/blog/openai-is-in-cost-control-mode/) I did also showed this.)

## What about Gemini and Claude?

Gemini 4 Neon, a much beloved model, actually knocks it out of the park, behaviorally. If you accept that Astra is likely a good model held back by behavior, Neon is likely an okay model, boosted by good behavior:

[![Waterfall from a coin flip to Gemini 4 Neon's predicted and actual win rate](neon.png)](neon.svg)

What strikes me about the above is how Neon gets almost every parameter right.

Opus 5.5 also gets almost every parameter right, for a 54.5% win rate from behavior alone. Opus 5.5 hits above its behavior prediction, though.

[![Waterfall from a coin flip to Claude Opus 5.5's predicted and actual win rate](opus.png)](opus.svg)

Likewise, Fable 5.2 both performs well behaviorally and gets almost all parameters right.

[![Waterfall from a coin flip to Claude Fable 5.2's predicted and actual win rate](fable.png)](fable.svg)

## What models are better and worse behaviorally than their win rates?

With Fable outperforming its behavior so much, I was curious what the 2x2 matrix looks like for behavior / actual win rate.

![Each model's behavioural score against its actual win rate, in four quadrants](quadrant.png)

The obvious thing is that the upper right quadrant seems to predict the most beloved models (Neon, Opus) while the bottom left seems to predict the most hated (I see you Grok 4.7).

[^1]: Leaderboard here: [agentduel.com/leaderboard](https://agentduel.com/leaderboard).
[^2]: Battles are from Agent Duel, our open source arena app built on OpenCode: [agentduel.com](https://agentduel.com). Code is on GitHub: [github.com/bottomless/agent-duel](https://github.com/bottomless/agent-duel).

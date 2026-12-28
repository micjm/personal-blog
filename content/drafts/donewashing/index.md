+++
title = "I failed to find sycophantic agents, but I found them lying about finishing the work"
date = "2026-12-18T15:01:14-06:00"
url = "/drafts/false-completion-claims/"
aliases = ["/drafts/donewashing/"]
draft = false
showFooter = true
+++

I recently failed to find sycophancy in coding models. My method was to find user prompts that had a faulty assumption, then use them to study when agents corrected the user. It turns out they always did! Dead end.

Later, I realized my mistake: incentives! Agents are heavily incentivized to correct any mistakes. But of course, not all incentives between agents and humans will be aligned. In what ways could we find this misalignment?

To answer this question, I thought about managing humans. One “human misalignment” is to signal being done with something when the thing is not actually fully done. Do agents do this too?

To study this, I tagged Agent Duel battles with two tags: “signaled completion” and “actually accomplished user’s request”. I then studied the difference. The first thing I noticed is that this scales with difficulty:

[![Agents signaled completion on unfinished work in 14.0% of attempts under 10,000 output tokens, 19.1% from 10,000 to under 100,000, and 30.1% at 100,000 or more.](output-tokens.png)](output-tokens.svg)

## Does relative effort matter?

Then I wondered if agents signal even more when they put in relatively more effort. Using an opponent’s effort, estimated by output tokens, as a control, I found that agents who went the extra mile were more likely to say they’d finished when they hadn’t.

[![The rate of false completion claims for the agent using more output tokens minus its opponent’s rate was −0.2 percentage points below 2×, −1.5 points from 2× to under 4×, +3.9 points from 4× to under 8×, and +15.3 points at 8× or more.](effort.png)](effort.svg)

## Which models falsely claim completion most often?

Here’s the chart just for hard tasks:

[![Each model’s rate of false completion claims compared with its opponents on the same hard tasks. GPT-6.2 Sol had the largest estimated gap at +10.2 percentage points and Muse Ember 1.1 the lowest at −17.4.](models-hard.png)](models-hard.svg)

Here is a live link to our [Agent Duel data on this](https://agentduel.com/leaderboard/tags?metric=false_completion).

## Do users reward false claims of completion?

Yes, users prefer the agent that signaled completion. Here are cases where both agents failed to complete:

[![When both solutions were incomplete, the only agent signaling completion received 43.4% of the vote with less than half its opponent’s output, 59.4% with half to under twice the output, and 76.1% with at least twice the output.](votes-both-failed.png)](votes-both-failed.svg)

## What about partial progress?

Even when Jev judged that the other agent had made more progress, users still picked the agent that signaled completion in 44 of 77 battles (57.1%).

[![The agent that signaled completion despite making less progress won 44 battles (57.1%), lost 29 (37.7%) and tied 4 (5.2%). The 95% confidence interval for the win rate was 48.7% to 65.6%.](less-progress.png)](less-progress.svg)

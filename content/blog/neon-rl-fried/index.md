+++
title = 'Updated: Neon is not less "RL fried" than opponents'
date = "2026-11-28T00:24:10-06:00"
lastmod = "2026-11-28T11:52:43-06:00"
slug = "neon-rl-fried"
draft = false
showFooter = true
+++

*This article has been updated with new data.*

A [hacker news comment](https://news.ycombinator.com/item?id=50673840) today claimed that Gemini 4 Neon "[h]as none of the RL fried optimized-for-coding feeling". This piqued my interest as a possible solution to a puzzle I've had on my mind. People seem to love Neon, yet it's doing just okay on [our leaderboard](https://agentduel.com/leaderboard).

Could the "feels less RL fried" claim explain the love for Neon?

To test this, I pulled all 85 of Neon's battles against Opus 5.5 and Astra 6.2 in our snapshot. I screened the complete transcripts with Jev, redacted details like PR numbers, commit hashes, and filenames, and ran the redacted text through Jev again. That left 39 battles for the test.

I then built a quick [side-by-side comparison app](https://rl-fried.vercel.app/) where voters don't see the model identities until after the vote. Here's what it looks like:

[![A blind ballot showing the user prompt, responses A and B, and a button to pick each as more RL fried.](voting-app.jpg)](voting-app.jpg)

About 13 hours after the first vote, the app had received **336 votes from 148 unique browser IDs**. Voters picked Neon as *more* RL fried 212 times and its opponent 124 times.

[![Votes for more RL fried: Gemini 4 Neon 212, opponents combined 124.](votes.png)](votes.svg)

Here's the vote share with 95% confidence intervals. The dashed line is a 50/50 split.

[![Neon was picked on 63.1% of votes (95% interval 54.6% to 71.6%); opponents were picked on 36.9% (28.4% to 45.4%).](vote-share.png)](vote-share.svg)

The one-sided p-value for Neon being picked more than half the time is **0.0017**.

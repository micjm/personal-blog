+++
title = "HN voters liked Nano Banana 3 the more they were exposed to it"
date = "2026-12-09T07:22:00-06:00"
slug = "nano-banana-voter-exposure"
draft = false
showFooter = true
spacePromptHeadings = true
voteSnapshot = "2026-12-09T12:53:01.150Z"
+++

Yesterday, Google Nano Banana 3 was launched. I built a fun [blind voting system](https://hn-nano-banana-vote.vercel.app/) and posted it in [the launch’s HN thread](https://news.ycombinator.com/item?id=50812110), and it got 130k votes! One does not sit on 130k votes without further analysis.

For basic stats, see [yesterday’s blog post](https://micjm.com/blog/nano-banana-v3-vs-v2-1/).

A common comment in the HN thread about the voting system was that [over time, the user could tell which side was v3](https://news.ycombinator.com/item?id=50817025). This made me wonder: did users start voting differently over time? It turns out, yes, they do!

Here is how voters differ from the typical vote for an image pair over time:

[![V3 vote share by vote number, relative to each image pair’s typical vote.](v3-share-by-vote-number.png)](v3-share-by-vote-number.png)

Here’s another look, each dot is a voter, y is preference of the voter and x is how many votes they made.

[![Each voter’s share of votes for v3 plotted against the number of votes they cast.](voter-preference.png)](voter-preference.png)

## Which images gained most from exposure

HN thought that v3 was [more “realistic”](https://news.ycombinator.com/item?id=50812402) which might explain the exposure effect (people like saturated images). To investigate this, I looked at which image pair gained most in v3 votes from exposure:

*Five largest estimated gains among 60 pairs. The 95% intervals are for each pair individually, before accounting for selection of the top five.*

**Prompt: A red squirrel shoveling snow.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 30](pair-30-v2-1.webp)](pair-30-v2-1.webp) | [![Nano Banana 3 output for pair 30](pair-30-v3.webp)](pair-30-v3.webp) |
| 1073 votes · 48.2% | 1151 votes · 51.8% |

Estimated change in v3 vote share per 10 later votes: **+3.76 percentage points** (95% CI: +2.08 to +5.44).

**Prompt: Stethoscope units on both ends of a large wire are placed on the ground**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-03](pair-mj-03-v2-1.webp)](pair-mj-03-v2-1.webp) | [![Nano Banana 3 output for pair mj-03](pair-mj-03-v3.webp)](pair-mj-03-v3.webp) |
| 1487 votes · 71.9% | 581 votes · 28.1% |

Estimated change in v3 vote share per 10 later votes: **+3.46 percentage points** (95% CI: +1.91 to +5.00).

**Prompt: A cockatoo juggling three oranges.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 16](pair-16-v2-1.webp)](pair-16-v2-1.webp) | [![Nano Banana 3 output for pair 16](pair-16-v3.webp)](pair-16-v3.webp) |
| 900 votes · 41.1% | 1291 votes · 58.9% |

Estimated change in v3 vote share per 10 later votes: **+3.42 percentage points** (95% CI: +1.81 to +5.03).

**Prompt: A snow leopard hanging laundry on a line.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 19](pair-19-v2-1.webp)](pair-19-v2-1.webp) | [![Nano Banana 3 output for pair 19](pair-19-v3.webp)](pair-19-v3.webp) |
| 1561 votes · 70.8% | 644 votes · 29.2% |

Estimated change in v3 vote share per 10 later votes: **+3.40 percentage points** (95% CI: +1.80 to +4.99).

**Prompt: black demonic statue 3d cgi distorted**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-26](pair-mj-26-v2-1.webp)](pair-mj-26-v2-1.webp) | [![Nano Banana 3 output for pair mj-26](pair-mj-26-v3.webp)](pair-mj-26-v3.webp) |
| 928 votes · 43.5% | 1206 votes · 56.5% |

Estimated change in v3 vote share per 10 later votes: **+3.13 percentage points** (95% CI: +1.51 to +4.76).

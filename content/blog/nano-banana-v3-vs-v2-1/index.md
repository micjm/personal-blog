+++
title = "Nano Banana v3 vs v2.1"
date = "2026-12-08T13:13:02-06:00"
slug = "nano-banana-v3-vs-v2-1"
draft = false
showFooter = true
spacePromptHeadings = true
voteSnapshot = "2026-12-08T19:13:15.587Z"
votesAtSnapshot = 7001
v3WinsAtSnapshot = 4187
+++

Today, [Nano Banana V3 was released](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/). I was curious how much of an improvement this was over v2.1 in basic image generation, so I built a [blind voting app](https://hn-nano-banana-vote.vercel.app/).

As expected, v3 is better than v2.1, winning about 60% of battles.

For prompts, I generated 30 using variations on [Simon Willison's pelican riding a bicycle benchmark](https://simonwillison.net/2024/Oct/25/pelicans-on-a-bicycle/). Later, I added 30 more from [Midjourney's prompt archive](https://huggingface.co/datasets/nateraw/midjourney-texttoimage).

Here's the win breakdown:

![Nano Banana v3’s win rate for each of the 60 image pairs. Dots show individual pairs and diamonds show the overall win rate for each group: 59.9% for animal-action prompts and 59.6% for Midjourney prompts.](prompt-distribution.png)

## Where Nano Banana Falls Short

Luckily, I collected the image with each vote, so we can see where v2.1 is still winning. Here are all the image pairs where the v2.1 win rate's confidence interval is above 50%.

**Prompt: A shoebill hula-hooping.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 04](pair-04-v2-1.webp)](pair-04-v2-1.webp) | [![Nano Banana 3 output for pair 04](pair-04-v3.webp)](pair-04-v3.webp) |
| 121 votes · 84.0% | 23 votes · 16.0% |

v2.1 win rate confidence interval: 77.2% - 89.1%

**Prompt: A manatee painting a self-portrait.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 15](pair-15-v2-1.webp)](pair-15-v2-1.webp) | [![Nano Banana 3 output for pair 15](pair-15-v3.webp)](pair-15-v3.webp) |
| 119 votes · 82.6% | 25 votes · 17.4% |

v2.1 win rate confidence interval: 75.6% - 88.0%

**Prompt: A macaque rolling a bowling ball.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 13](pair-13-v2-1.webp)](pair-13-v2-1.webp) | [![Nano Banana 3 output for pair 13](pair-13-v3.webp)](pair-13-v3.webp) |
| 125 votes · 82.2% | 27 votes · 17.8% |

v2.1 win rate confidence interval: 75.4% - 87.5%

**Prompt: The world in a lightbulb in front of a white background**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-16](pair-mj-16-v2-1.webp)](pair-mj-16-v2-1.webp) | [![Nano Banana 3 output for pair mj-16](pair-mj-16-v3.webp)](pair-mj-16-v3.webp) |
| 74 votes · 74.7% | 25 votes · 25.3% |

v2.1 win rate confidence interval: 65.4% - 82.3%

**Prompt: Stethoscope units on both ends of a large wire are placed on the ground**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-03](pair-mj-03-v2-1.webp)](pair-mj-03-v2-1.webp) | [![Nano Banana 3 output for pair mj-03](pair-mj-03-v3.webp)](pair-mj-03-v3.webp) |
| 55 votes · 72.4% | 21 votes · 27.6% |

v2.1 win rate confidence interval: 61.4% - 81.2%

**Prompt: a poorly rendered baby eating a taco low poly**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-08](pair-mj-08-v2-1.webp)](pair-mj-08-v2-1.webp) | [![Nano Banana 3 output for pair mj-08](pair-mj-08-v3.webp)](pair-mj-08-v3.webp) |
| 58 votes · 69.0% | 26 votes · 31.0% |

v2.1 win rate confidence interval: 58.5% - 77.9%

**Prompt: A snow leopard hanging laundry on a line.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 19](pair-19-v2-1.webp)](pair-19-v2-1.webp) | [![Nano Banana 3 output for pair 19](pair-19-v3.webp)](pair-19-v3.webp) |
| 106 votes · 68.8% | 48 votes · 31.2% |

v2.1 win rate confidence interval: 61.1% - 75.6%

**Prompt: the cheese stands alone**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-25](pair-mj-25-v2-1.webp)](pair-mj-25-v2-1.webp) | [![Nano Banana 3 output for pair mj-25](pair-mj-25-v3.webp)](pair-mj-25-v3.webp) |
| 56 votes · 65.9% | 29 votes · 34.1% |

v2.1 win rate confidence interval: 55.3% - 75.1%

**Prompt: futuristic, shapeshifter, creature, mutant, cute monster, cyberpunk, character**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-17](pair-mj-17-v2-1.webp)](pair-mj-17-v2-1.webp) | [![Nano Banana 3 output for pair mj-17](pair-mj-17-v3.webp)](pair-mj-17-v3.webp) |
| 57 votes · 64.8% | 31 votes · 35.2% |

v2.1 win rate confidence interval: 54.4% - 73.9%

**Prompt: enough paranoia will justify anything, and all the worse if some of the paranoia is accurate**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-04](pair-mj-04-v2-1.webp)](pair-mj-04-v2-1.webp) | [![Nano Banana 3 output for pair mj-04](pair-mj-04-v3.webp)](pair-mj-04-v3.webp) |
| 44 votes · 62.0% | 27 votes · 38.0% |

v2.1 win rate confidence interval: 50.3% - 72.4%

**Prompt: An alpaca sewing a quilt.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 28](pair-28-v2-1.webp)](pair-28-v2-1.webp) | [![Nano Banana 3 output for pair 28](pair-28-v3.webp)](pair-28-v3.webp) |
| 91 votes · 58.3% | 65 votes · 41.7% |

v2.1 win rate confidence interval: 50.5% - 65.8%

## Where Nano Banana 3 shines

Here are the votes where v3's confidence interval is above the 60% win rate.

**Prompt: A cuttlefish decorating a birthday cake.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 12](pair-12-v2-1.webp)](pair-12-v2-1.webp) | [![Nano Banana 3 output for pair 12](pair-12-v3.webp)](pair-12-v3.webp) |
| 15 votes · 9.4% | 144 votes · 90.6% |

v3 confidence interval: 85.0% - 94.2%

**Prompt: vintage sharp full body of a zombie in metropolis movie anatomically correction and proportionally correct. Add some pink and blue into the photographs. Include laser eyes on the zombie. Render in unreal engine 5.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-28](pair-mj-28-v2-1.webp)](pair-mj-28-v2-1.webp) | [![Nano Banana 3 output for pair mj-28](pair-mj-28-v3.webp)](pair-mj-28-v3.webp) |
| 8 votes · 11.3% | 63 votes · 88.7% |

v3 confidence interval: 79.3% - 94.2%

**Prompt: from movie event horizon 1997, from movie tetsuo 1989, from movie virus 1999, hieronymous Bosch bird demon made of machine parts, hyper realistic**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-19](pair-mj-19-v2-1.webp)](pair-mj-19-v2-1.webp) | [![Nano Banana 3 output for pair mj-19](pair-mj-19-v3.webp)](pair-mj-19-v3.webp) |
| 10 votes · 12.5% | 70 votes · 87.5% |

v3 confidence interval: 78.5% - 93.1%

**Prompt: An armadillo conducting an orchestra.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 21](pair-21-v2-1.webp)](pair-21-v2-1.webp) | [![Nano Banana 3 output for pair 21](pair-21-v3.webp)](pair-21-v3.webp) |
| 22 votes · 12.6% | 153 votes · 87.4% |

v3 confidence interval: 81.7% - 91.5%

**Prompt: A hedgehog blowing out birthday candles.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 03](pair-03-v2-1.webp)](pair-03-v2-1.webp) | [![Nano Banana 3 output for pair 03](pair-03-v3.webp)](pair-03-v3.webp) |
| 23 votes · 15.9% | 122 votes · 84.1% |

v3 confidence interval: 77.3% - 89.2%

**Prompt: Indiana Jones eating a quiche**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-23](pair-mj-23-v2-1.webp)](pair-mj-23-v2-1.webp) | [![Nano Banana 3 output for pair mj-23](pair-mj-23-v3.webp)](pair-mj-23-v3.webp) |
| 15 votes · 16.1% | 78 votes · 83.9% |

v3 confidence interval: 75.1% - 90.0%

**Prompt: Steampunk Tim Burton Character Design**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-01](pair-mj-01-v2-1.webp)](pair-mj-01-v2-1.webp) | [![Nano Banana 3 output for pair mj-01](pair-mj-01-v3.webp)](pair-mj-01-v3.webp) |
| 14 votes · 18.9% | 60 votes · 81.1% |

v3 confidence interval: 70.7% - 88.4%

**Prompt: An axolotl rolling out pasta.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 11](pair-11-v2-1.webp)](pair-11-v2-1.webp) | [![Nano Banana 3 output for pair 11](pair-11-v3.webp)](pair-11-v3.webp) |
| 31 votes · 19.7% | 126 votes · 80.3% |

v3 confidence interval: 73.3% - 85.7%

**Prompt: A rabbit repairing a bicycle wheel.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 18](pair-18-v2-1.webp)](pair-18-v2-1.webp) | [![Nano Banana 3 output for pair 18](pair-18-v3.webp)](pair-18-v3.webp) |
| 30 votes · 21.7% | 108 votes · 78.3% |

v3 confidence interval: 70.7% - 84.3%

**Prompt: oni by Wes Anderson**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-20](pair-mj-20-v2-1.webp)](pair-mj-20-v2-1.webp) | [![Nano Banana 3 output for pair mj-20](pair-mj-20-v3.webp)](pair-mj-20-v3.webp) |
| 19 votes · 22.1% | 67 votes · 77.9% |

v3 confidence interval: 68.1% - 85.4%

**Prompt: a beautiful painting of mandala ,water element, Sacred geometry , Eternals , noble ,Art Nouveau ,by Peter Mohrbacher, Pixar and Miyazaki Hayao**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-02](pair-mj-02-v2-1.webp)](pair-mj-02-v2-1.webp) | [![Nano Banana 3 output for pair mj-02](pair-mj-02-v3.webp)](pair-mj-02-v3.webp) |
| 18 votes · 22.5% | 62 votes · 77.5% |

v3 confidence interval: 67.2% - 85.3%

**Prompt: an illustration close-up portrait of a beautiful girl in-focus, cinematic style of art by Yoji Shinkawa,Ornate cavalry samurai, golden background, golden yellow, blues, Symmetrical artstation, indigo details, black details, hyperdetailed, 8k, beautiful lighting, artstation by James Jean, Moebius, cory loftis, craig mullins, rutkowski, Mucha, hyperdetailed, over the shoulder, close up, james jean, mucha, fractal, vibrant colors, rococo art, 8k resolution, clear shape, defined shape**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-27](pair-mj-27-v2-1.webp)](pair-mj-27-v2-1.webp) | [![Nano Banana 3 output for pair mj-27](pair-mj-27-v3.webp)](pair-mj-27-v3.webp) |
| 18 votes · 22.8% | 61 votes · 77.2% |

v3 confidence interval: 66.8% - 85.1%

**Prompt: an alien city by Anders Zorn and Laura Muntz Lyall photorealistic and CGSociety**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-30](pair-mj-30-v2-1.webp)](pair-mj-30-v2-1.webp) | [![Nano Banana 3 output for pair mj-30](pair-mj-30-v3.webp)](pair-mj-30-v3.webp) |
| 21 votes · 24.1% | 66 votes · 75.9% |

v3 confidence interval: 65.9% - 83.6%

**Prompt: donald trump, in the style of superhot**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-21](pair-mj-21-v2-1.webp)](pair-mj-21-v2-1.webp) | [![Nano Banana 3 output for pair mj-21](pair-mj-21-v3.webp)](pair-mj-21-v3.webp) |
| 23 votes · 25.0% | 69 votes · 75.0% |

v3 confidence interval: 65.3% - 82.7%

**Prompt: A wood duck sorting buttons by color.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 25](pair-25-v2-1.webp)](pair-25-v2-1.webp) | [![Nano Banana 3 output for pair 25](pair-25-v3.webp)](pair-25-v3.webp) |
| 39 votes · 25.2% | 116 votes · 74.8% |

v3 confidence interval: 67.5% - 81.0%

**Prompt: a flower inside the hot pot**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-18](pair-mj-18-v2-1.webp)](pair-mj-18-v2-1.webp) | [![Nano Banana 3 output for pair mj-18](pair-mj-18-v3.webp)](pair-mj-18-v3.webp) |
| 20 votes · 25.6% | 58 votes · 74.4% |

v3 confidence interval: 63.7% - 82.7%

**Prompt: A capybara building a sandcastle.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 22](pair-22-v2-1.webp)](pair-22-v2-1.webp) | [![Nano Banana 3 output for pair 22](pair-22-v3.webp)](pair-22-v3.webp) |
| 38 votes · 26.0% | 108 votes · 74.0% |

v3 confidence interval: 66.3% - 80.4%

**Prompt: A grizzly bear playing a tiny violin.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 06](pair-06-v2-1.webp)](pair-06-v2-1.webp) | [![Nano Banana 3 output for pair 06](pair-06-v3.webp)](pair-06-v3.webp) |
| 42 votes · 26.6% | 116 votes · 73.4% |

v3 confidence interval: 66.0% - 79.7%

**Prompt: Entrance to a giant palace carved from a giant tree, Secret of mana tree,Yggdrasil, Dramatic lighting, Epic composition, Wide angle, by Miyazaki, Nausicaa Ghibli, Breath of The Wild,**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-05](pair-mj-05-v2-1.webp)](pair-mj-05-v2-1.webp) | [![Nano Banana 3 output for pair mj-05](pair-mj-05-v3.webp)](pair-mj-05-v3.webp) |
| 21 votes · 26.6% | 58 votes · 73.4% |

v3 confidence interval: 62.8% - 81.9%

**Prompt: A gorilla icing a gingerbread house.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 01](pair-01-v2-1.webp)](pair-01-v2-1.webp) | [![Nano Banana 3 output for pair 01](pair-01-v3.webp)](pair-01-v3.webp) |
| 48 votes · 28.6% | 120 votes · 71.4% |

v3 confidence interval: 64.2% - 77.7%

**Prompt: velociraptor dinosaur in prehistoric landscape photo realistic rendering**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-11](pair-mj-11-v2-1.webp)](pair-mj-11-v2-1.webp) | [![Nano Banana 3 output for pair mj-11](pair-mj-11-v3.webp)](pair-mj-11-v3.webp) |
| 26 votes · 28.6% | 65 votes · 71.4% |

v3 confidence interval: 61.4% - 79.7%

**Prompt: A frog playing the accordion.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 17](pair-17-v2-1.webp)](pair-17-v2-1.webp) | [![Nano Banana 3 output for pair 17](pair-17-v3.webp)](pair-17-v3.webp) |
| 49 votes · 29.3% | 118 votes · 70.7% |

v3 confidence interval: 63.4% - 77.0%

**Prompt: An aardvark reading a newspaper.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 02](pair-02-v2-1.webp)](pair-02-v2-1.webp) | [![Nano Banana 3 output for pair 02](pair-02-v3.webp)](pair-02-v3.webp) |
| 46 votes · 30.1% | 107 votes · 69.9% |

v3 confidence interval: 62.3% - 76.6%

**Prompt: A harbor seal playing table tennis.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 23](pair-23-v2-1.webp)](pair-23-v2-1.webp) | [![Nano Banana 3 output for pair 23](pair-23-v3.webp)](pair-23-v3.webp) |
| 40 votes · 30.3% | 92 votes · 69.7% |

v3 confidence interval: 61.4% - 76.9%

**Prompt: A walrus playing chess.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 29](pair-29-v2-1.webp)](pair-29-v2-1.webp) | [![Nano Banana 3 output for pair 29](pair-29-v3.webp)](pair-29-v3.webp) |
| 47 votes · 30.3% | 108 votes · 69.7% |

v3 confidence interval: 62.0% - 76.4%

**Prompt: A moose skateboarding down a ramp.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 14](pair-14-v2-1.webp)](pair-14-v2-1.webp) | [![Nano Banana 3 output for pair 14](pair-14-v3.webp)](pair-14-v3.webp) |
| 47 votes · 31.8% | 101 votes · 68.2% |

v3 confidence interval: 60.4% - 75.2%

## Conclusion

One surprising thing about many of these image pairs is how similar they are. Often, you'll see roughly the same image, for no real reason. A fun example of this that isn't above is "cockatoo juggling three oranges", where the birds look exactly alike and both juggle 4 oranges:

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Cockatoo juggling oranges, generated by Nano Banana v2.1](pair-16-v2-1.webp)](pair-16-v2-1.webp) | [![Cockatoo juggling oranges, generated by Nano Banana v3](pair-16-v3.webp)](pair-16-v3.webp) |
| 64 votes · 46.0% | 75 votes · 54.0% |

v2.1 win rate confidence interval: 38.0% - 54.3%

In terms of differences, v3 seems to be moving towards more realistic photos with less background blur.

A direction v3 doesn't seem to be moving is dramatically more intelligence. You can see this in the top win rate image for v2.1 (shoebill hula-hooping) where v3 clearly got the physics wrong. "macaque rolling a bowling ball" has a similar issue with v3 where the monkey is rolling the ball in the right direction in v2.1 but not v3.

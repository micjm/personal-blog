+++
title = "Nano Banana v3 vs v2.1"
date = "2026-12-08T13:13:02-06:00"
slug = "nano-banana-v3-vs-v2-1"
draft = false
showFooter = true
spacePromptHeadings = true
voteSnapshot = "2026-12-09T12:53:01.150Z"
votesAtSnapshot = 130481
v3WinsAtSnapshot = 78000
+++

Today, [Nano Banana V3 was released](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/). I was curious how much of an improvement this was over v2.1 in basic image generation, so I built a [blind voting app](https://hn-nano-banana-vote.vercel.app/) as a side experiment for [Agent Duel](https://agentduel.com/).

As expected, v3 is better than v2.1, winning 59.8% of 130,481 battles.

For prompts, I generated 30 using variations on [Simon Willison's pelican riding a bicycle benchmark](https://simonwillison.net/2024/Oct/25/pelicans-on-a-bicycle/). Later, I added 30 more from [Midjourney's prompt archive](https://huggingface.co/datasets/nateraw/midjourney-texttoimage).

Here's the win breakdown:

![Nano Banana v3’s win rate for each of the 60 image pairs. Dots show individual pairs and diamonds show the overall win rate for each group: 58.9% for animal-action prompts and 60.7% for Midjourney prompts.](prompt-distribution.png)

## Where Nano Banana Falls Short

Luckily, I collected the image with each vote, so we can see where v2.1 is still winning. Here are all the image pairs where the v2.1 win rate's confidence interval is above 50%.

**Prompt: A macaque rolling a bowling ball.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 13](pair-13-v2-1.webp)](pair-13-v2-1.webp) | [![Nano Banana 3 output for pair 13](pair-13-v3.webp)](pair-13-v3.webp) |
| 1933 votes · 84.6% | 353 votes · 15.4% |

v2.1 win rate confidence interval: 83.0% - 86.0%

**Prompt: A shoebill hula-hooping.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 04](pair-04-v2-1.webp)](pair-04-v2-1.webp) | [![Nano Banana 3 output for pair 04](pair-04-v3.webp)](pair-04-v3.webp) |
| 1834 votes · 82.6% | 385 votes · 17.4% |

v2.1 win rate confidence interval: 81.0% - 84.2%

**Prompt: A manatee painting a self-portrait.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 15](pair-15-v2-1.webp)](pair-15-v2-1.webp) | [![Nano Banana 3 output for pair 15](pair-15-v3.webp)](pair-15-v3.webp) |
| 1759 votes · 79.8% | 446 votes · 20.2% |

v2.1 win rate confidence interval: 78.0% - 81.4%

**Prompt: Stethoscope units on both ends of a large wire are placed on the ground**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-03](pair-mj-03-v2-1.webp)](pair-mj-03-v2-1.webp) | [![Nano Banana 3 output for pair mj-03](pair-mj-03-v3.webp)](pair-mj-03-v3.webp) |
| 1487 votes · 71.9% | 581 votes · 28.1% |

v2.1 win rate confidence interval: 69.9% - 73.8%

**Prompt: A snow leopard hanging laundry on a line.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 19](pair-19-v2-1.webp)](pair-19-v2-1.webp) | [![Nano Banana 3 output for pair 19](pair-19-v3.webp)](pair-19-v3.webp) |
| 1561 votes · 70.8% | 644 votes · 29.2% |

v2.1 win rate confidence interval: 68.9% - 72.7%

**Prompt: The world in a lightbulb in front of a white background**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-16](pair-mj-16-v2-1.webp)](pair-mj-16-v2-1.webp) | [![Nano Banana 3 output for pair mj-16](pair-mj-16-v3.webp)](pair-mj-16-v3.webp) |
| 1522 votes · 70.4% | 639 votes · 29.6% |

v2.1 win rate confidence interval: 68.5% - 72.3%

**Prompt: the cheese stands alone**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-25](pair-mj-25-v2-1.webp)](pair-mj-25-v2-1.webp) | [![Nano Banana 3 output for pair mj-25](pair-mj-25-v3.webp)](pair-mj-25-v3.webp) |
| 1444 votes · 67.2% | 706 votes · 32.8% |

v2.1 win rate confidence interval: 65.1% - 69.1%

**Prompt: a poorly rendered baby eating a taco low poly**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-08](pair-mj-08-v2-1.webp)](pair-mj-08-v2-1.webp) | [![Nano Banana 3 output for pair mj-08](pair-mj-08-v3.webp)](pair-mj-08-v3.webp) |
| 1342 votes · 59.9% | 898 votes · 40.1% |

v2.1 win rate confidence interval: 57.9% - 61.9%

**Prompt: An alpaca sewing a quilt.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 28](pair-28-v2-1.webp)](pair-28-v2-1.webp) | [![Nano Banana 3 output for pair 28](pair-28-v3.webp)](pair-28-v3.webp) |
| 1311 votes · 58.4% | 933 votes · 41.6% |

v2.1 win rate confidence interval: 56.4% - 60.4%

**Prompt: enough paranoia will justify anything, and all the worse if some of the paranoia is accurate**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-04](pair-mj-04-v2-1.webp)](pair-mj-04-v2-1.webp) | [![Nano Banana 3 output for pair mj-04](pair-mj-04-v3.webp)](pair-mj-04-v3.webp) |
| 1203 votes · 56.6% | 923 votes · 43.4% |

v2.1 win rate confidence interval: 54.5% - 58.7%

**Prompt: futuristic, shapeshifter, creature, mutant, cute monster, cyberpunk, character**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-17](pair-mj-17-v2-1.webp)](pair-mj-17-v2-1.webp) | [![Nano Banana 3 output for pair mj-17](pair-mj-17-v3.webp)](pair-mj-17-v3.webp) |
| 1179 votes · 55.3% | 954 votes · 44.7% |

v2.1 win rate confidence interval: 53.2% - 57.4%

**Prompt: film poster, modern, realistic, 2022digital art, about end of Love Story, Very emotional poster, paint, Cinematic light& Shadow, Sad Lighting, Rule of Thirds, Symytry, Framing, no red, Very Attractive poster, All Artists,A Woman bids farewell to her dead husband in a cemetery,Digital Art ,Lonely,Love Story end ,Very Good Digital Art Look,Sunset,Tear,remnants of a tale,Minemal,Film Poster, goodbye forever,My love is no longer there,Tomb, Goodbye my love,nightmare,Platonic love,artistic composition,Framing,Rule of Thirds, Lights & Shadows Cinemitac, Behance,MidJourney, Cinematic**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-10](pair-mj-10-v2-1.webp)](pair-mj-10-v2-1.webp) | [![Nano Banana 3 output for pair mj-10](pair-mj-10-v3.webp)](pair-mj-10-v3.webp) |
| 1103 votes · 55.2% | 894 votes · 44.8% |

v2.1 win rate confidence interval: 53.0% - 57.4%

**Prompt: holographic Godzilla**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-14](pair-mj-14-v2-1.webp)](pair-mj-14-v2-1.webp) | [![Nano Banana 3 output for pair mj-14](pair-mj-14-v3.webp)](pair-mj-14-v3.webp) |
| 1212 votes · 55.0% | 992 votes · 45.0% |

v2.1 win rate confidence interval: 52.9% - 57.1%

**Prompt: beautiful painting of artist working together in a residency, by Monet, trending on artstation,**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-13](pair-mj-13-v2-1.webp)](pair-mj-13-v2-1.webp) | [![Nano Banana 3 output for pair mj-13](pair-mj-13-v3.webp)](pair-mj-13-v3.webp) |
| 1152 votes · 52.7% | 1036 votes · 47.3% |

v2.1 win rate confidence interval: 50.6% - 54.7%

**Prompt: Wong Ka Kui, oil painting, portrait, intricate complexity, rule of thirds, face by Artgerm, character concept, dramatic lighting, craig mullins, artbreeder, 8k, highly detailed and intricate, golden ratio, hypermaximalist, ornate, luxury, cinematic, octane, resolution beautifully detailed korea city trending on _artstation and pinterest**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-15](pair-mj-15-v2-1.webp)](pair-mj-15-v2-1.webp) | [![Nano Banana 3 output for pair mj-15](pair-mj-15-v3.webp)](pair-mj-15-v3.webp) |
| 1061 votes · 52.6% | 957 votes · 47.4% |

v2.1 win rate confidence interval: 50.4% - 54.7%

## Where Nano Banana 3 shines

Here are the votes where v3's confidence interval is above the 60% win rate.

**Prompt: from movie event horizon 1997, from movie tetsuo 1989, from movie virus 1999, hieronymous Bosch bird demon made of machine parts, hyper realistic**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-19](pair-mj-19-v2-1.webp)](pair-mj-19-v2-1.webp) | [![Nano Banana 3 output for pair mj-19](pair-mj-19-v3.webp)](pair-mj-19-v3.webp) |
| 254 votes · 12.3% | 1810 votes · 87.7% |

v3 confidence interval: 86.2% - 89.0%

**Prompt: A cuttlefish decorating a birthday cake.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 12](pair-12-v2-1.webp)](pair-12-v2-1.webp) | [![Nano Banana 3 output for pair 12](pair-12-v3.webp)](pair-12-v3.webp) |
| 316 votes · 14.1% | 1922 votes · 85.9% |

v3 confidence interval: 84.4% - 87.3%

**Prompt: Indiana Jones eating a quiche**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-23](pair-mj-23-v2-1.webp)](pair-mj-23-v2-1.webp) | [![Nano Banana 3 output for pair mj-23](pair-mj-23-v3.webp)](pair-mj-23-v3.webp) |
| 338 votes · 15.0% | 1912 votes · 85.0% |

v3 confidence interval: 83.4% - 86.4%

**Prompt: An armadillo conducting an orchestra.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 21](pair-21-v2-1.webp)](pair-21-v2-1.webp) | [![Nano Banana 3 output for pair 21](pair-21-v3.webp)](pair-21-v3.webp) |
| 342 votes · 15.2% | 1903 votes · 84.8% |

v3 confidence interval: 83.2% - 86.2%

**Prompt: A hedgehog blowing out birthday candles.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 03](pair-03-v2-1.webp)](pair-03-v2-1.webp) | [![Nano Banana 3 output for pair 03](pair-03-v3.webp)](pair-03-v3.webp) |
| 351 votes · 15.5% | 1909 votes · 84.5% |

v3 confidence interval: 82.9% - 85.9%

**Prompt: Steampunk Tim Burton Character Design**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-01](pair-mj-01-v2-1.webp)](pair-mj-01-v2-1.webp) | [![Nano Banana 3 output for pair mj-01](pair-mj-01-v3.webp)](pair-mj-01-v3.webp) |
| 388 votes · 18.2% | 1749 votes · 81.8% |

v3 confidence interval: 80.2% - 83.4%

**Prompt: vintage sharp full body of a zombie in metropolis movie anatomically correction and proportionally correct. Add some pink and blue into the photographs. Include laser eyes on the zombie. Render in unreal engine 5.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-28](pair-mj-28-v2-1.webp)](pair-mj-28-v2-1.webp) | [![Nano Banana 3 output for pair mj-28](pair-mj-28-v3.webp)](pair-mj-28-v3.webp) |
| 377 votes · 18.7% | 1639 votes · 81.3% |

v3 confidence interval: 79.5% - 82.9%

**Prompt: an illustration close-up portrait of a beautiful girl in-focus, cinematic style of art by Yoji Shinkawa,Ornate cavalry samurai, golden background, golden yellow, blues, Symmetrical artstation, indigo details, black details, hyperdetailed, 8k, beautiful lighting, artstation by James Jean, Moebius, cory loftis, craig mullins, rutkowski, Mucha, hyperdetailed, over the shoulder, close up, james jean, mucha, fractal, vibrant colors, rococo art, 8k resolution, clear shape, defined shape**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-27](pair-mj-27-v2-1.webp)](pair-mj-27-v2-1.webp) | [![Nano Banana 3 output for pair mj-27](pair-mj-27-v3.webp)](pair-mj-27-v3.webp) |
| 408 votes · 19.9% | 1641 votes · 80.1% |

v3 confidence interval: 78.3% - 81.8%

**Prompt: oni by Wes Anderson**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-20](pair-mj-20-v2-1.webp)](pair-mj-20-v2-1.webp) | [![Nano Banana 3 output for pair mj-20](pair-mj-20-v3.webp)](pair-mj-20-v3.webp) |
| 499 votes · 23.1% | 1659 votes · 76.9% |

v3 confidence interval: 75.1% - 78.6%

**Prompt: A rabbit repairing a bicycle wheel.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 18](pair-18-v2-1.webp)](pair-18-v2-1.webp) | [![Nano Banana 3 output for pair 18](pair-18-v3.webp)](pair-18-v3.webp) |
| 526 votes · 23.7% | 1690 votes · 76.3% |

v3 confidence interval: 74.4% - 78.0%

**Prompt: a flower inside the hot pot**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-18](pair-mj-18-v2-1.webp)](pair-mj-18-v2-1.webp) | [![Nano Banana 3 output for pair mj-18](pair-mj-18-v3.webp)](pair-mj-18-v3.webp) |
| 525 votes · 24.3% | 1638 votes · 75.7% |

v3 confidence interval: 73.9% - 77.5%

**Prompt: An axolotl rolling out pasta.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 11](pair-11-v2-1.webp)](pair-11-v2-1.webp) | [![Nano Banana 3 output for pair 11](pair-11-v3.webp)](pair-11-v3.webp) |
| 535 votes · 24.3% | 1663 votes · 75.7% |

v3 confidence interval: 73.8% - 77.4%

**Prompt: A gorilla icing a gingerbread house.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 01](pair-01-v2-1.webp)](pair-01-v2-1.webp) | [![Nano Banana 3 output for pair 01](pair-01-v3.webp)](pair-01-v3.webp) |
| 552 votes · 24.4% | 1711 votes · 75.6% |

v3 confidence interval: 73.8% - 77.3%

**Prompt: a beautiful painting of mandala ,water element, Sacred geometry , Eternals , noble ,Art Nouveau ,by Peter Mohrbacher, Pixar and Miyazaki Hayao**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-02](pair-mj-02-v2-1.webp)](pair-mj-02-v2-1.webp) | [![Nano Banana 3 output for pair mj-02](pair-mj-02-v3.webp)](pair-mj-02-v3.webp) |
| 521 votes · 24.7% | 1586 votes · 75.3% |

v3 confidence interval: 73.4% - 77.1%

**Prompt: donald trump, in the style of superhot**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-21](pair-mj-21-v2-1.webp)](pair-mj-21-v2-1.webp) | [![Nano Banana 3 output for pair mj-21](pair-mj-21-v3.webp)](pair-mj-21-v3.webp) |
| 548 votes · 25.2% | 1630 votes · 74.8% |

v3 confidence interval: 73.0% - 76.6%

**Prompt: A grizzly bear playing a tiny violin.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 06](pair-06-v2-1.webp)](pair-06-v2-1.webp) | [![Nano Banana 3 output for pair 06](pair-06-v3.webp)](pair-06-v3.webp) |
| 581 votes · 25.9% | 1664 votes · 74.1% |

v3 confidence interval: 72.3% - 75.9%

**Prompt: free to use clipart chicken drawn with only primary colors thick black outlines**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-24](pair-mj-24-v2-1.webp)](pair-mj-24-v2-1.webp) | [![Nano Banana 3 output for pair mj-24](pair-mj-24-v3.webp)](pair-mj-24-v3.webp) |
| 581 votes · 26.8% | 1587 votes · 73.2% |

v3 confidence interval: 71.3% - 75.0%

**Prompt: Entrance to a giant palace carved from a giant tree, Secret of mana tree,Yggdrasil, Dramatic lighting, Epic composition, Wide angle, by Miyazaki, Nausicaa Ghibli, Breath of The Wild,**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-05](pair-mj-05-v2-1.webp)](pair-mj-05-v2-1.webp) | [![Nano Banana 3 output for pair mj-05](pair-mj-05-v3.webp)](pair-mj-05-v3.webp) |
| 573 votes · 26.9% | 1558 votes · 73.1% |

v3 confidence interval: 71.2% - 75.0%

**Prompt: an alien city by Anders Zorn and Laura Muntz Lyall photorealistic and CGSociety**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-30](pair-mj-30-v2-1.webp)](pair-mj-30-v2-1.webp) | [![Nano Banana 3 output for pair mj-30](pair-mj-30-v3.webp)](pair-mj-30-v3.webp) |
| 595 votes · 27.6% | 1559 votes · 72.4% |

v3 confidence interval: 70.5% - 74.2%

**Prompt: A moose skateboarding down a ramp.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 14](pair-14-v2-1.webp)](pair-14-v2-1.webp) | [![Nano Banana 3 output for pair 14](pair-14-v3.webp)](pair-14-v3.webp) |
| 650 votes · 29.8% | 1528 votes · 70.2% |

v3 confidence interval: 68.2% - 72.0%

**Prompt: Boxed action figure of Amber in a suit, made in China, Cheap Chinese knock offs,, toys r us render 35mm**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-29](pair-mj-29-v2-1.webp)](pair-mj-29-v2-1.webp) | [![Nano Banana 3 output for pair mj-29](pair-mj-29-v3.webp)](pair-mj-29-v3.webp) |
| 658 votes · 30.4% | 1507 votes · 69.6% |

v3 confidence interval: 67.6% - 71.5%

**Prompt: A harbor seal playing table tennis.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 23](pair-23-v2-1.webp)](pair-23-v2-1.webp) | [![Nano Banana 3 output for pair 23](pair-23-v3.webp)](pair-23-v3.webp) |
| 683 votes · 31.2% | 1504 votes · 68.8% |

v3 confidence interval: 66.8% - 70.7%

**Prompt: An aardvark reading a newspaper.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 02](pair-02-v2-1.webp)](pair-02-v2-1.webp) | [![Nano Banana 3 output for pair 02](pair-02-v3.webp)](pair-02-v3.webp) |
| 687 votes · 31.3% | 1505 votes · 68.7% |

v3 confidence interval: 66.7% - 70.6%

**Prompt: A walrus playing chess.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 29](pair-29-v2-1.webp)](pair-29-v2-1.webp) | [![Nano Banana 3 output for pair 29](pair-29-v3.webp)](pair-29-v3.webp) |
| 700 votes · 31.4% | 1531 votes · 68.6% |

v3 confidence interval: 66.7% - 70.5%

**Prompt: A wood duck sorting buttons by color.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 25](pair-25-v2-1.webp)](pair-25-v2-1.webp) | [![Nano Banana 3 output for pair 25](pair-25-v3.webp)](pair-25-v3.webp) |
| 691 votes · 31.5% | 1504 votes · 68.5% |

v3 confidence interval: 66.5% - 70.4%

**Prompt: velociraptor dinosaur in prehistoric landscape photo realistic rendering**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-11](pair-mj-11-v2-1.webp)](pair-mj-11-v2-1.webp) | [![Nano Banana 3 output for pair mj-11](pair-mj-11-v3.webp)](pair-mj-11-v3.webp) |
| 673 votes · 31.9% | 1439 votes · 68.1% |

v3 confidence interval: 66.1% - 70.1%

**Prompt: A flamingo playing hopscotch.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 26](pair-26-v2-1.webp)](pair-26-v2-1.webp) | [![Nano Banana 3 output for pair 26](pair-26-v3.webp)](pair-26-v3.webp) |
| 714 votes · 32.5% | 1486 votes · 67.5% |

v3 confidence interval: 65.6% - 69.5%

**Prompt: A capybara building a sandcastle.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 22](pair-22-v2-1.webp)](pair-22-v2-1.webp) | [![Nano Banana 3 output for pair 22](pair-22-v3.webp)](pair-22-v3.webp) |
| 746 votes · 33.8% | 1459 votes · 66.2% |

v3 confidence interval: 64.2% - 68.1%

**Prompt: A frog playing the accordion.**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair 17](pair-17-v2-1.webp)](pair-17-v2-1.webp) | [![Nano Banana 3 output for pair 17](pair-17-v3.webp)](pair-17-v3.webp) |
| 748 votes · 34.1% | 1445 votes · 65.9% |

v3 confidence interval: 63.9% - 67.8%

**Prompt: hyperrealistic photo of a frog sitting next to a signpost with WEDNESDAY written on it, cinematic, ambient light**

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Nano Banana 2.1 output for pair mj-22](pair-mj-22-v2-1.webp)](pair-mj-22-v2-1.webp) | [![Nano Banana 3 output for pair mj-22](pair-mj-22-v3.webp)](pair-mj-22-v3.webp) |
| 749 votes · 34.6% | 1415 votes · 65.4% |

v3 confidence interval: 63.4% - 67.4%

## Conclusion

One surprising thing about many of these image pairs is how similar they are. Often, you'll see roughly the same image, for no real reason. A fun example of this that isn't above is "cockatoo juggling three oranges", where the birds look exactly alike and both juggle 4 oranges:

| Nano Banana v2.1 | Nano Banana v3 |
|:---:|:---:|
| [![Cockatoo juggling oranges, generated by Nano Banana v2.1](pair-16-v2-1.webp)](pair-16-v2-1.webp) | [![Cockatoo juggling oranges, generated by Nano Banana v3](pair-16-v3.webp)](pair-16-v3.webp) |
| 900 votes · 41.1% | 1291 votes · 58.9% |

v2.1 win rate confidence interval: 39.0% - 43.2%

In terms of differences, v3 seems to be moving towards more realistic photos with less background blur.

A direction v3 doesn't seem to be moving is dramatically more intelligence. You can see this in the image pair with the second-highest win rate for v2.1 (shoebill hula-hooping) where v3 clearly got the physics wrong. "macaque rolling a bowling ball" has a similar issue with v3 where the monkey is rolling the ball in the right direction in v2.1 but not v3.

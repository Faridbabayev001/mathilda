---
title: "What is probability"
description: "Coin flips settle towards 1/2"
tags: [probability]
order: 4
---

When you flip a coin, you cannot know in advance whether it lands heads. But flip it many times and a pattern appears:
about half the flips are heads. **Probability** expresses how likely an event is, as a number from $0$ to $1$.

- $P = 0$: the event is impossible (rolling a $7$ on a die);
- $P = 1$: the event is certain (rolling a number less than $7$);
- $P = \frac12$: as likely as not (heads on a coin).

## Relative frequency

Repeat an experiment $n$ times and count the $k$ times the event happens. The ratio $\frac{k}{n}$ is the **relative
frequency**.

::manim{scene="CoinFlips"}

In the video the coin is flipped $400$ times. In the first $10$ flips there are $7$ heads: a ratio of $0.7$, far from
$\frac12$. As the flips pile up the curve calms down and stays around $\frac12$. The probability is this value the
frequency settles at.

## Complementary event

The probability that an event does not happen:

$$P(\bar A) = 1 - P(A)$$

For example, if the chance of rain is $30\%$, the chance of no rain is $70\%$.

## Probability and prediction

Probability does not tell you the outcome of a single trial: $\frac12$ does not promise heads on the next flip. It says
what happens over many repetitions. A coin has no "memory": even after $7$ heads in a row, the next flip is heads with
probability $\frac12$.

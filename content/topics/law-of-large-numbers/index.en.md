---
title: "Law of large numbers"
description: "The running average flattens out"
tags: [probability]
order: 8
---

Roll a die, write down the results, and after each roll compute the **average** so far. At first it jumps around a lot.
But as the rolls pile up, the average calms down and approaches one number.

::manim{scene="RunningAverage"}

That number is the **expected value**, the average of the outcomes weighted by their probabilities:

$$E = 1 \cdot \tfrac16 + 2 \cdot \tfrac16 + \ldots + 6 \cdot \tfrac16 = \frac{1 + 2 + 3 + 4 + 5 + 6}{6} = 3.5$$

In the video the average is $2.8$ after $10$ rolls, $3.65$ after $100$ and $3.47$ after $600$. Three more experiments
take different routes but end up in the same place.

## The law

When an experiment is repeated many times independently, the average of the results approaches the expected value. The
same holds for relative frequency: the share of heads approaches $\frac12$.

## What it does not say

The law promises no "compensation". If there have been many sixes, the die does not "try" to roll fewer sixes from now
on. The average converges because new rolls **dilute** old deviations, not because they correct them. The opposite
belief is called the "gambler's fallacy".

## Where it works

An insurance company cannot know what will happen to one person, but for thousands of customers it predicts the
average loss accurately. A casino may lose a single game, but over millions of games its profit is all but guaranteed.

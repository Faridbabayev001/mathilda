---
title: "Independent events"
description: "A tree diagram; probabilities multiply"
tags: [probability]
order: 6
---

Two events are **independent** if one happening does not change the probability of the other. For example, the coin
does not affect the die.

## Multiplication rule

The probability that two independent events both happen is the product of their probabilities:

$$P(A \cap B) = P(A) \cdot P(B)$$

## Tree diagram

First a coin is flipped ($A$: heads, $P = \frac12$), then a die is rolled ($B$: a $6$, $P = \frac16$). Each branch of the
tree carries a probability. The probability at the end of a path is the **product** of the probabilities along it.

::manim{scene="TreeDiagram"}

- Heads and $6$: $\frac12 \cdot \frac16 = \frac{1}{12}$.
- Heads and not $6$: $\frac12 \cdot \frac56 = \frac{5}{12}$.

The probabilities of all the paths add up to $1$: something is bound to happen.

## "At least once"

For such questions the complement is handy. Roll a die $4$ times; the probability of at least one $6$ is

$$1 - \left(\frac56\right)^4 \approx 1 - 0.48 = 0.52$$

## Dependent events

If balls are drawn from a bag **without putting them back**, the second draw depends on the first. Then the
probabilities on the second branches change, and conditional probability is needed.

---
title: "Classical probability"
description: "The 6×6 grid of two dice"
tags: [probability]
order: 5
---

If all outcomes of an experiment are **equally likely**, probability can be found by counting:

$$P(A) = \frac{m}{n} = \frac{\text{number of favourable outcomes}}{\text{number of all outcomes}}$$

## Two dice

Roll two dice. Each die has $6$ outcomes, so the pair has $6 \cdot 6 = 36$. It is handy to lay them out as a $6 \times 6$
grid: the row is the first die, the column the second, and each cell holds the sum.

::manim{scene="TwoDiceGrid"}

- A sum of $7$: $(1,6), (2,5), (3,4), (4,3), (5,2), (6,1)$, that is $6$ cells. $P = \frac{6}{36} = \frac16$.
- A sum of $10$: $(4,6), (5,5), (6,4)$, just $3$ cells. $P = \frac{3}{36} = \frac{1}{12}$.

$7$ is the most likely sum: it fills the longest diagonal of the grid. $2$ and $12$ are the least likely, $\frac{1}{36}$
each.

## Careful: outcomes must be equally likely

"The sum is either $2$ or not $2$, so the probability is $\frac12$" is wrong: these two outcomes are not equally likely.
To count correctly, always break the experiment down into equally likely outcomes. Here $(1,2)$ and $(2,1)$ are
different outcomes.

## Another example

A bag holds $3$ red and $5$ blue balls. The probability that a ball drawn at random is red is $\frac{3}{8}$.

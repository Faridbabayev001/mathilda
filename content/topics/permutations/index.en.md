---
title: "Permutations"
description: "n! orderings of coloured balls"
tags: [discrete mathematics]
order: 3
---

In how many ways can $n$ different objects be put in a row? Each such arrangement is a **permutation**.

## Counting

The first place can hold any of the $n$ objects, the second any of the remaining $n - 1$, and so on. By the counting
principle:

$$P_n = n \cdot (n-1) \cdot \ldots \cdot 2 \cdot 1 = n!$$

$n!$ is read "$n$ factorial". By convention $0! = 1$.

::manim{scene="OrderingBalls"}

In the video $3$ balls are placed into three slots: $3 \cdot 2 \cdot 1 = 6$ ways. A fourth ball can go into $4$ places
in each of these $6$ rows: $4! = 4 \cdot 3! = 24$.

## Factorials grow very fast

| $n$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $10$ |
|---|---|---|---|---|---|---|---|
| $n!$ | $1$ | $2$ | $6$ | $24$ | $120$ | $720$ | $3\,628\,800$ |

A deck of $52$ cards has $52! \approx 8 \cdot 10^{67}$ orderings. The exact order of a well-shuffled deck has almost
certainly never occurred before in history.

## Examples

- $5$ books can be arranged on a shelf in $5! = 120$ ways.
- The order of the top three among $8$ runners: $8 \cdot 7 \cdot 6 = 336$ options. This is an **arrangement** (partial
  permutation): $A_n^k = \frac{n!}{(n-k)!}$.

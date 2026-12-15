---
title: "Exponential function"
description: "How doubling overtakes linear growth"
tags: [algebra]
order: 22
---

An **exponential function** has the form $y = a^x$ ($a > 0$, $a \ne 1$). Here the variable is in the exponent.
That small difference has a huge effect.

## Two kinds of growth

- **Linear** growth $y = 2x$: the same number is **added** at each step: $2, 4, 6, 8, 10, 12$.
- **Exponential** growth $y = 2^x$: each step **multiplies** by the same number: $2, 4, 8, 16, 32, 64$.

At first they keep pace, but doubling soon overtakes linear growth and runs away from it.

::manim{scene="DoublingVsLinear"}

## Properties of the graph

- It always passes through $(0, 1)$, because $a^0 = 1$.
- It is always positive: $a^x > 0$.
- It increases when $a > 1$ and decreases when $0 < a < 1$.
- On one side it approaches the $x$-axis but never touches it.

## In real life

If a bacteria colony doubles every hour, after $10$ hours it is $2^{10} = 1024$ times larger. Compound interest,
population growth and radioactive decay are also described by exponential functions.

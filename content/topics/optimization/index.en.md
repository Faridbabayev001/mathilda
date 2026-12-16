---
title: "Optimization"
description: "A box folded from a sheet; its volume curve"
tags: [calculus]
order: 11
---

One of the most useful applications of the derivative is **optimization**: finding the most, the least, the cheapest,
the best.

## The problem

We make an open box from a $6 \times 6$ square of cardboard: cut squares of side $x$ from the corners and fold the
sides up. What $x$ gives the largest volume?

The base of the box is a square with side $6 - 2x$ and the height is $x$:

$$V(x) = x\,(6 - 2x)^2, \qquad 0 < x < 3$$

::manim{scene="FoldedBox"}

In the video $x$ changes and the volume curve is drawn. With a small $x$ the box is too shallow; with a large $x$ the
base is too small. The best value lies in between.

## Solution

$$V'(x) = (6 - 2x)^2 - 4x(6 - 2x) = (6 - 2x)(6 - 6x) = 0$$

The roots are $x = 3$ (no box at all) and $x = 1$. At $x = 1$, $V'$ changes sign from $+$ to $-$, so it is a
**maximum**: $V(1) = 1 \cdot 4^2 = 16$.

## Largest and smallest value on an interval

A continuous function on $[a,\,b]$ takes its largest and smallest values either at **critical points** ($f' = 0$) or
at the **endpoints**. So:

1. Find the critical points inside the interval.
2. Compute the function at these points and at the endpoints.
3. Pick the largest and the smallest of these values.

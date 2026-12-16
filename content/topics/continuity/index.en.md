---
title: "Continuity"
description: "A graph drawn without lifting the pen; jumps and holes"
tags: [calculus]
order: 3
---

In plain words: a function is continuous if you can draw its graph **without lifting the pen** from the paper.

## Definition

A function $f$ is **continuous at** a point $a$ if

$$\lim_{x \to a} f(x) = f(a)$$

This one equation packs three conditions: $f(a)$ is defined, the limit exists, and the two are equal.

::manim{scene="PenAndJumps"}

## Kinds of discontinuity

The video shows three graphs:

1. A **continuous** graph: the pen goes through in one stroke.
2. A **jump**: the left and right limits differ, and the pen has to jump. A taxi fare that rises suddenly at every
   kilometre is an example.
3. A **removable discontinuity (a hole)**: the limit exists, but $f(a)$ is missing or sits somewhere else.
   $\frac{x^2 - 1}{x - 1}$ at $x = 1$ is like this.

A function can also run off to infinity: $\frac{1}{x}$ breaks at $x = 0$.

## Continuous functions

Polynomials, $\sin x$, $\cos x$ and $a^x$ are continuous everywhere. Sums, products and compositions of continuous
functions are continuous; a quotient is continuous wherever its denominator is not zero.

## Intermediate value theorem

If $f$ is continuous on $[a,\,b]$ and $f(a) < 0 < f(b)$, then there is a $c$ in between with $f(c) = 0$. A pen moving
from below to above must cross the $x$-axis. This idea is used to find roots of equations approximately.

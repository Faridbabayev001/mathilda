---
title: "Limit of a sequence"
description: "The terms pile up inside an ε-band"
tags: [calculus]
order: 1
---

A **sequence** is a numbered list of numbers: $a_1, a_2, a_3, \ldots$ For example,

$$a_n = 1 + \frac{(-1)^n}{n}: \qquad 0,\ 1.5,\ 0.67,\ 1.25,\ 0.8,\ \ldots$$

The terms jump above and below $1$, but they get closer and closer to it. We say the **limit** of the sequence is $1$:

$$\lim_{n\to\infty} a_n = 1$$

## What does "closer and closer" mean?

Take any band, however narrow: from $1 - \varepsilon$ to $1 + \varepsilon$. If the limit is $1$, then **from some
index $N$ on**, every term stays inside the band:

$$|a_n - 1| < \varepsilon \quad \text{for all } n \ge N$$

::manim{scene="TermsPileUp"}

In the video we first take $\varepsilon = 0.25$: from $N = 5$ on, all the points are inside the band. Narrowing it to
$\varepsilon = 0.08$ makes $N$ larger ($N = 13$), but there still is one. However narrow the band, such an $N$ always
exists: that is the definition of a limit.

## Examples

- $\frac{1}{n} \to 0$, $\frac{n}{n+1} \to 1$, $\left(\frac12\right)^n \to 0$.
- The sequence $a_n = (-1)^n$ has no limit: its terms keep jumping between $-1$ and $1$.
- $a_n = n^2$ goes to infinity and has no finite limit.

## Rules

If the limits exist, they can be added, multiplied and (when the denominator is not zero) divided:
$\lim (a_n + b_n) = \lim a_n + \lim b_n$, and so on. For example,
$\lim \frac{3n + 1}{n} = \lim\left(3 + \frac1n\right) = 3$.

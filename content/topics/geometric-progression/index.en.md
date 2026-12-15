---
title: "Geometric progression"
description: "1/2 + 1/4 + 1/8 + … = 1"
tags: [algebra]
order: 26
---

In a **geometric progression** each term is the previous one multiplied by the same number. That number is the
**common ratio** $q$ (often written $r$).

$$3,\; 6,\; 12,\; 24,\; \dots \quad (q = 2) \qquad\qquad 1,\; \tfrac12,\; \tfrac14,\; \tfrac18,\; \dots \quad \left(q = \tfrac12\right)$$

## The n-th term and the sum

$$b_n = b_1 \cdot q^{\,n-1}, \qquad S_n = b_1 \cdot \frac{q^n - 1}{q - 1} \quad (q \ne 1)$$

For example, $1 + 2 + 4 + \dots + 512$ ($10$ terms): $S_{10} = \frac{2^{10} - 1}{2 - 1} = 1023$.

## An infinite sum

Can infinitely many numbers add up to something finite? Take a square with side $1$:

- Colour half of it: $\frac12$.
- Then half of what is left: $\frac14$.
- Then half of what is left again: $\frac18$, and so on.

At each step the empty part is halved, but we never go outside the square. The coloured area gets as close to
$1$ as we like:

$$\frac12 + \frac14 + \frac18 + \frac1{16} + \dots = 1$$

::manim{scene="HalvesFillSquare"}

## The formula

When $|q| < 1$, the sum of an infinite geometric progression is:

$$S = \frac{b_1}{1 - q}$$

Check: $b_1 = \frac12$, $q = \frac12$: $S = \frac{1/2}{1/2} = 1$.

---
title: "√2 is irrational"
description: "The diagonal of the unit square"
tags: [number theory]
order: 7
---

By the Pythagorean theorem, the diagonal of a square with side $1$ is $\sqrt{1^2 + 1^2} = \sqrt2 \approx 1.414$. This is
a real point on the number line: just swing the diagonal down onto it.

::manim{scene="Diagonal"}

But $\sqrt2$ cannot be written exactly as **any fraction**. Such numbers are called **irrational**.

## Proof by contradiction

Suppose $\sqrt2 = \frac{p}{q}$ with the fraction in lowest terms, so $p$ and $q$ have no common divisor.

1. Square both sides: $p^2 = 2q^2$. So $p^2$ is even, and then $p$ is even too: $p = 2k$.
2. Substitute: $4k^2 = 2q^2$, so $q^2 = 2k^2$. So $q$ is even as well.
3. Both $p$ and $q$ are divisible by $2$. That **contradicts** the fraction being in lowest terms.

So the assumption is false: $\sqrt2 \notin \mathbb{Q}$.

## History

Legend says this discovery shook the Pythagoreans, who believed everything could be expressed as a ratio of whole
numbers. The side and the diagonal of a square have no common unit of measure.

## Other irrational numbers

The same method proves that $\sqrt3$, $\sqrt5$ and, in general, the root of any number that is not a perfect square are
irrational. $\pi$ and $e$ are irrational too, but those proofs are harder.

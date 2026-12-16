---
title: "Pascal's triangle and the binomial theorem"
description: "Every number is the sum of the two above it"
tags: [discrete mathematics]
order: 5
---

**Pascal's triangle** is built like this: $1$s along the edges, and every number inside is the sum of the two numbers
above it.

::manim{scene="PathsAndCoefficients"}

The $k$-th number of row $n$ (both counted from $0$) is $\binom{n}{k}$, written $C_n^k$ in the video. For example, row
$4$ is $1,\ 4,\ 6,\ 4,\ 1$.

## Paths

Each number is also the number of paths from the top down to it, stepping left or right at each row. To reach the
middle of row $4$, $2$ of the $4$ steps must go right: $\binom{4}{2} = 6$ paths. This also explains the addition rule:
you can only arrive from the two neighbours above.

## The binomial theorem

When you expand $(a + b)^n$, the coefficients are row $n$ of the triangle:

$$(a + b)^4 = a^4 + 4a^3b + 6a^2b^2 + 4ab^3 + b^4$$

Why: in the product $(a+b)(a+b)(a+b)(a+b)$, getting $a^2b^2$ means picking $b$ from $2$ of the $4$ brackets:
$\binom{4}{2} = 6$ ways. In general:

$$(a + b)^n = \sum_{k=0}^{n} \binom{n}{k}\, a^{n-k} b^k$$

## Nice properties

- Each row adds up to $2^n$: $1 + 4 + 6 + 4 + 1 = 16$ (put $a = b = 1$).
- The triangle is symmetric: $\binom{n}{k} = \binom{n}{n-k}$.
- $(1.01)^{10} \approx 1 + 10 \cdot 0.01 + 45 \cdot 0.0001 = 1.1045$.

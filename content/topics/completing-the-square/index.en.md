---
title: "Completing the square"
description: "Filling in the missing corner of a square"
tags: [algebra]
order: 14
---

Can $x^2 + 6x$ be written as $(x + \text{number})^2$? A picture makes it easy to see.

## The geometric idea

- $x^2$ is a square with side $x$.
- $6x$ is a strip $6$ wide. Split it into two equal halves, $3x$ and $3x$.
- Put one half to the right of the square and the other on top.

The result is almost a square with side $x + 3$; only the top-right corner, a small $3 \times 3 = 9$ square, is
missing. So:

$$x^2 + 6x = (x + 3)^2 - 9$$

::manim{scene="MissingCorner"}

## The general rule

Take half of the coefficient of $x$ and square it:

$$x^2 + px = \left(x + \frac{p}{2}\right)^2 - \left(\frac{p}{2}\right)^2$$

## Solving an equation

The equation $x^2 + 6x = 16$:

$$(x+3)^2 - 9 = 16 \;\Rightarrow\; (x+3)^2 = 25 \;\Rightarrow\; x + 3 = \pm 5$$

So $x = 2$ or $x = -8$. The quadratic formula itself is derived exactly this way.

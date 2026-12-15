---
title: "Vieta's formulas"
description: "The sum and product of the roots are tied to the coefficients"
tags: [algebra]
order: 16
---

If a quadratic equation has roots $x_1$ and $x_2$, it can be written as:

$$(x - x_1)(x - x_2) = x^2 - (x_1 + x_2)\,x + x_1 x_2$$

Comparing this with $x^2 - px + q = 0$ gives **Vieta's formulas**:

$$x_1 + x_2 = p, \qquad x_1 \cdot x_2 = q$$

So the **sum** of the roots is the coefficient of $x$ with its sign flipped, and the **product** is the constant
term.

::manim{scene="RootsSumProduct"}

In the video the roots slide along the axis, the parabola follows them, and the sum and product update at once.
Decimals in the video are written with a comma.

## The general case

For $ax^2 + bx + c = 0$:

$$x_1 + x_2 = -\frac{b}{a}, \qquad x_1 x_2 = \frac{c}{a}$$

## What is it good for?

**Guessing roots.** $x^2 - 5x + 6 = 0$: the two numbers with sum $5$ and product $6$ are $2$ and $3$.

**Building an equation from its roots.** The equation with roots $-1$ and $4$ is $x^2 - 3x - 4 = 0$, because
$-1 + 4 = 3$ and $(-1) \cdot 4 = -4$.

**Knowing the signs.** If the product is negative, the roots have opposite signs.

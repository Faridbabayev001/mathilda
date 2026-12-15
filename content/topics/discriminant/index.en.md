---
title: "Discriminant"
description: "The sign of D tells how many roots a quadratic equation has"
tags: [algebra]
order: 15
---

The roots of the quadratic equation $ax^2 + bx + c = 0$ are the points where the parabola $y = ax^2 + bx + c$
**crosses** the $x$-axis. The parabola can cross the axis twice, touch it once, or stay entirely above (or
below) it.

## The discriminant

One number tells which case happens:

$$D = b^2 - 4ac$$

| $D$ | Number of roots | Parabola |
|---|---|---|
| $D > 0$ | $2$ | crosses the axis twice |
| $D = 0$ | $1$ | touches the axis |
| $D < 0$ | $0$ | never reaches the axis |

::manim{scene="ThreeCases"}

In the video, the parabola $y = x^2 - 2x + c$ rises as $c$ changes:

- $c = -3$: $D = 4 + 12 = 16 > 0$, roots $-1$ and $3$.
- $c = 1$: $D = 4 - 4 = 0$, a single root $x = 1$.
- $c = 3$: $D = 4 - 12 = -8 < 0$, no real roots.

## The quadratic formula

When $D \ge 0$:

$$x = \frac{-b \pm \sqrt{D}}{2a}$$

The $\pm$ gives the two roots; when $D = 0$ they coincide. When $D < 0$ we cannot take the square root of a
negative number, so there are no real roots.

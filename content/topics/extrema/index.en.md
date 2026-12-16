---
title: "Monotonicity and extrema"
description: "The sign of f′ decides up or down"
tags: [calculus]
order: 9
---

The derivative is the slope of the tangent, so its **sign** tells you which way the graph goes:

- on an interval where $f'(x) > 0$ the function is **increasing**;
- on an interval where $f'(x) < 0$ the function is **decreasing**.

::manim{scene="SignOfDerivative"}

The video shows $f(x) = \frac12(x^3 - 3x)$ with its derivative $f'(x) = \frac32(x^2 - 1)$ underneath. Where the
derivative is positive (green) the graph rises; where it is negative (red) the graph falls.

## Extrema

A point where the function switches from increasing to decreasing is a **maximum**; from decreasing to increasing, a
**minimum**. At these points the tangent is horizontal:

$$f'(x) = 0$$

In the video these are $x = -1$ (maximum) and $x = 1$ (minimum).

Careful: $f'(x) = 0$ is not enough for an extremum. For $f(x) = x^3$, $f'(0) = 0$, yet the function increases
everywhere. What matters is that the derivative **changes sign**.

## Algorithm

1. Find $f'(x)$.
2. Solve $f'(x) = 0$ (and find the points where $f'$ does not exist).
3. Find the sign of $f'$ on the intervals between these points.
4. A change from $+$ to $-$ is a maximum; from $-$ to $+$, a minimum.

**Example.** $f(x) = x^2 - 4x + 1$: $f'(x) = 2x - 4 = 0 \Rightarrow x = 2$. To the left $f' < 0$, to the right
$f' > 0$, so $x = 2$ is a minimum, with $f(2) = -3$.

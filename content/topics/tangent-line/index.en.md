---
title: "Equation of the tangent line"
description: "The line that best matches the curve near a point"
tags: [calculus]
order: 8
---

The tangent to the graph of $y = f(x)$ at $x = a$ is the line through that point with slope $f'(a)$:

$$y = f(a) + f'(a)\,(x - a)$$

## Why this line?

Zoom in on the graph around the point of tangency. The curve gradually straightens out and merges with the tangent.
Near that point, the tangent is the line that describes the curve **best**.

::manim{scene="ZoomIn"}

## Example

$f(x) = \frac13 x^3 - x + 1$, $a = 1.5$.

1. $f(1.5) = 1.125 - 1.5 + 1 = 0.625$.
2. $f'(x) = x^2 - 1$, so $f'(1.5) = 1.25$.
3. $y = 0.625 + 1.25(x - 1.5) = 1.25x - 1.25$.

## Approximation

Because the tangent hugs the curve nearby, it can be used to approximate values:

$$f(a + h) \approx f(a) + f'(a)\,h$$

**Example.** For $\sqrt{x}$ at $a = 4$: $\sqrt{4.1} \approx 2 + \frac{1}{2 \cdot 2} \cdot 0.1 = 2.025$. The exact value
is $2.0248\ldots$

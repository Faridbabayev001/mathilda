---
title: "Chain rule"
description: "Rates multiply, like gears"
tags: [calculus]
order: 7
---

Functions like $y = \sin(x^2)$ are **composite**: first compute $u = x^2$, then $y = \sin u$. Their derivative comes
from the chain rule:

$$\frac{dy}{dx} = \frac{dy}{du} \cdot \frac{du}{dx}$$

## Gears

Picture three gears. When the first gear ($x$) turns once, the second ($u$) turns three times: $\frac{du}{dx} = 3$.
When the second turns once, the third ($y$) turns twice: $\frac{dy}{du} = 2$. So the third gear turns
$3 \cdot 2 = 6$ times as fast as the first.

::manim{scene="Gears"}

Rates of change **multiply**. That is what the chain rule says.

## As a formula

$$\big(f(g(x))\big)' = f'(g(x)) \cdot g'(x)$$

"The derivative of the outer function (with the inside left alone) times the derivative of the inner function."

## Examples

- $\left(\sin x^2\right)' = \cos x^2 \cdot 2x$.
- $\left((3x + 1)^5\right)' = 5(3x + 1)^4 \cdot 3 = 15(3x + 1)^4$.
- $\left(e^{-x^2}\right)' = e^{-x^2} \cdot (-2x)$.
- $\left(\sqrt{1 + x^2}\right)' = \frac{1}{2\sqrt{1 + x^2}} \cdot 2x = \frac{x}{\sqrt{1 + x^2}}$.

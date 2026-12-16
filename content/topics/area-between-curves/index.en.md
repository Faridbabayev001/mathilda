---
title: "Area between curves"
description: "Vertical strips between two graphs"
tags: [calculus]
order: 16
---

The region between two graphs can also be cut into thin **vertical strips**. Where $f(x) \ge g(x)$, a strip has
height $f(x) - g(x)$ and width $dx$. Adding up the strips:

$$S = \int_a^b \big(f(x) - g(x)\big)\,dx$$

The formula does not care whether the region is above or below the $x$-axis: only "upper curve minus lower curve"
matters.

::manim{scene="VerticalStrips"}

## Example

The area between the parabola $f(x) = 4x - x^2$ and the line $g(x) = x$.

1. **Intersection points**: $4x - x^2 = x \Rightarrow x(3 - x) = 0 \Rightarrow x = 0$, $x = 3$.
2. **Which one is on top?** At $x = 1$, for example, $f(1) = 3 > g(1) = 1$, so the parabola is on top.
3. **Integral**:

$$S = \int_0^3 (3x - x^2)\,dx = \left(\frac{3x^2}{2} - \frac{x^3}{3}\right)\Big|_0^3 = \frac{27}{2} - 9 = 4.5$$

## Careful

If the curves cross several times, the one on top changes. Then split the interval at the intersection points and
compute each piece separately.

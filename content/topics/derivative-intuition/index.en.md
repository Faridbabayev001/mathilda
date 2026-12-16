---
title: "Intuition for the derivative"
description: "A secant turns into the tangent; the slope function"
tags: [calculus]
order: 4
---

A car's speedometer shows its **instantaneous speed**. But speed is "distance divided by time", and in a single
instant there is neither distance nor time. The derivative resolves this puzzle.

## From secant to tangent

Take two points on the graph of $y = f(x)$: $P$ at $x$ and $Q$ at $x + \Delta x$. The slope of the **secant** through
them is the average rate of change:

$$\frac{\Delta y}{\Delta x} = \frac{f(x + \Delta x) - f(x)}{\Delta x}$$

Now slide $Q$ towards $P$ ($\Delta x \to 0$). The secant turns into the **tangent**, and its slope becomes the
**derivative**:

$$f'(x) = \lim_{\Delta x \to 0} \frac{f(x + \Delta x) - f(x)}{\Delta x}$$

::manim{scene="SecantToTangent"}

In the video, for $f(x) = \frac12 x^2$ at $x = 1$, the slope of the secant approaches $1$ as $\Delta x$ shrinks:
$f'(1) = 1$. Then the tangent slides along the graph and its slope is recorded below, point by point. The new
function you get, $f'(x) = x$, is the derivative.

## What the derivative means

- **Geometrically**: the slope of the tangent. Where $f' > 0$ the graph rises; where $f' < 0$ it falls.
- **Physically**: the instantaneous rate of change. If the distance is $s(t)$, the velocity is $v(t) = s'(t)$.

**Example.** A stone falls $s(t) = 5t^2$ metres. At $t = 2$ s its speed is $s'(2) = 10 \cdot 2 = 20$ m/s.

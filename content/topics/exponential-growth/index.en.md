---
title: "Exponential growth and decay"
description: "The rate is proportional to the amount"
tags: [differential equations]
order: 2
---

In many processes, the more there is of something, the faster it changes. The more bacteria there are, the more new
bacteria appear each minute; the more radioactive atoms there are, the more of them decay each second. This is the
simplest differential equation:

$$y' = ky$$

Here $k$ is a constant: $k > 0$ means growth, $k < 0$ means decay.

## The solution

The function whose derivative is proportional to itself is the exponential:

$$y = y_0\, e^{kt}$$

Here $y_0 = y(0)$ is the starting amount. Check: $y' = k \cdot y_0 e^{kt} = ky$.

::manim{scene="RateProportional"}

In the video $k \approx 0.35$. As the point moves along the curve, both the height and the slope of the tangent
change, but their ratio $\dfrac{y'}{y}$ stays $0.35$. As a result $y$ doubles every $2$ units of time:
$1 \to 2 \to 4 \to 8$. Flip the sign of $k$ and the curve falls like a mirror image, halving every $2$ units.

## Doubling time and half-life

The condition $e^{kT} = 2$ gives the doubling time:

$$T = \frac{\ln 2}{k} \approx \frac{0.69}{k}$$

For decay the same time is called the **half-life**: the amount halves again and again.

## Examples

- **Bacteria.** If their number doubles every $20$ minutes, in $2$ hours it grows $2^6 = 64$ times.
- **Radiocarbon dating.** The half-life of carbon-$14$ is about $5730$ years. If only $\dfrac{1}{4}$ of it is left in a
  sample, about $2 \cdot 5730 = 11\,460$ years have passed.
- **Interest.** With $5\%$ continuous yearly growth, $y' = 0.05y$, and money doubles in $\dfrac{0.69}{0.05} \approx 14$
  years.
- **Cooling.** The difference between the temperature of tea and the room temperature decays exponentially.

In real life growth does not go on forever: resources run out and growth slows down. That is described by more
complex (logistic) equations.

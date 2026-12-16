---
title: "Radians"
description: "The radius wrapped around the circle: the natural unit for angles"
tags: [trigonometry]
order: 3
---

Degrees are a historical choice: splitting the circle into $360$ parts goes back to Babylon. In mathematics it is
more convenient to measure angles in a natural unit, the **radian**.

## Definition

Take the radius of a circle and bend it onto the circle. The central angle that cuts off an arc as long as the
radius is **1 radian**.

::manim{scene="RadiusWrapped"}

The circumference is $2\pi r$, so $2\pi \approx 6.28$ radii fit around the circle: six whole radii and a little more.
That is what the video shows. Therefore

$$360^\circ = 2\pi, \qquad 180^\circ = \pi, \qquad 1 \text{ rad} = \frac{180^\circ}{\pi} \approx 57.3^\circ$$

## Converting

- Degrees to radians: multiply by $\pi$ and divide by $180$. $60^\circ = \frac{60\pi}{180} = \frac{\pi}{3}$.
- Radians to degrees: multiply by $180$ and divide by $\pi$. $\frac{3\pi}{4} = \frac{3 \cdot 180^\circ}{4} = 135^\circ$.

| Degrees | $30^\circ$ | $45^\circ$ | $60^\circ$ | $90^\circ$ | $180^\circ$ | $270^\circ$ |
|---|---|---|---|---|---|---|
| Radians | $\frac{\pi}{6}$ | $\frac{\pi}{4}$ | $\frac{\pi}{3}$ | $\frac{\pi}{2}$ | $\pi$ | $\frac{3\pi}{2}$ |

## Why radians?

In radians the arc length is simply $l = r\theta$ and the area of a sector is $S = \frac12 r^2\theta$. The
approximation $\sin x \approx x$ for small angles and the derivative rules only look this simple in radians too.
That is why the $x$-axis of trigonometric graphs is measured in radians.

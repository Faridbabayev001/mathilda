---
title: "Unit circle"
description: "A point goes round the circle; sin and cos are its coordinates"
tags: [trigonometry]
order: 2
---

In a right triangle, sine and cosine only make sense for acute angles. To define them for **any** angle we use the
**unit circle**: the circle of radius $1$ centred at the origin.

## Definition

Rotate the point $(1,\,0)$ counter-clockwise by the angle $\theta$. The point $P$ you land on has coordinates

$$P = (\cos\theta,\ \sin\theta)$$

So **cosine is the $x$-coordinate** of the point and **sine is the $y$-coordinate**.

::manim{scene="RotatingPoint"}

In the video the blue segment is $\cos\theta$ and the green segment is $\sin\theta$. For an acute $\theta$ they are
the legs of a right triangle with hypotenuse $1$, so the new definition agrees with the old one.

## Signs

- Quadrant I ($0^\circ$–$90^\circ$): $\sin > 0$, $\cos > 0$.
- Quadrant II ($90^\circ$–$180^\circ$): $\sin > 0$, $\cos < 0$.
- Quadrant III ($180^\circ$–$270^\circ$): $\sin < 0$, $\cos < 0$.
- Quadrant IV ($270^\circ$–$360^\circ$): $\sin < 0$, $\cos > 0$.

For example, $\cos 120^\circ = -\frac12$ and $\sin 120^\circ = \frac{\sqrt3}{2}$.

## Consequences

- $-1 \le \sin\theta \le 1$ and $-1 \le \cos\theta \le 1$, because the point never leaves the circle.
- After a full turn the point is back where it started: $\sin(\theta + 360^\circ) = \sin\theta$.
- $\sin(-\theta) = -\sin\theta$, $\cos(-\theta) = \cos\theta$: a negative angle reflects the point in the $x$-axis.

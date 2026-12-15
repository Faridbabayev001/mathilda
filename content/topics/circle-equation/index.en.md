---
title: "Equation of a circle"
description: "A point kept at a fixed distance traces the circle"
tags: [geometry]
order: 28
---

A circle is all the points at the **same distance** from the centre. In coordinates, that sentence becomes an
equation.

## The equation

Let the centre be $(a, b)$ and the radius $r$. By the [distance formula](../distance-formula/), the point $(x, y)$
is $\sqrt{(x - a)^2 + (y - b)^2}$ from the centre. That distance must equal $r$:

$$(x - a)^2 + (y - b)^2 = r^2$$

::manim{scene="FixedDistanceTrace"}

In the video, a point moves while always staying $3$ units from the centre $(1, 0)$. At every moment its
coordinates satisfy $(x - 1)^2 + y^2 = 9$, and its trail is the circle. (The video writes decimals with a comma.)

## Examples

- $x^2 + y^2 = 25$: centre at the origin, radius $5$.
- $(x + 2)^2 + (y - 3)^2 = 4$: centre $(-2, 3)$, radius $2$. Careful: the signs in the brackets are read the other
  way round.

## Where is a point?

Compare $(x - a)^2 + (y - b)^2$ with $r^2$:

- smaller: the point is **inside** the circle;
- equal: it is **on** the circle;
- larger: it is **outside**.

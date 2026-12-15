---
title: "Distance between two points"
description: "The Pythagorean theorem on a grid"
tags: [geometry]
order: 27
---

Two points are given on the coordinate plane: $A(1, 1)$ and $B(5, 4)$. How far apart are they, without a ruler?

## A right triangle

Draw a horizontal line from $A$ and a vertical line from $B$. They form a right triangle:

- horizontal leg: $5 - 1 = 4$ (difference of the $x$-coordinates);
- vertical leg: $4 - 1 = 3$ (difference of the $y$-coordinates);
- the hypotenuse is the distance we want.

By Pythagoras:

$$d^2 = 4^2 + 3^2 = 25 \;\Rightarrow\; d = 5$$

::manim{scene="PythagorasOnGrid"}

(The video writes points as $A(1;\,1)$.)

## The general formula

For $A(x_1, y_1)$ and $B(x_2, y_2)$:

$$d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$$

Since the differences are squared, the order of the points and any minus signs do not matter.

**Example:** $(-2, 3)$ and $(4, -5)$: $d = \sqrt{6^2 + 8^2} = \sqrt{100} = 10$.

## The midpoint

The **midpoint** of the same two points is the average of the coordinates:
$M\left(\frac{x_1 + x_2}{2}, \frac{y_1 + y_2}{2}\right)$.

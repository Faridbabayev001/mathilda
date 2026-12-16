---
title: "Vectors in coordinates"
description: "An arrow split into x and y steps"
tags: [linear algebra]
order: 4
---

On the coordinate plane take two unit vectors: $\vec i$ along the $x$-axis and $\vec j$ along the $y$-axis. Any vector is
built from them in "steps":

$$\vec a = 3\vec i + 2\vec j = (3,\,2)$$

So $\vec a$ means $3$ steps along $x$ and $2$ steps along $y$. These numbers are the vector's **coordinates**.

::manim{scene="StepsXY"}

## A vector from a start point to an end point

The vector from $A(x_1,\,y_1)$ to $B(x_2,\,y_2)$ has coordinates "end minus start":

$$\overrightarrow{AB} = (x_2 - x_1,\ y_2 - y_1)$$

In the video $A(-4,\,-2)$ and $B(-1,\,0)$ give $\overrightarrow{AB} = (3,\,2)$: the same vector $\vec a$ again.

## Length

By the Pythagorean theorem:

$$|\vec a| = \sqrt{a_x^2 + a_y^2}, \qquad |(3,\,2)| = \sqrt{13} \approx 3.61$$

## Operations in coordinates

Everything is done coordinate by coordinate:

- $(a_x,\,a_y) + (b_x,\,b_y) = (a_x + b_x,\ a_y + b_y)$;
- $k\,(a_x,\,a_y) = (k a_x,\ k a_y)$.

**Example.** $(3,\,2) + 2\cdot(1,\,-1) = (3,\,2) + (2,\,-2) = (5,\,0)$.

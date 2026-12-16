---
title: "Multiplying a vector by a number"
description: "An arrow stretches, shrinks and flips"
tags: [linear algebra]
order: 3
---

Multiplying a vector $\vec a$ by a number $k$ gives a new vector $k\vec a$:

- its length changes by a factor of $|k|$: $|k\vec a| = |k| \cdot |\vec a|$;
- for $k > 0$ the direction stays the same; for $k < 0$ it **flips**.

::manim{scene="StretchAndFlip"}

In the video $k$ changes:

- $k = 2$, $k = 3$: the arrow becomes two and three times longer;
- $k = 0.5$: it shrinks to half;
- $k = 0$: it becomes the zero vector;
- $k = -1$: same length, but pointing the other way ($-\vec a$);
- $k = -2.5$: it flips and stretches.

All the vectors $k\vec a$ lie on the same line.

## Collinear vectors

Vectors lying on one line (or on parallel lines) are **collinear**. If $\vec b$ and $\vec a \ne \vec 0$ are collinear,
there is a $k$ with $\vec b = k\vec a$.

## Properties

$$k(\vec a + \vec b) = k\vec a + k\vec b, \qquad (k + m)\vec a = k\vec a + m\vec a, \qquad k(m\vec a) = (km)\vec a$$

## Unit vector

Dividing a vector by its own length gives the unit vector in the same direction: $\dfrac{\vec a}{|\vec a|}$.

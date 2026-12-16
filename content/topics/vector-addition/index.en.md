---
title: "Adding vectors"
description: "The triangle and parallelogram rules"
tags: [linear algebra]
order: 2
---

If you move by $\vec a$ and then by $\vec b$, where do you end up? That total displacement is the **sum** of the vectors:
$\vec a + \vec b$.

## Triangle rule

Move the start of $\vec b$ to the tip of $\vec a$. The arrow from the start of $\vec a$ to the tip of $\vec b$ is
$\vec a + \vec b$.

::manim{scene="TriangleAndParallelogram"}

## Parallelogram rule

Draw $\vec a$ and $\vec b$ from the same point and complete the parallelogram. The **diagonal** from the common point is
$\vec a + \vec b$. In the video both routes reach the same point: first $\vec a$ then $\vec b$, or first $\vec b$ then
$\vec a$. That is why addition is commutative:

$$\vec a + \vec b = \vec b + \vec a$$

## Subtraction

$\vec a - \vec b = \vec a + (-\vec b)$. Geometrically: with both vectors drawn from one point, $\vec a - \vec b$ goes
from the tip of $\vec b$ to the tip of $\vec a$.

## Example

A plane flies north at $300$ km/h and the wind blows east at $40$ km/h. The velocity relative to the ground is the sum
of the two vectors; its magnitude is $\sqrt{300^2 + 40^2} \approx 303$ km/h.

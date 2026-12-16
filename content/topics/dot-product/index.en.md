---
title: "Dot product"
description: "The projection of one arrow onto another"
tags: [linear algebra]
order: 5
---

The **dot product** of two vectors is not a vector but a number:

$$\vec a \cdot \vec b = |\vec a|\,|\vec b|\cos\theta$$

where $\theta$ is the angle between the vectors.

## Geometric meaning

$|\vec b|\cos\theta$ is the "shadow" (projection) of $\vec b$ on $\vec a$. The dot product is the length of that shadow
times $|\vec a|$.

::manim{scene="Projection"}

In the video $\vec b$ turns, with $|\vec a| = 3.6$ and $|\vec b| = 2.4$:

- $\theta < 90^\circ$: the shadow points along $\vec a$, the product is **positive**;
- $\theta = 90^\circ$: there is no shadow, the product is **zero**;
- $\theta > 90^\circ$: the shadow points the other way, the product is **negative**.

The most important consequence: $\vec a \perp \vec b \iff \vec a \cdot \vec b = 0$.

## In coordinates

$$\vec a \cdot \vec b = a_x b_x + a_y b_y$$

**Example.** $\vec a = (3,\,4)$, $\vec b = (4,\,-3)$: $\vec a \cdot \vec b = 12 - 12 = 0$, so the vectors are
perpendicular.

## Angle between vectors

$$\cos\theta = \frac{\vec a \cdot \vec b}{|\vec a|\,|\vec b|}$$

**Example.** $\vec a = (1,\,0)$, $\vec b = (1,\,1)$: $\cos\theta = \frac{1}{1 \cdot \sqrt2}$, so $\theta = 45^\circ$.

## In physics

The work done by a force is the dot product of the force and the displacement: $W = \vec F \cdot \vec s$. A force
perpendicular to the motion does no work.

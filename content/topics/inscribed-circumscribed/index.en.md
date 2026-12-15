---
title: "Inscribed and circumscribed circles"
description: "Circles grow from the triangle's centres"
tags: [geometry]
order: 24
---

Every triangle has two special circles.

## The inscribed circle (incircle)

It **touches all three sides**. Its centre $I$ is where the **angle bisectors** meet, because every point on an
angle bisector is equally far from the two sides of the angle.

$$r = \frac{S}{p}, \qquad p = \frac{a + b + c}{2}$$

## The circumscribed circle (circumcircle)

It **passes through all three vertices**. Its centre $O$ is where the **perpendicular bisectors** of the sides
meet, because every point on a perpendicular bisector is equally far from the two ends of the segment.

$$R = \frac{abc}{4S}$$

::manim{scene="CirclesFromCentres"}

## Where is the centre?

- In an acute triangle, $O$ is **inside** the triangle.
- In a right triangle, $O$ is the **midpoint of the hypotenuse**, and $R = \frac{c}{2}$.
- In an obtuse triangle, $O$ is **outside** the triangle.

The incentre is always inside.

**Example:** the $3, 4, 5$ triangle: $S = 6$, $p = 6$, $r = 1$, $R = \frac{60}{24} = 2.5$.

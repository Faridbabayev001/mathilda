---
title: "Angle sum of a triangle"
description: "Tear off the three corners, put them side by side, and they make a straight line"
tags: [geometry]
order: 5
---

Every triangle — acute or obtuse, large or small — has the same angle sum:

$$\alpha + \beta + \gamma = 180^\circ$$

## Checking with paper

Cut a triangle out of paper, tear off its three corners and line them up with their tips at one point. They always
make a **straight angle**: a straight line.

::manim{scene="TearCorners"}

## Proof

Through one vertex, draw a line parallel to the opposite side. Three angles sit side by side on this line:

- the middle one is $\gamma$;
- the outer ones are **alternate angles** between parallel lines, so they equal $\alpha$ and $\beta$.

Together they form a straight angle, so $\alpha + \beta + \gamma = 180^\circ$.

## Consequences

- A triangle can have at most **one** right or obtuse angle.
- In a right triangle, the two acute angles add up to $90^\circ$.
- Each angle of an equilateral triangle is $60^\circ$.

**Example:** if two angles are $50^\circ$ and $70^\circ$, the third is $180^\circ - 120^\circ = 60^\circ$.

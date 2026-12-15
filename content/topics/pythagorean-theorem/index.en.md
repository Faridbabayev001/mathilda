---
title: "Pythagorean theorem"
description: "Squares on the sides; a proof by rearrangement"
tags: [geometry]
order: 13
---

In a right triangle, the two sides next to the right angle are the **legs** ($a$, $b$), and the longest side,
opposite the right angle, is the **hypotenuse** ($c$). The Pythagorean theorem links them:

$$a^2 + b^2 = c^2$$

Geometrically: the areas of the squares on the two legs add up to the area of the square on the hypotenuse.

## Proof by rearrangement

Take two identical squares with side $a + b$ and place four copies of the triangle in each:

- In the first, the triangles fill the corners and leave a tilted square with side $c$ in the middle: area $c^2$.
- In the second, the same four triangles pair up into two rectangles and leave two squares: $a^2$ and $b^2$.

Both big squares have the same area, and the same four triangles were taken from each. So what is left is equal too.

::manim{scene="Rearrangement"}

## Examples

- Legs $3$ and $4$: $c = \sqrt{9 + 16} = 5$.
- Hypotenuse $13$, one leg $5$: the other leg is $\sqrt{169 - 25} = 12$.

Whole-number triples like $(3, 4, 5)$, $(5, 12, 13)$ and $(8, 15, 17)$ are **Pythagorean triples**. Ancient
Egyptians made right angles with a rope knotted into $3$, $4$ and $5$ parts.

## The converse

If $a^2 + b^2 = c^2$, the triangle is a right triangle.

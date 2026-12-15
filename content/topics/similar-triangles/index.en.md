---
title: "Similar triangles"
description: "Scaling from a point; same shape, different size"
tags: [geometry]
order: 11
---

If you enlarge or shrink a picture like a photo, its shape does not change, only its size. Triangles obtained
this way are **similar**:

$$\triangle ABC \sim \triangle A'B'C'$$

## Scaling from a point

Draw rays from a point $O$ through the vertices of a triangle and multiply each distance by $k$. The new triangle:

- has every **side** $k$ times longer;
- keeps every **angle** the same.

::manim{scene="ScaleFromPoint"}

The number $k$ is the **scale factor**:

$$\frac{A'B'}{AB} = \frac{B'C'}{BC} = \frac{A'C'}{AC} = k$$

## Area

If the sides grow $k$ times, the area grows $k^2$ times. With $k = 2$, four copies of the small triangle fit inside
the big one.

## Similarity tests

- Two angles are equal (the third then is too).
- Two sides are in proportion and the angle between them is equal.
- All three sides are in proportion.

**Example:** a $2$ m pole casts a $3$ m shadow and a tree casts a $12$ m shadow. The sun's rays make similar
triangles, so the tree is $2 \cdot \frac{12}{3} = 8$ m tall.

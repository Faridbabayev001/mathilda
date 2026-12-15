---
title: "Angle sum of a polygon"
description: "The polygon splits into triangles"
tags: [geometry]
order: 19
---

A triangle's angles add up to $180^\circ$. What about a quadrilateral, or a pentagon? The idea is simple: **split
the polygon into triangles**.

## Diagonals from one vertex

Draw all the diagonals from one vertex of a convex $n$-gon, and it splits into $n - 2$ triangles. Each triangle
contributes $180^\circ$:

$$\text{sum} = (n - 2) \cdot 180^\circ$$

::manim{scene="SplitIntoTriangles"}

| $n$ | Shape | Triangles | Angle sum |
|---|---|---|---|
| 3 | triangle | 1 | $180^\circ$ |
| 4 | quadrilateral | 2 | $360^\circ$ |
| 5 | pentagon | 3 | $540^\circ$ |
| 6 | hexagon | 4 | $720^\circ$ |

## Regular polygons

In a polygon with all sides and angles equal, each angle is:

$$\frac{(n - 2) \cdot 180^\circ}{n}$$

Each angle of a regular hexagon is $720^\circ / 6 = 120^\circ$. That is the shape of the cells in a honeycomb.

## Exterior angles

Take one exterior angle at each vertex of a convex polygon, and they always add up to $360^\circ$: someone walking
around the edge makes exactly one full turn and ends up facing the way they started.

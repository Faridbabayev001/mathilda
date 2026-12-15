---
title: "Graph transformations"
description: "Shifting, stretching and reflecting"
tags: [algebra]
order: 18
---

If you know the graph of one function, you can draw the graphs of dozens of similar ones. Each change **moves**
the graph in a particular way.

## The four basic transformations

| Change | What happens |
|---|---|
| $y = f(x - h)$ | shifts $h$ units **right** |
| $y = f(x) + k$ | shifts $k$ units **up** |
| $y = a \cdot f(x)$, $a > 1$ | **stretches** vertically by a factor $a$ |
| $y = -f(x)$ | **reflects** across the $x$-axis |

Careful: $x - 2$ moves the graph to the **right**, not the left. The point that was at $x = 0$ on the old graph
is at $x = 2$ on the new one, because that is where $x - 2 = 0$.

::manim{scene="ShiftStretchReflect"}

## Example

Starting from $y = x^2$:

$$y = x^2 \;\to\; y = (x-2)^2 \;\to\; y = (x-2)^2 + 1 \;\to\; y = -(x-2)^2 + 1$$

The vertex of the last parabola is at $(2, 1)$ and its arms point down. In this form you can read the vertex
straight off the formula.

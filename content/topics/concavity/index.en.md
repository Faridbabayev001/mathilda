---
title: "Concavity and the second derivative"
description: "The tangent turning left or right"
tags: [calculus]
order: 10
---

The first derivative tells you whether the graph goes up or down. The **second derivative** $f''(x) = (f'(x))'$
tells you how it **bends**.

## How does the tangent turn?

Ride along the graph and watch the tangent:

- $f''(x) > 0$: the slope increases and the tangent turns **counter-clockwise**. The graph is concave up, like a cup:
  $\smile$.
- $f''(x) < 0$: the slope decreases and the tangent turns **clockwise**. The graph is concave down, like a cap:
  $\frown$.

::manim{scene="TangentTurns"}

In the video $f(x) = \frac13 x^3 - x$ and $f''(x) = 2x$. For $x < 0$ the graph is concave down; for $x > 0$ it is
concave up.

## Inflection point

A point where the concavity changes is an **inflection point**. There $f''(x) = 0$ and $f''$ changes sign. In the video
it is $x = 0$.

## Second derivative test

If $f'(a) = 0$:

- $f''(a) > 0$: the graph is a cup, so $a$ is a **minimum**;
- $f''(a) < 0$: the graph is a cap, so $a$ is a **maximum**.

**Example.** $f(x) = \frac13 x^3 - x$: $f'(x) = x^2 - 1 = 0 \Rightarrow x = \pm 1$. $f''(1) = 2 > 0$ (minimum),
$f''(-1) = -2 < 0$ (maximum).

## In physics

For a position $s(t)$, the first derivative is velocity and the second derivative is **acceleration**:
$a(t) = s''(t)$.

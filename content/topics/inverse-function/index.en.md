---
title: "Inverse function"
description: "The mirror image across the line y = x"
tags: [algebra]
order: 19
---

A function goes from $x$ to $y$. The **inverse function** $f^{-1}$ walks the path back: from $y$ to $x$ again.

$$f(1) = 3 \quad\Longleftrightarrow\quad f^{-1}(3) = 1$$

## How to find it

For $y = 2x + 1$, solve for $x$ in terms of $y$:

$$y = 2x + 1 \;\Rightarrow\; x = \frac{y - 1}{2}$$

Then swap the letters back to their usual places: $f^{-1}(x) = \dfrac{x - 1}{2}$.

Check: $f(1) = 3$ and $f^{-1}(3) = \frac{3 - 1}{2} = 1$. They undo each other.

## The graph: a mirror

Every point $(a, b)$ on the graph of $f$ becomes $(b, a)$ on the graph of $f^{-1}$: the coordinates swap.
Geometrically, that is a **reflection across the line $y = x$**. In the video the points are written as
$(1;\,3)$.

::manim{scene="MirrorInDiagonal"}

## Does every function have an inverse?

No. $y = x^2$ sends both $2$ and $-2$ to $4$, so going back from $4$ we would not know which one to choose. An
inverse exists only when each $y$ comes from **one** $x$. For example, for $x \ge 0$ the inverse of $y = x^2$ is
$y = \sqrt{x}$.

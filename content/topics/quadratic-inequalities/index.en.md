---
title: "Quadratic inequalities"
description: "The parts of the parabola above the axis"
tags: [algebra]
order: 17
---

To solve an inequality like $x^2 - 2x - 3 > 0$, just look at the parabola: the parts of the graph of
$y = x^2 - 2x - 3$ that are **above the $x$-axis** are the answer.

## Steps

1. Find the roots: $x^2 - 2x - 3 = (x + 1)(x - 3) = 0$, so $x = -1$ and $x = 3$.
2. Check which way the parabola opens: $a = 1 > 0$, the arms point up.
3. When the arms point up, the parabola is below the axis **between** the roots and above it **outside** them.

::manim{scene="AboveTheAxis"}

So:

$$x^2 - 2x - 3 > 0 \;\Leftrightarrow\; x < -1 \;\text{ or }\; x > 3$$

$$x^2 - 2x - 3 < 0 \;\Leftrightarrow\; -1 < x < 3$$

In the video, the intervals are written with a semicolon: $(-\infty;\,-1) \cup (3;\,+\infty)$.

## Signs

The roots cut the number line into pieces, and on each piece the expression keeps one sign. Testing one number
per piece is enough: for $x = 0$, $0 - 0 - 3 = -3 < 0$, so the middle piece is negative.

With no roots ($D < 0$) the parabola never crosses the axis: the expression is either always positive or always
negative.

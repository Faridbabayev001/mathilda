---
title: "Area of a trapezoid"
description: "Two copies form a parallelogram"
tags: [geometry]
order: 17
---

A **trapezoid** (trapezium in British English) is a quadrilateral with exactly one pair of parallel sides. The
parallel sides are the **bases** ($a$ and $b$), and the distance between them is the **height** ($h$).

## Two copies

Put a half-turned copy of the trapezoid next to it. Together they form a **parallelogram**:

- its base is $a + b$ (the $a$ of one trapezoid plus the $b$ of the other);
- its height is $h$.

The parallelogram's area is $(a + b)h$, and the trapezoid is half of it:

$$S = \frac{a + b}{2}\,h$$

::manim{scene="TwoCopies"}

## The midline

$\frac{a + b}{2}$ is the trapezoid's **midline**: the segment joining the midpoints of the legs. So the area is
"midline × height".

## Checks

- If $b = a$, the trapezoid becomes a parallelogram: $S = a h$.
- If $b = 0$, it becomes a triangle: $S = \frac{1}{2} a h$.

**Example:** $a = 10$, $b = 6$, $h = 4$: $S = \frac{10 + 6}{2} \cdot 4 = 32$.

---
title: "Area of a triangle"
description: "Half of a parallelogram"
tags: [geometry]
order: 16
---

Put a half-turned copy of a triangle next to it and you get a **parallelogram**. With base $a$ and height $h$, this
parallelogram has area $a h$, and the triangle is exactly half of it:

$$S = \frac{1}{2}\,a\,h$$

::manim{scene="HalfParallelogram"}

## Any side can be the base

A triangle has three sides, each with its own height. Whichever you choose, the answer is the same:

$$S = \frac{1}{2} a h_a = \frac{1}{2} b h_b = \frac{1}{2} c h_c$$

In an obtuse triangle, a height can fall outside the triangle; the formula still works.

## Special cases

- **Right** triangle: one leg is the height for the other, $S = \frac{1}{2}ab$.
- Two sides and the angle between them: $S = \frac{1}{2}ab\sin\gamma$.
- All three sides — **Heron's formula**: $S = \sqrt{p(p-a)(p-b)(p-c)}$, where $p = \frac{a+b+c}{2}$.

**Example:** base $10$, height $6$: $S = \frac{1}{2} \cdot 10 \cdot 6 = 30$.

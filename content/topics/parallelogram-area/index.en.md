---
title: "Area of a parallelogram"
description: "A triangle is cut off and slid into a rectangle"
tags: [geometry]
order: 15
---

A **parallelogram** is a quadrilateral whose opposite sides are parallel. To find its area, just turn it into a
rectangle.

## Cut and slide

1. Drop a **height** $h$ from a top vertex to the base.
2. Take the right triangle cut off this way and slide it to the other end of the parallelogram.
3. The result is a **rectangle** with width $a$ and height $h$.

Nothing was added and nothing was lost, so the area did not change:

$$S = a \cdot h$$

::manim{scene="CutAndSlide"}

## Careful: height, not the slanted side

The area uses the **height**, not the slanted side. All parallelograms with the same base and height have the same
area, however much they lean.

**Example:** base $8$ cm and height $5$ cm give $S = 8 \cdot 5 = 40$ cm².

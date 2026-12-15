---
title: "Area of a circle"
description: "Sectors rearranged into a rectangle"
tags: [geometry]
order: 21
---

To find the area of a circle, turn it into a familiar shape — a **rectangle**.

## The pizza method

1. Cut the circle into many equal **sectors** (pizza slices).
2. Lay the slices in a row: one tip up, the next tip down.
3. The result is almost a **rectangle**:
   - its height is the radius: $r$;
   - its width is half the circumference: $\frac{2\pi r}{2} = \pi r$ (half of the arcs along the bottom, half along
     the top).

The more slices, the closer it gets to a true rectangle. So:

$$S = \pi r \cdot r = \pi r^2$$

::manim{scene="SectorsToRectangle"}

## Examples

- $r = 3$: $S = 9\pi \approx 28.3$.
- A pizza $10$ cm across: $r = 5$, $S = 25\pi \approx 78.5$ cm².

## Careful

Doubling the radius makes the area $4$ times larger. A $30$ cm pizza is $2.25$ times bigger than a $20$ cm one,
not $1.5$ times.

The area of a **sector** is proportional to its angle: $S = \pi r^2 \cdot \frac{\alpha}{360^\circ}$.

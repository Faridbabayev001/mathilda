---
title: "Prism and cylinder"
description: "The net unfolds; volume = base × height"
tags: [geometry]
order: 29
---

A **prism** has two equal, parallel bases (polygons), and its side faces are parallelograms. A brick, a book and a
box are prisms. A **cylinder** is built the same way, but its bases are discs: a tin can, a pipe.

## The net

Cut the side (the label) of a cylinder and unroll it: you get a **rectangle**:

- its height is the cylinder's height: $h$;
- its width is the circumference of the base: $2\pi r$.

Add the two discs and you have the cylinder's full **net**.

::manim{scene="CylinderNet"}

## Surface area

$$S_{\text{side}} = 2\pi r h, \qquad S_{\text{total}} = 2\pi r h + 2\pi r^2$$

For a prism: side area $=$ perimeter of the base $\times h$; add the two bases for the total.

## Volume

Both a prism and a cylinder are thin copies of the base stacked on top of each other. So:

$$V = S_{\text{base}} \cdot h$$

| Solid | Volume |
|---|---|
| Cube with edge $a$ | $a^3$ |
| Rectangular box | $a b c$ |
| Cylinder | $\pi r^2 h$ |

**Example:** a can with radius $3$ cm and height $10$ cm: $V = \pi \cdot 9 \cdot 10 \approx 283$ cm³.

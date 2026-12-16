---
title: "Law of cosines"
description: "The Pythagorean theorem with a correction term"
tags: [trigonometry]
order: 10
---

If two sides $a$, $b$ of a triangle and the angle $\gamma$ between them are known, the third side is

$$c^2 = a^2 + b^2 - 2ab\cos\gamma$$

This is a **generalisation of the Pythagorean theorem**. When $\gamma = 90^\circ$, $\cos\gamma = 0$ and the formula
becomes $c^2 = a^2 + b^2$. The term $-2ab\cos\gamma$ is a **correction** for how far the angle is from a right angle.

::manim{scene="CorrectionTerm"}

In the video the sides $a = 3$ and $b = 4$ open and close like a hinge around the angle $\gamma$:

- $\gamma = 90^\circ$: $c^2 = 25$, $c = 5$.
- $\gamma < 90^\circ$ (acute): $\cos\gamma > 0$, the correction is negative and $c$ gets shorter. At $\gamma = 60^\circ$,
  $c^2 = 13$.
- $\gamma > 90^\circ$ (obtuse): $\cos\gamma < 0$, the correction is positive and $c$ gets longer. At $\gamma = 120^\circ$,
  $c^2 = 37$.

## Idea of the proof

Drop the altitude from $A$ to the side $a$. Its length is $b\sin\gamma$, and its foot is $b\cos\gamma$ away from $C$.
The Pythagorean theorem in the small right triangle gives

$$c^2 = (b\sin\gamma)^2 + (a - b\cos\gamma)^2 = a^2 + b^2 - 2ab\cos\gamma$$

## Finding an angle

If all three sides are known, solve the formula for the angle:

$$\cos\gamma = \frac{a^2 + b^2 - c^2}{2ab}$$

**Example.** In a triangle with sides $5$, $7$, $8$, the angle opposite the side $7$ has
$\cos\gamma = \frac{25 + 64 - 49}{2 \cdot 5 \cdot 8} = \frac12$, so $\gamma = 60^\circ$.

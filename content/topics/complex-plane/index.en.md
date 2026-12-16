---
title: "The complex plane"
description: "a + bi as a point in the plane"
tags: [complex numbers]
order: 2
---

The real numbers fill a line, the number line. A complex number $z = a + bi$ is given by two numbers, so it is natural
to draw it as a **point in the plane**: the number $z = a + bi$ is the point $(a, b)$.

- The horizontal axis is the **real axis**: it holds the numbers $a$ ($b = 0$).
- The vertical axis is the **imaginary axis**: it holds the numbers $bi$ ($a = 0$).

::manim{scene="PointInPlane"}

## Modulus

The distance from the origin to $z$ is the **modulus** (absolute value) of $z$. By the Pythagorean theorem:

$$|z| = \sqrt{a^2 + b^2}$$

In the video $|3 + 2i| = \sqrt{9 + 4} = \sqrt{13}$. Another example: $|-3 + 4i| = \sqrt{9 + 16} = 5$.
For a real number the modulus is the usual absolute value.

## The conjugate

The **conjugate** of $z = a + bi$ is $\bar z = a - bi$: the point is reflected in the real axis. A number times its
conjugate is real:

$$z \cdot \bar z = (a + bi)(a - bi) = a^2 - b^2 i^2 = a^2 + b^2 = |z|^2$$

For example, $(3 + 2i)(3 - 2i) = 9 + 4 = 13$.

## Equality

Two complex numbers are equal only when both their real parts and their imaginary parts are equal: in the plane they
are the same point. Complex numbers cannot be compared as "greater" or "smaller", but their moduli can.

## A bit of history

The idea of picturing complex numbers as points in the plane appeared at the end of the 18th and the beginning of the
19th century (Wessel, Argand, Gauss). After that the "imaginary" numbers became visible, and people stopped being
wary of them.

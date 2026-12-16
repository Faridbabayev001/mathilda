---
title: "Trigonometric form"
description: "Length and angle; angles add when multiplying"
tags: [complex numbers]
order: 5
---

A point in the plane can be given in two ways: by its coordinates $a$ and $b$, or by its **distance** from the origin
and its **angle** with the real axis. The distance is the modulus $r = |z|$, and the angle is the **argument**
$\varphi = \arg z$.

Since $a = r\cos\varphi$ and $b = r\sin\varphi$:

$$z = r(\cos\varphi + i\sin\varphi)$$

This is the **trigonometric (polar) form** of a complex number. Going back: $r = \sqrt{a^2 + b^2}$,
$\tan\varphi = \dfrac{b}{a}$ (taking the quadrant into account).

Examples:

$$1 + i = \sqrt{2}\,(\cos 45^\circ + i\sin 45^\circ), \qquad \sqrt{3} + i = 2(\cos 30^\circ + i\sin 30^\circ)$$

## Multiplication: moduli multiply, angles add

$$r_1(\cos\varphi_1 + i\sin\varphi_1) \cdot r_2(\cos\varphi_2 + i\sin\varphi_2) = r_1 r_2\big(\cos(\varphi_1 + \varphi_2) + i\sin(\varphi_1 + \varphi_2)\big)$$

To check it, expand the brackets and apply the angle addition formulas for sine and cosine.

::manim{scene="AnglesAdd"}

In the video $z_1$ has length $2$ and angle $30^\circ$, and $z_2$ has length $1.5$ and angle $45^\circ$. Multiplying
$z_1$ by $z_2$ first turns it by $45^\circ$ and then stretches it $1.5$ times: the product has length $3$ and angle
$75^\circ$.

In division the moduli divide and the angles subtract.

## De Moivre's formula

Multiplying a number by itself $n$ times adds its angle $n$ times:

$$\big(r(\cos\varphi + i\sin\varphi)\big)^n = r^n(\cos n\varphi + i\sin n\varphi)$$

For example, $(1 + i)^8 = (\sqrt{2})^8(\cos 360^\circ + i\sin 360^\circ) = 16$. No need to expand the brackets eight
times.

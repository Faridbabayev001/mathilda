---
title: "Roots of unity"
description: "A regular polygon on the circle"
tags: [complex numbers]
order: 7
---

Among the real numbers the equation $z^n = 1$ has at most two solutions ($1$ and $-1$). Among the complex numbers it
has exactly $n$. They are called the **$n$-th roots of unity**.

## Where are the roots?

Since $|z^n| = |z|^n = 1$, all the roots lie on the unit circle. Raising to a power multiplies the angle by $n$, so
$n$ times the angle must be a whole number of turns (a multiple of $360^\circ$):

$$z_k = \cos\frac{360^\circ \cdot k}{n} + i\sin\frac{360^\circ \cdot k}{n}, \qquad k = 0, 1, \dots, n - 1$$

The roots divide the circle into $n$ equal parts: they are the vertices of a **regular $n$-gon**. One vertex is
always $1$.

::manim{scene="RegularPolygons"}

## Examples

- $n = 2$: $1$ and $-1$.
- $n = 3$: $1$ and $-\dfrac{1}{2} \pm \dfrac{\sqrt{3}}{2}i$ (an equilateral triangle).
- $n = 4$: $1$, $i$, $-1$, $-i$ (a square).

## One root gives them all

Take $\omega = \cos\dfrac{360^\circ}{n} + i\sin\dfrac{360^\circ}{n}$. Multiplying by it turns the plane by
$\dfrac{360^\circ}{n}$, so the other roots are its powers: $1, \omega, \omega^2, \dots, \omega^{n-1}$. In the video,
for $n = 6$, the arrow turns $60^\circ$ at each step, and after six steps $\omega^6 = 1$.

## The roots add up to zero

For $n \ge 2$:

$$1 + \omega + \omega^2 + \dots + \omega^{n-1} = 0$$

The reason is symmetry: multiplying all vertices by $\omega$ maps the polygon onto itself, while the sum gets
multiplied by $\omega$. Since $\omega \ne 1$, the sum can only be zero.

## Roots of any number

In the same way the equation $z^n = w$ has $n$ roots: they form a regular polygon on the circle of radius
$\sqrt[n]{|w|}$. For example, the roots of $z^3 = 8$ are $2$ and $-1 \pm i\sqrt{3}$.

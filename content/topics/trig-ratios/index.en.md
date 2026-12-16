---
title: "Sine, cosine and tangent in a right triangle"
description: "The triangle grows, but the ratios of its sides stay the same"
tags: [trigonometry]
order: 1
---

Take an acute angle $\alpha$ in a right triangle. The sides are named relative to that angle:

- the **hypotenuse** is the longest side, opposite the right angle;
- the **opposite** side lies across from $\alpha$;
- the **adjacent** side is the leg that touches $\alpha$.

## Three ratios

$$\sin\alpha = \frac{\text{opposite}}{\text{hypotenuse}}, \qquad \cos\alpha = \frac{\text{adjacent}}{\text{hypotenuse}}, \qquad \tan\alpha = \frac{\text{opposite}}{\text{adjacent}}$$

It follows that $\tan\alpha = \dfrac{\sin\alpha}{\cos\alpha}$. The reciprocal $\cot\alpha = \dfrac{1}{\tan\alpha}$ is called
the **cotangent**.

## Why do these ratios depend only on the angle?

All right triangles with the same angle are **similar**: each is a scaled copy of the others. Scaling multiplies
every side by the same number, so the ratios do not change.

::manim{scene="RatiosStayFixed"}

In the video the $3$-$4$-$5$ triangle is scaled by two and by three. The fractions become $\frac{3}{5}$,
$\frac{6}{10}$, $\frac{9}{15}$, but they are all the same number: $\sin\alpha = 0.6$, $\cos\alpha = 0.8$,
$\tan\alpha = 0.75$.

## Values worth remembering

| $\alpha$ | $30^\circ$ | $45^\circ$ | $60^\circ$ |
|---|---|---|---|
| $\sin\alpha$ | $\frac12$ | $\frac{\sqrt2}{2}$ | $\frac{\sqrt3}{2}$ |
| $\cos\alpha$ | $\frac{\sqrt3}{2}$ | $\frac{\sqrt2}{2}$ | $\frac12$ |
| $\tan\alpha$ | $\frac{\sqrt3}{3}$ | $1$ | $\sqrt3$ |

## Example

A $5$ m ladder leans against a wall at $60^\circ$ to the ground. Its foot is $5 \cdot \cos 60^\circ = 2.5$ m from
the wall, and its top is $5 \cdot \sin 60^\circ \approx 4.33$ m above the ground.

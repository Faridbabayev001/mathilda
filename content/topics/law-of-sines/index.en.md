---
title: "Law of sines"
description: "The circumscribed circle: each side is proportional to the sine of the opposite angle"
tags: [trigonometry]
order: 9
---

In any triangle the sides are proportional to the sines of the opposite angles:

$$\frac{a}{\sin\alpha} = \frac{b}{\sin\beta} = \frac{c}{\sin\gamma} = 2R$$

Here $a$, $b$, $c$ are the sides, $\alpha$, $\beta$, $\gamma$ the angles opposite them, and $R$ the radius of the
circumscribed circle.

## Proof

Draw the circumscribed circle. The angle $\alpha$ is an inscribed angle on the arc $BC$. An inscribed angle does not
change when its vertex slides along the circle. So slide the vertex $A$ until $BA$ is a **diameter**.

::manim{scene="CircumscribedCircle"}

An inscribed angle on a diameter is a right angle, so the new triangle is a right triangle: its hypotenuse is $2R$,
and the leg opposite $\alpha$ is $a$. Therefore

$$\sin\alpha = \frac{a}{2R} \quad\Longrightarrow\quad \frac{a}{\sin\alpha} = 2R$$

The same argument works for the other sides.

## When to use it

When two angles and one side are known and you need the other sides.

**Example.** $a = 10$, $\alpha = 30^\circ$, $\beta = 45^\circ$. Then
$b = \frac{a \sin\beta}{\sin\alpha} = \frac{10 \cdot \frac{\sqrt2}{2}}{\frac12} = 10\sqrt2 \approx 14.1$, and the
circumradius is $R = \frac{a}{2\sin\alpha} = 10$.

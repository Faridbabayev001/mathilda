---
title: "Multiplication as rotation"
description: "Multiplying by i turns the plane by 90°"
tags: [complex numbers]
order: 4
---

We multiply complex numbers by expanding the brackets as usual and then writing $i^2 = -1$:

$$(a + bi)(c + di) = ac + adi + bci + bd\,i^2 = (ac - bd) + (ad + bc)i$$

For example, $(1 + 2i)(3 + i) = 3 + i + 6i + 2i^2 = 1 + 7i$.

## Multiplying by $i$

$$i(a + bi) = ai + bi^2 = -b + ai$$

The point $(a, b)$ goes to $(-b, a)$: a $90^\circ$ counterclockwise turn about the origin. The length of the arrow
does not change.

::manim{scene="TurnByI"}

In the video $2 + i$ is multiplied by $i$ four times and turns $90^\circ$ each time: $-1 + 2i$, $-2 - i$, $1 - 2i$
and back to $2 + i$. Then the whole plane turns together with a shape: multiplying by $i$ turns not just one point but
the entire plane by the same angle. Multiplying by $i$ twice is a $180^\circ$ turn, that is, multiplying by $-1$.

## Multiplying by any number

In general, multiplying by a number $w$ **turns and scales** the plane:

- the plane is scaled by the modulus of $w$;
- it is turned by the angle between the arrow of $w$ and the real axis.

For example, $1 + i$ has modulus $\sqrt{2}$ and angle $45^\circ$. Multiplying by $1 + i$ turns every arrow by
$45^\circ$ and stretches it $\sqrt{2}$ times: $(1 + i) \cdot 1 = 1 + i$, $(1 + i)^2 = 2i$. This idea is clearest in
trigonometric form.

## Division

To divide, multiply the numerator and the denominator by the conjugate of the denominator, which makes the
denominator real:

$$\frac{3 + 4i}{1 + 2i} = \frac{(3 + 4i)(1 - 2i)}{(1 + 2i)(1 - 2i)} = \frac{11 - 2i}{5} = 2.2 - 0.4i$$

Division undoes multiplication: it turns the plane the other way and shrinks it.

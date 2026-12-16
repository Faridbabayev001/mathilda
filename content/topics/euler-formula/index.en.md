---
title: "Euler's formula"
description: "e^{iθ} walks around the unit circle"
tags: [complex numbers]
order: 6
---

Complex numbers with modulus $1$ lie on the **unit circle** centred at the origin: $\cos\theta + i\sin\theta$. Euler
connected this expression to the exponential function:

$$e^{i\theta} = \cos\theta + i\sin\theta$$

Here $\theta$ is measured in radians.

::manim{scene="WalkAroundCircle"}

As $\theta$ grows, the point $e^{i\theta}$ moves counterclockwise around the circle, and the arc it covers has length
exactly $\theta$. Its shadow on the real axis is $\cos\theta$, and its shadow on the imaginary axis is $\sin\theta$.

## Special values

$$e^{i\pi/2} = i, \qquad e^{i\pi} = -1, \qquad e^{2\pi i} = 1$$

Rewriting the second one gives the famous **Euler's identity**:

$$e^{i\pi} + 1 = 0$$

It brings together five fundamental numbers of mathematics: $0$, $1$, $\pi$, $e$ and $i$.

## Why the exponential?

In trigonometric form, angles **add** when we multiply. With the exponential function, exponents add when we
multiply:

$$e^{i\alpha} \cdot e^{i\beta} = e^{i(\alpha + \beta)}$$

Expanding both sides of this equation gives the angle addition formulas for $\cos(\alpha + \beta)$ and
$\sin(\alpha + \beta)$.

A more precise explanation comes from series. Substitute $x = i\theta$ into
$e^x = 1 + x + \dfrac{x^2}{2!} + \dfrac{x^3}{3!} + \dots$ and use $i^2 = -1$: the real terms give the series for
$\cos\theta$, and the imaginary terms give the series for $\sin\theta$.

## A short notation

Every complex number can now be written briefly as $z = re^{i\varphi}$. For example, $1 + i = \sqrt{2}\,e^{i\pi/4}$.
A curious consequence: since $i = e^{i\pi/2}$, we get $i^i = e^{-\pi/2} \approx 0.208$, a real number.

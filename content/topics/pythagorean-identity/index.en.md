---
title: "Pythagorean identity"
description: "The Pythagorean theorem on the unit circle: sin² + cos² = 1"
tags: [trigonometry]
order: 6
---

Drop a perpendicular from the point $P = (\cos\theta,\ \sin\theta)$ on the unit circle to the $x$-axis. You get a
right triangle with legs $|\cos\theta|$ and $|\sin\theta|$ and hypotenuse equal to the radius, $1$. By the Pythagorean
theorem:

$$\sin^2\theta + \cos^2\theta = 1$$

This holds for **every** angle, which is why it is called an **identity**.

::manim{scene="SinCosSquares"}

In the video the point moves around the circle. Sine and cosine change, even change sign, but the sum of their
squares is always $1$.

## What is it for?

To find one function from the other:

$$\cos\theta = \pm\sqrt{1 - \sin^2\theta}$$

The sign depends on the quadrant of the angle.

**Example.** $\sin\theta = \frac35$ and $\theta$ is in quadrant II. Then
$\cos\theta = -\sqrt{1 - \frac{9}{25}} = -\frac45$ and $\tan\theta = \frac{\sin\theta}{\cos\theta} = -\frac34$.

## Other forms

Divide the identity by $\cos^2\theta$ or by $\sin^2\theta$:

$$1 + \tan^2\theta = \frac{1}{\cos^2\theta}, \qquad 1 + \cot^2\theta = \frac{1}{\sin^2\theta}$$

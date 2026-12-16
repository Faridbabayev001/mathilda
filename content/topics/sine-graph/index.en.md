---
title: "Graphs of sine and cosine"
description: "The unit circle unrolls into a wave"
tags: [trigonometry]
order: 4
---

The height of a point going round the unit circle is $\sin x$. If we plot the angle along the $x$-axis and the
height along the $y$-axis, we get the graph of $y = \sin x$.

::manim{scene="CircleUnrollsToWave"}

As the point makes one full turn ($x$ from $0$ to $2\pi$), the graph draws one full wave: it rises from $0$, reaches
$1$ at $x = \frac{\pi}{2}$, is back at $0$ at $\pi$, drops to $-1$ at $\frac{3\pi}{2}$ and returns to the start at
$2\pi$. Then everything repeats.

## Properties of sine

- The domain is all real numbers; the range is $[-1,\,1]$.
- It is **periodic**: $\sin(x + 2\pi) = \sin x$, and the smallest period is $2\pi$.
- It is **odd**: $\sin(-x) = -\sin x$, so the graph is symmetric about the origin.
- Zeros: $x = \pi k$, $k \in \mathbb{Z}$.

## Cosine

The graph of $y = \cos x$ is the same wave, shifted $\frac{\pi}{2}$ to the left:

$$\cos x = \sin\left(x + \frac{\pi}{2}\right)$$

Cosine is **even**: $\cos(-x) = \cos x$, so its graph is symmetric about the $y$-axis. Its maximum is at $x = 0$ and
its zeros are at $x = \frac{\pi}{2} + \pi k$.

## In real life

The sine wave is everywhere in nature: a swinging pendulum, sound waves, alternating current and the length of the
day over a year.

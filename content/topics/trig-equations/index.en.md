---
title: "Trigonometric equations"
description: "A horizontal line cuts the wave infinitely often"
tags: [trigonometry]
order: 11
---

Solving $\sin x = a$ means finding where the wave $y = \sin x$ meets the horizontal line $y = a$.

::manim{scene="LineCutsWave"}

The video shows that:

- If $|a| < 1$, the line cuts the wave at **infinitely many** points: twice in every period.
- If $a = \pm 1$, the line only touches the wave at its peaks: one solution per period.
- If $|a| > 1$, the line misses the wave: there is **no solution**.

## $\sin x = \frac12$

Within one period there are two solutions: $x = \frac{\pi}{6}$ and $x = \pi - \frac{\pi}{6} = \frac{5\pi}{6}$. Sine
has period $2\pi$, so all other solutions come from adding whole multiples of $2\pi$:

$$x = \frac{\pi}{6} + 2\pi k, \qquad x = \frac{5\pi}{6} + 2\pi k, \qquad k \in \mathbb{Z}$$

## General formulas

$$\sin x = a: \quad x = (-1)^k \arcsin a + \pi k$$

$$\cos x = a: \quad x = \pm\arccos a + 2\pi k$$

$$\tan x = a: \quad x = \arctan a + \pi k$$

Here $k \in \mathbb{Z}$; for sine and cosine we need $|a| \le 1$.

## Example

$2\cos x + 1 = 0 \;\Rightarrow\; \cos x = -\frac12 \;\Rightarrow\; x = \pm\frac{2\pi}{3} + 2\pi k$.

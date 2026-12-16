---
title: "Inverse trigonometric functions"
description: "A restricted wave reflected across y = x"
tags: [trigonometry]
order: 12
---

If $\sin x = \frac12$, what is $x$? There are many answers: $\frac{\pi}{6}$, $\frac{5\pi}{6}$, $\frac{13\pi}{6}$ and
so on. A function can only be inverted if it takes each value **once**, but sine takes every value infinitely often.

## The fix: restrict the domain

Keep only the piece of the sine wave on $\left[-\frac{\pi}{2},\,\frac{\pi}{2}\right]$. There sine is increasing and
takes each value from $-1$ to $1$ exactly once. Reflect this piece across the line $y = x$ and you get the graph of
**arcsine**.

::manim{scene="RestrictAndReflect"}

$$\arcsin a = x \quad\Longleftrightarrow\quad \sin x = a, \quad x \in \left[-\tfrac{\pi}{2},\,\tfrac{\pi}{2}\right]$$

So $\arcsin a$ is the angle whose sine is $a$ (the one closest to zero). For example, $\arcsin\frac12 = \frac{\pi}{6}$
and $\arcsin(-1) = -\frac{\pi}{2}$.

## The other inverse functions

| Function | Domain | Range |
|---|---|---|
| $\arcsin x$ | $[-1,\,1]$ | $\left[-\frac{\pi}{2},\,\frac{\pi}{2}\right]$ |
| $\arccos x$ | $[-1,\,1]$ | $[0,\,\pi]$ |
| $\arctan x$ | all real numbers | $\left(-\frac{\pi}{2},\,\frac{\pi}{2}\right)$ |

For cosine the interval $[0,\,\pi]$ is chosen, because cosine is decreasing there. For example,
$\arccos\left(-\frac12\right) = \frac{2\pi}{3}$ and $\arctan 1 = \frac{\pi}{4}$.

## Useful identities

- $\arcsin(-x) = -\arcsin x$, $\arccos(-x) = \pi - \arccos x$.
- $\arcsin x + \arccos x = \frac{\pi}{2}$.

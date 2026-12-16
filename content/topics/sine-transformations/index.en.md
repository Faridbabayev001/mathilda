---
title: "Harmonic oscillations"
description: "Amplitude, period and phase reshape the wave"
tags: [trigonometry]
order: 13
---

A swing, a vibrating string, alternating current: these are all **harmonic oscillations**, and the same formula
describes them:

$$y = A\sin(kx + \varphi)$$

Each parameter changes the wave in its own way.

::manim{scene="AmplitudePeriodPhase"}

## Amplitude $A$

Stretches or squashes the wave vertically. The values range from $-A$ to $A$. With $A = 2$ the wave is twice as tall;
with $A = 0.5$ it is half as tall.

## Angular frequency $k$

Squeezes the wave horizontally. The period becomes

$$T = \frac{2\pi}{k}$$

With $k = 2$ the wave repeats twice as fast ($T = \pi$); with $k = 0.5$ twice as slowly ($T = 4\pi$).

## Initial phase $\varphi$

Slides the wave sideways. Since $kx + \varphi = k\left(x + \frac{\varphi}{k}\right)$, the shift is $\frac{\varphi}{k}$:
to the left when $\varphi > 0$, to the right when $\varphi < 0$.

## Example

$y = 3\sin\left(2x - \frac{\pi}{3}\right)$: amplitude $3$, period $\pi$, and the graph is the graph of $y = 3\sin 2x$
shifted $\frac{\pi}{6}$ to the right.

## In physics

An oscillation in time is written $x(t) = A\sin(\omega t + \varphi)$. Here $\omega$ is the angular frequency,
$T = \frac{2\pi}{\omega}$ is the time of one full oscillation, and $\nu = \frac{1}{T}$ is the number of oscillations
per second.

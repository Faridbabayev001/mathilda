---
title: "Tangent function"
description: "The slope of the radius, branches that run off to infinity, and asymptotes"
tags: [trigonometry]
order: 5
---

$$\tan x = \frac{\sin x}{\cos x}$$

The tangent has its own place on the unit circle too. Draw the vertical line $x = 1$, which touches the circle at
$(1,\,0)$. Extend the radius: it meets that line at height $\tan x$. This number is also the **slope** of the radius.

::manim{scene="SlopeAndAsymptotes"}

## The graph

- At $x = 0$, $\tan x = 0$. As the angle grows, the meeting point climbs.
- As $x \to \frac{\pi}{2}$ the radius becomes parallel to the line and never meets it: the tangent grows without
  bound. The line $x = \frac{\pi}{2}$ is a **vertical asymptote**; the tangent is undefined there because $\cos x = 0$.
- Negative angles mirror everything: the tangent is **odd**, $\tan(-x) = -\tan x$.

## Period

Turning the radius by $\pi$ makes it point the other way, but it stays on the same line, so its slope does not
change. That is why the period of the tangent is $\pi$, not $2\pi$:

$$\tan(x + \pi) = \tan x$$

## Properties

- Domain: $x \ne \frac{\pi}{2} + \pi k$; the range is all real numbers.
- Increasing on every interval $\left(-\frac{\pi}{2} + \pi k,\ \frac{\pi}{2} + \pi k\right)$.
- $\tan\frac{\pi}{4} = 1$: the radius at $45^\circ$ meets the line at height $1$.

The cotangent $\cot x = \frac{\cos x}{\sin x}$ is built the same way; its asymptotes are the lines $x = \pi k$.

---
title: "Antiderivative"
description: "A family of curves with the same slopes"
tags: [calculus]
order: 13
---

The derivative turns a function into its slope. The reverse question: the slope $f(x)$ is known, what is the function
itself?

If $F'(x) = f(x)$, then $F$ is an **antiderivative** of $f$. For example, $\frac12 x^2$ is an antiderivative of $x$,
because $\left(\frac12 x^2\right)' = x$.

## Why "+ C"?

The derivative of a constant is zero, so $\frac12 x^2 + 1$, $\frac12 x^2 - 2$ and so on are antiderivatives of $x$
too. Their graphs are vertical shifts of each other and **have the same slope at every $x$**.

::manim{scene="FamilyOfCurves"}

In the video, as the vertical line moves, the tangents on all the curves stay parallel. The whole family of
antiderivatives is called the **indefinite integral**:

$$\int f(x)\,dx = F(x) + C$$

## Table

| $f(x)$ | $\int f(x)\,dx$ |
|---|---|
| $x^n$ ($n \ne -1$) | $\frac{x^{n+1}}{n+1} + C$ |
| $\frac{1}{x}$ | $\ln\lvert x\rvert + C$ |
| $e^x$ | $e^x + C$ |
| $\sin x$ | $-\cos x + C$ |
| $\cos x$ | $\sin x + C$ |

## Examples

- $\int (3x^2 + 2)\,dx = x^3 + 2x + C$.
- The velocity is $v(t) = 2t$ m/s and at $t = 0$ the position is $s = 5$ m. Then $s(t) = t^2 + C$ with $C = 5$, so
  $s(t) = t^2 + 5$. The initial condition picks one curve out of the family.

---
title: "What is a differential equation"
description: "A slope field and the curves that follow it"
tags: [differential equations]
order: 1
---

In an ordinary equation the unknown is a **number**: $x^2 = 4$. In a **differential equation** the unknown is a
**function**, and the equation links the function to its derivative:

$$y' = x - y$$

The equation says: wherever the graph passes through the point $(x, y)$, the slope of its tangent must be $x - y$.

## The slope field

Even without solving the equation we can see a lot. At every point of the plane draw a short line with slope $x - y$.
For example, at $(2, 0)$ the slope is $2$, at $(1, 1)$ it is $0$, at $(0, 2)$ it is $-2$. These lines form the
**slope field** (direction field). A solution is a curve that follows these lines at every point, like a leaf carried
by a stream.

::manim{scene="SlopeField"}

## A family of solutions

All solutions of this equation are:

$$y = x - 1 + Ce^{-x}$$

Let us check: $y' = 1 - Ce^{-x}$, and $x - y = x - (x - 1 + Ce^{-x}) = 1 - Ce^{-x}$. They are equal.

$C$ can be any number, so the solution is not one curve but a **family of curves**. For $C = 0$ we get the straight
line $y = x - 1$, and the other curves approach it as $x$ grows.

## The initial condition

To pick one curve from the family it is enough to give one point it passes through. For example, if $y(0) = 1$, then
$0 - 1 + C = 1$, so $C = 2$. The solution is unique: $y = x - 1 + 2e^{-x}$.

## Euler's method

Most differential equations have no solution formula. Then we go in small steps: compute the slope at the current
point and step forward by $h$:

$$y_{n+1} = y_n + h \cdot f(x_n, y_n)$$

For $y' = x - y$, $y(0) = 1$ and $h = 0.5$: $y(0.5) \approx 1 + 0.5 \cdot (0 - 1) = 0.5$. The exact value is
$\approx 0.71$; the smaller the step, the smaller the error. This is how computers produce weather forecasts and
rocket trajectories.

## Where they appear

Laws of nature are often about rates of change: Newton's second law (acceleration depends on force), cooling,
radioactive decay, population growth, the spread of epidemics. All of these are written as differential equations.

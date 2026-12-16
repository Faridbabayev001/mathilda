---
title: "Fundamental theorem of calculus"
description: "The area grows at the rate of the height"
tags: [calculus]
order: 15
---

At first the derivative and the integral look like unrelated problems: one is about slope, the other about area.
The fundamental theorem of calculus says they are **inverses of each other**.

## The area function

Let $A(x)$ be the area under the graph of $f$ from $a$ to $x$. Increase $x$ by a small $dx$. The area gains a thin
strip of width $dx$ and height $f(x)$:

$$dA = f(x)\,dx \quad\Longrightarrow\quad A'(x) = f(x)$$

::manim{scene="AreaGrowsWithHeight"}

In the video the area is filled in above, and its value $A(x)$ is plotted below. The lower graph climbs steeply
where $f$ is large and gently where $f$ is small: the area grows **at the rate of the height**. So $A$ is an
antiderivative of $f$.

## The formula

If $F$ is any antiderivative of $f$, then

$$\int_a^b f(x)\,dx = F(b) - F(a)$$

This computes the area without any limits, using an antiderivative alone. Notation: $F(x)\big|_a^b = F(b) - F(a)$.

## Examples

- $\displaystyle\int_0^3 x^2\,dx = \frac{x^3}{3}\Big|_0^3 = 9$.
- $\displaystyle\int_0^\pi \sin x\,dx = -\cos x\,\Big|_0^\pi = 1 + 1 = 2$: one arch of the sine wave has area exactly $2$.
- $\displaystyle\int_0^3 \left(\tfrac14 x^2 + \tfrac12\right)dx = \left(\tfrac{x^3}{12} + \tfrac{x}{2}\right)\Big|_0^3 = 2.25 + 1.5 = 3.75$.

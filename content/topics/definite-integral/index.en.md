---
title: "Definite integral"
description: "Riemann rectangles grow thinner"
tags: [calculus]
order: 14
---

How do you compute the area under a curve? We know the area of a rectangle, so cut the region into **thin
rectangles**.

## Riemann sum

Split $[a,\,b]$ into $n$ pieces of width $\Delta x = \frac{b - a}{n}$. Over each piece build a rectangle of height
$f(x_i)$ and add up the areas:

$$S_n = \sum_{i=1}^{n} f(x_i)\,\Delta x$$

::manim{scene="RiemannRectangles"}

In the video, for $f(x) = \frac14 x^2 + \frac12$ on $[0,\,3]$, the rectangles get thinner: the sum is $2.75$ for
$n = 3$, $3.728$ for $n = 150$, and it approaches $3.75$. That limit is the **definite integral**:

$$\int_a^b f(x)\,dx = \lim_{n\to\infty} \sum_{i=1}^{n} f(x_i)\,\Delta x$$

The sign $\int$ is a stretched letter S (Latin *summa*), and $dx$ is the width of an infinitely thin rectangle.

## Properties

- $\int_a^b \big(f + g\big)\,dx = \int_a^b f\,dx + \int_a^b g\,dx$, $\int_a^b c\,f\,dx = c\int_a^b f\,dx$.
- $\int_a^b f\,dx + \int_b^c f\,dx = \int_a^c f\,dx$.
- Area below the $x$-axis counts as negative.

## Meaning

Besides area, the integral computes anything that is a "sum of small pieces": distance from velocity, work from
power, mass from density. For actual computation there is the fundamental theorem of calculus.

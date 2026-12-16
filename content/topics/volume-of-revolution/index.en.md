---
title: "Volume of revolution"
description: "A curve spins into a solid"
tags: [calculus]
order: 17
---

Spin the curve $y = f(x)$ on $[a,\,b]$ around the $x$-axis. You get a **solid of revolution** in space: a vase, a
goblet, a paraboloid.

## Disc method

Slice the solid into thin **discs** perpendicular to the $x$-axis. The disc at $x$ has radius $f(x)$ and thickness
$dx$, so its volume is

$$dV = \pi f(x)^2\,dx$$

Adding up the discs:

$$V = \pi \int_a^b f(x)^2\,dx$$

::manim{scene="SpinIntoSolid"}

## Example

The curve $y = \sqrt{x}$ spun on $[0,\,4]$ (the paraboloid in the video):

$$V = \pi \int_0^4 (\sqrt{x})^2\,dx = \pi \int_0^4 x\,dx = \pi \cdot \frac{x^2}{2}\Big|_0^4 = 8\pi \approx 25.1$$

Interestingly, that is exactly half of the cylinder with the same radius and height ($\pi \cdot 2^2 \cdot 4 = 16\pi$).

## Checking familiar formulas

- Cone: $y = \frac{r}{h}x$ on $[0,\,h]$: $V = \pi \int_0^h \frac{r^2}{h^2}x^2\,dx = \frac13 \pi r^2 h$.
- Sphere: $y = \sqrt{r^2 - x^2}$ on $[-r,\,r]$: $V = \pi \int_{-r}^{r} (r^2 - x^2)\,dx = \frac43 \pi r^3$.

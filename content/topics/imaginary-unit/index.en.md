---
title: "The imaginary unit"
description: "A number whose square is −1"
tags: [complex numbers]
order: 1
---

No real number has a negative square: $3^2 = 9$, $(-3)^2 = 9$, $0^2 = 0$. So the equation $x^2 + 1 = 0$ has no real
solution. Mathematicians introduced a new number: the **imaginary unit** $i$.

$$i^2 = -1$$

## Multiplication as a turn

On the number line, multiplying by $-1$ turns the line through $180^\circ$: $1$ goes to $-1$, and multiplying again
brings it back. Is there a number such that multiplying by it **twice** is the same as multiplying by $-1$? That
would be half of a half turn, a $90^\circ$ turn. Such a turn takes us off the number line: $1$ moves onto the axis
pointing up. That point is $i$.

::manim{scene="QuarterTurns"}

## Powers of $i$

Each multiplication is one more $90^\circ$ turn, and after four turns we are back where we started:

$$i^1 = i, \quad i^2 = -1, \quad i^3 = -i, \quad i^4 = 1, \quad i^5 = i, \ \dots$$

So for $i^n$ only the remainder of $n$ divided by $4$ matters. For example, $2026 = 4 \cdot 506 + 2$, so
$i^{2026} = i^2 = -1$.

## Square roots of negative numbers

With $i$ we can take square roots of negative numbers: $\sqrt{-9} = 3i$, because $(3i)^2 = 9i^2 = -9$.
The equation $x^2 + 4 = 0$ has the solutions $x = \pm 2i$.

A quadratic equation with a negative discriminant now has solutions too:

$$x^2 - 2x + 5 = 0, \qquad D = 4 - 20 = -16, \qquad x = \frac{2 \pm 4i}{2} = 1 \pm 2i$$

Numbers of the form $a + bi$ (with real $a$ and $b$) are called **complex numbers**. $a$ is the **real part** and
$b$ is the **imaginary part**.

## A bit of history

In the 16th century Cardano and Bombelli, solving cubic equations, had to compute with square roots of negative
numbers even when the final answer was an ordinary real number. The name "imaginary" dates from that time. Euler
introduced the symbol $i$ in $1777$. Today complex numbers are used every day in electrical engineering, signal
processing and quantum physics.

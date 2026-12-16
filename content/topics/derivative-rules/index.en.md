---
title: "Derivative rules"
description: "(x²)′ = 2x from a growing square"
tags: [calculus]
order: 5
---

Computing every derivative from the limit is tedious. A few rules make it easy.

## Why is $(x^2)' = 2x$?

A square with side $x$ has area $x^2$. Grow the side by a small $dx$. The area gains three pieces: two thin strips
($x \cdot dx$) and a tiny corner square ($dx^2$):

$$d(x^2) = 2x\,dx + dx^2$$

::manim{scene="GrowingSquare"}

Divide by $dx$ to get $2x + dx$. As $dx \to 0$ the corner vanishes and $(x^2)' = 2x$ remains. The same idea for a
cube gives three thin slabs: $(x^3)' = 3x^2$.

## Basic formulas

| Function | Derivative |
|---|---|
| $c$ (constant) | $0$ |
| $x^n$ | $n\,x^{n-1}$ |
| $\sqrt{x}$ | $\frac{1}{2\sqrt{x}}$ |
| $\sin x$ | $\cos x$ |
| $\cos x$ | $-\sin x$ |
| $e^x$ | $e^x$ |
| $\ln x$ | $\frac{1}{x}$ |

## Rules of computation

$$(c\,f)' = c\,f', \qquad (f \pm g)' = f' \pm g'$$

**Example.** $(3x^4 - 5x^2 + 7)' = 12x^3 - 10x$.

Products, quotients and compositions have rules of their own.

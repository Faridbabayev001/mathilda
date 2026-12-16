---
title: "Product rule"
description: "A rectangle grows two thin strips"
tags: [calculus]
order: 6
---

The derivative of a product is **not** the product of the derivatives. The correct rule is

$$(f g)' = f' g + f g'$$

## A rectangle explains it

A rectangle with sides $f$ and $g$ has area $fg$. When $x$ changes a little, the sides grow by $df$ and $dg$. The area
gains two thin strips and a small corner:

$$d(fg) = g\,df + f\,dg + df\,dg$$

::manim{scene="RectangleStrips"}

The corner $df\,dg$ is a product of two small numbers, so next to the strips it is vanishingly small. Divide by $dx$,
let $dx \to 0$, and the rule appears.

## Examples

- $(x \sin x)' = \sin x + x \cos x$.
- $(x^2 e^x)' = 2x\,e^x + x^2 e^x = e^x(x^2 + 2x)$.

## Quotient rule

The product rule also gives a formula for quotients:

$$\left(\frac{f}{g}\right)' = \frac{f' g - f g'}{g^2}$$

**Example.** $\left(\frac{x}{x+1}\right)' = \frac{(x + 1) - x}{(x+1)^2} = \frac{1}{(x+1)^2}$.

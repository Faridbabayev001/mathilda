---
title: "Rational exponents"
description: "Writing roots as fractional powers"
tags: [algebra]
order: 21
---

We know that $8^1 = 8$ and $8^0 = 1$. But what is $8^{1/3}$? If we want the rules for powers to keep working,
there is only one possible answer.

## The idea

Multiply $8^{1/3}$ by itself three times; the exponents add up:

$$8^{1/3} \cdot 8^{1/3} \cdot 8^{1/3} = 8^{1/3 + 1/3 + 1/3} = 8^1 = 8$$

So $8^{1/3}$ is the number whose cube is $8$: $8^{1/3} = \sqrt[3]{8} = 2$.

In the video the exponent from $0$ to $1$ is split into three equal steps. Each step multiplies the value by the
same number, $2$: $1 \to 2 \to 4 \to 8$.

::manim{scene="HalfwayPower"}

## The rule

$$a^{\frac{1}{n}} = \sqrt[n]{a}, \qquad a^{\frac{m}{n}} = \sqrt[n]{a^m} = \left(\sqrt[n]{a}\right)^m$$

## Examples

- $9^{1/2} = \sqrt{9} = 3$
- $27^{2/3} = \left(\sqrt[3]{27}\right)^2 = 3^2 = 9$
- $16^{-1/2} = \dfrac{1}{\sqrt{16}} = \dfrac{1}{4}$

The advantage of this notation is that roots follow the ordinary power rules too:
$\sqrt{a} \cdot \sqrt[3]{a} = a^{1/2 + 1/3} = a^{5/6}$.

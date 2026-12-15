---
title: "Logarithm rules"
description: "A product becomes a sum; the slide rule"
tags: [algebra]
order: 24
---

The most powerful property of the logarithm is that it **turns multiplication into addition**:

$$\log(ab) = \log a + \log b$$

The reason is the power rule $10^m \cdot 10^n = 10^{m+n}$: exponents add, and a logarithm is exactly an exponent.

## The slide rule

Before calculators, engineers computed with this very property. On a slide rule each number $n$ is marked at
distance $\log n$. Sliding two such rulers against each other **adds lengths**, which means it **multiplies
numbers**.

In the video, the start of the lower ruler is moved under the $2$ of the upper one. Above the lower $4$ we read
$8$: $2 \cdot 4 = 8$.

::manim{scene="SlideRule"}

## All the main rules

$$\log_a(bc) = \log_a b + \log_a c$$

$$\log_a \frac{b}{c} = \log_a b - \log_a c$$

$$\log_a b^k = k \log_a b$$

$$\log_a b = \frac{\log_c b}{\log_c a} \quad \text{(change of base)}$$

## Example

$$\log_2 40 - \log_2 5 = \log_2 \frac{40}{5} = \log_2 8 = 3$$

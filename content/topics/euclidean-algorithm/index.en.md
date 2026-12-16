---
title: "Euclidean algorithm"
description: "Cutting the largest squares off a rectangle"
tags: [number theory]
order: 5
---

To find the GCD of large numbers without factoring them, there is a method Euclid described $2300$ years ago.

## The key idea

If $a = bq + r$, any number that divides both $a$ and $b$ also divides $r = a - bq$. Therefore

$$(a, b) = (b, r)$$

Divide the larger number by the smaller, keep the remainder, and repeat until the remainder is $0$. The last non-zero
remainder is the GCD.

## Geometric meaning

Cut the largest possible squares off a $46 \times 18$ rectangle. Then do the same with the rectangle that is left, and
so on.

::manim{scene="CutSquares"}

$$\begin{aligned} 46 &= 2 \cdot 18 + 10 \\ 18 &= 1 \cdot 10 + 8 \\ 10 &= 1 \cdot 8 + 2 \\ 8 &= 4 \cdot 2 + 0 \end{aligned}$$

The last squares fill their rectangle exactly: their side is $2$. This square also tiles all the earlier squares without
gaps, so it divides both $46$ and $18$: $(46, 18) = 2$.

## Why is it fast?

Every two steps the numbers at least halve. Even for hundred-digit numbers a few hundred steps are enough, while
factoring such numbers is practically impossible. Encryption on the internet uses this algorithm too.

## Example

$(252, 198)$: $252 = 1 \cdot 198 + 54$, $198 = 3 \cdot 54 + 36$, $54 = 1 \cdot 36 + 18$, $36 = 2 \cdot 18$. Answer: $18$.

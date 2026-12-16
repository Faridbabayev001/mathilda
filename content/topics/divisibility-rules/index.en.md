---
title: "Divisibility rules"
description: "Why the digit sum works for 3 and 9"
tags: [number theory]
order: 1
---

You can tell whether a large number is divisible without dividing it. Some rules are simple:

- **by 2**: the last digit is even.
- **by 5**: the last digit is $0$ or $5$.
- **by 10**: the last digit is $0$.
- **by 4**: the number formed by the last two digits is divisible by $4$ ($316$: $16$ is).

## Divisibility by 3 and 9

A number is divisible by $3$ (or $9$) exactly when the **sum of its digits** is divisible by $3$ (or $9$).

Why? Take $372$:

$$372 = 3 \cdot 100 + 7 \cdot 10 + 2 = 3 \cdot (99 + 1) + 7 \cdot (9 + 1) + 2 = (3 \cdot 99 + 7 \cdot 9) + (3 + 7 + 2)$$

::manim{scene="DigitSum"}

Every hundred is $99 + 1$ and every ten is $9 + 1$. The $99$ and $9$ parts are always divisible by $9$ (and so by $3$).
In the video the leftover "ones" are gathered together: there are as many as the digit sum, $3 + 7 + 2 = 12$.
Divisibility depends only on that sum:

- $12$ is divisible by $3$, so $372$ is too: $372 = 3 \cdot 124$.
- $12$ is not divisible by $9$, so neither is $372$.

## Divisibility by 11

Since $10 = 11 - 1$, the digits are **added and subtracted** in turn: for $918\,082$, $2 - 8 + 0 - 8 + 1 - 9 = -22$,
which is divisible by $11$, so the number is too.

## Divisibility by 6

A number divisible by both $2$ and $3$ is divisible by $6$: $372$ is even and divisible by $3$, so $372 = 6 \cdot 62$.

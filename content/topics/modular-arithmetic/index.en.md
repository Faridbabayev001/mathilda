---
title: "Modular arithmetic"
description: "Numbers wrap around a clock"
tags: [number theory]
order: 9
---

It is $9$ o'clock. What time will it be in $5$ hours? Not $14$, but $2$. On a clock the numbers start over after $12$.
This kind of arithmetic is called **modular arithmetic**.

## Congruence

Two numbers that leave the same remainder when divided by $m$ are **congruent modulo $m$**:

$$a \equiv b \pmod m \quad\Longleftrightarrow\quad m \mid a - b$$

::manim{scene="ClockWrap"}

In the video the clock has $12$ positions ($0$ to $11$):

- $17$ steps are one full turn and $5$ more: $17 = 1 \cdot 12 + 5$, so $17 \equiv 5 \pmod{12}$.
- $9 + 5 = 14 \equiv 2$.
- $5 \cdot 7 = 35 = 2 \cdot 12 + 11 \equiv 11$.

## Rules

For addition, subtraction and multiplication you may replace the numbers by their remainders first:

$$a \equiv a',\ b \equiv b' \;\Rightarrow\; a + b \equiv a' + b',\quad a \cdot b \equiv a' \cdot b'$$

**Example.** The last digit of $7^{100}$: $7^4 = 2401 \equiv 1 \pmod{10}$, so $7^{100} = (7^4)^{25} \equiv 1$. The last
digit is $1$.

## In real life

- Days of the week: mod $7$. If today is Wednesday, in $100$ days ($100 = 14 \cdot 7 + 2$) it will be Friday.
- Divisibility rules: since $10 \equiv 1 \pmod 9$, a number is congruent to its digit sum mod $9$.
- Check digits on bank cards and internet encryption (RSA) are built on remainders.

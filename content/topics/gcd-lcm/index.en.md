---
title: "GCD and LCM"
description: "Rhythms that meet; a rectangle tiled by squares"
tags: [number theory]
order: 4
---

- **GCD** (greatest common divisor): the largest number that divides both numbers. Short notation: $(a, b)$.
- **LCM** (least common multiple): the smallest positive number divisible by both. Short notation: $[a, b]$.

## LCM: rhythms that meet

One bell rings every $12$ minutes, another every $18$. If both ring at $0$, when do they next ring together? Multiples of
$12$: $12, 24, \mathbf{36}, \ldots$; multiples of $18$: $18, \mathbf{36}, \ldots$ The first common multiple is
$[12, 18] = 36$.

::manim{scene="RhythmsAndSquares"}

## GCD: tiling with squares

We want to tile a $12 \times 18$ rectangle with equal squares, without gaps. The side of the square must divide both $12$
and $18$: it can be $1, 2, 3$ or $6$. The largest is $(12, 18) = 6$: six squares are enough.

## With prime factors

$12 = 2^2 \cdot 3$, $18 = 2 \cdot 3^2$:

- GCD: the **lower** powers of the common factors: $2 \cdot 3 = 6$;
- LCM: the **higher** powers of all the factors: $2^2 \cdot 3^2 = 36$.

## The connection

$$(a, b) \cdot [a, b] = a \cdot b, \qquad 6 \cdot 36 = 12 \cdot 18 = 216$$

Once you know the GCD, one division gives the LCM. And the Euclidean algorithm finds the GCD quickly even for large
numbers.

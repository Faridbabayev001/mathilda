---
title: "Cube of a sum"
description: "The cube (a+b)³ falls apart into eight blocks"
tags: [algebra]
order: 5
---

The square of a sum split a square into four pieces. The cube of a sum splits a **cube** with edge $a + b$
into eight blocks. Split every edge into pieces $a$ and $b$ and cut:

- **one** cube with edges $a, a, a$: $a^3$;
- **three** blocks with edges $a, a, b$: $3a^2b$;
- **three** blocks with edges $a, b, b$: $3ab^2$;
- **one** cube with edges $b, b, b$: $b^3$.

::manim{scene="CubeSplits"}

$$(a+b)^3 = a^3 + 3a^2b + 3ab^2 + b^3$$

## The coefficients

The coefficients $1, 3, 3, 1$ count the blocks of each kind. They are a row of Pascal's triangle; for
$(a+b)^4$ the coefficients are $1, 4, 6, 4, 1$.

## Check

With $a = 2$ and $b = 1$:

$$(2+1)^3 = 27 \qquad 8 + 12 + 6 + 1 = 27$$

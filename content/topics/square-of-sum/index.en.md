---
title: "Square of a sum"
description: "The square (a+b)² splits into four pieces"
tags: [algebra]
order: 3
---

A very common mistake is writing $(a+b)^2 = a^2 + b^2$. A picture shows clearly why it is wrong.

## Cut the square

Take a square of side $a + b$. Split each side into pieces of length $a$ and $b$ and draw the cuts. The square
falls into four pieces:

- a square of side $a$: $a^2$;
- a square of side $b$: $b^2$;
- **two** rectangles with sides $a$ and $b$: $ab + ab = 2ab$.

::manim{scene="SquareSplits"}

$$(a+b)^2 = a^2 + 2ab + b^2$$

$a^2 + b^2$ leaves out the two rectangles.

## Example

$$(3+2)^2 = 9 + 12 + 4 = 25$$

The formula also helps with mental arithmetic: $31^2 = (30+1)^2 = 900 + 60 + 1 = 961$.

The square of a difference is similar: $(a-b)^2 = a^2 - 2ab + b^2$.

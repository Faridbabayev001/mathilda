---
title: "Triangle inequality"
description: "Sides that are too short cannot close up"
tags: [geometry]
order: 9
---

Can any three sticks form a triangle? No. With a base of $6$ and sticks of $3$ and $4$, the free ends meet as the
sticks swing up, and a triangle forms. With sticks of $2$ and $3$, they never reach each other however they are
turned: together they are shorter than $6$.

::manim{scene="TooShortToClose"}

## The rule

Each side of a triangle is **shorter** than the sum of the other two:

$$a + b > c, \qquad a + c > b, \qquad b + c > a$$

The meaning is simple: the shortest path between two points is a straight line. Going round via the third vertex
is always longer.

## How to check

It is enough to compare the longest side with the sum of the other two.

- $5, 7, 10$: $5 + 7 = 12 > 10$, a triangle exists.
- $2, 3, 6$: $2 + 3 = 5 < 6$, no triangle.
- $3, 4, 7$: $3 + 4 = 7$, the sides lie flat on one line, a "degenerate" triangle.

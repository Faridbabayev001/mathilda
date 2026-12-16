---
title: "Adding complex numbers"
description: "Placing arrows head to tail"
tags: [complex numbers]
order: 3
---

Complex numbers are added part by part: real parts together, imaginary parts together.

$$(a + bi) + (c + di) = (a + c) + (b + d)i$$

For example, $(1 + 2i) + (3 + i) = 4 + 3i$.

## In the plane

Draw every complex number as an arrow from the origin. To add, move the second arrow to the tip of the first; the sum
is the arrow from the origin to the final tip. This is exactly vector addition: in the plane, complex numbers add like
vectors.

::manim{scene="HeadToTail"}

Whichever order we place the arrows in, we reach the same point: the two routes form a **parallelogram**, and the sum
is its diagonal. So $z_1 + z_2 = z_2 + z_1$.

## Subtraction

Subtraction also works part by part:

$$(5 + 2i) - (1 + 3i) = 4 - i$$

$z_1 - z_2$ is the arrow from the point $z_2$ to the point $z_1$. So the distance between two points is
$|z_1 - z_2|$. For example, the distance between $1 + 2i$ and $4 + 6i$ is $|3 + 4i| = 5$.

## The triangle inequality

Arrows placed head to tail form a triangle, and one side of a triangle can never be longer than the other two
together:

$$|z_1 + z_2| \le |z_1| + |z_2|$$

Equality holds only when the arrows point the same way.

## Multiplying by a real number

Multiplying a complex number by a real number $k$ multiplies both parts by $k$: $2(3 + i) = 6 + 2i$. The arrow stays
on the same line and just stretches or shrinks (and flips direction if $k < 0$).

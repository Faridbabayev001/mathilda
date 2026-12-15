---
title: "Arithmetic progression"
description: "Gauss's staircase becomes a rectangle"
tags: [algebra]
order: 25
---

In an **arithmetic progression** each term differs from the previous one by the same number. That number is the
**common difference** $d$.

$$3,\; 7,\; 11,\; 15,\; 19,\; \dots \qquad (d = 4)$$

## The n-th term

Start from the first term and add $d$ a total of $n - 1$ times:

$$a_n = a_1 + (n - 1)\,d$$

For example, the $10$th term of the sequence above is $a_{10} = 3 + 9 \cdot 4 = 39$.

## The sum: Gauss's trick

The story goes that young Gauss added the numbers from $1$ to $100$ in seconds. The idea can be seen in a picture:

- The sum $1 + 2 + \dots + 8$ is a staircase of squares.
- A rotated copy of the same staircase completes it into an $8 \times 9$ rectangle.
- So two sums make $8 \cdot 9 = 72$, and one sum is $36$.

::manim{scene="GaussStaircase"}

The general formula:

$$S_n = \frac{(a_1 + a_n)\,n}{2}$$

Gauss's problem: $1 + 2 + \dots + 100 = \frac{(1 + 100) \cdot 100}{2} = 5050$.

---
title: "Prime factorization"
description: "A factor tree"
tags: [number theory]
order: 3
---

Every composite number can be written as a product of primes. This is called its **prime factorization**.

## Factor tree

Split the number into any two factors, then split each factor again, and keep going until only primes are left.

::manim{scene="FactorTree"}

$$360 = 36 \cdot 10 = (6 \cdot 6) \cdot (2 \cdot 5) = 2 \cdot 3 \cdot 2 \cdot 3 \cdot 2 \cdot 5 = 2^3 \cdot 3^2 \cdot 5$$

## Fundamental theorem of arithmetic

Every natural number $n > 1$ factors into primes in **exactly one way** (ignoring the order of the factors). Build the
tree differently ($360 = 8 \cdot 45$) and you reach the same primes: $2^3 \cdot 3^2 \cdot 5$. The end of the video shows
this.

## A practical method

Divide by the smallest primes, one after another:

$$360 : 2 = 180,\quad 180 : 2 = 90,\quad 90 : 2 = 45,\quad 45 : 3 = 15,\quad 15 : 3 = 5,\quad 5 : 5 = 1$$

## What is it for?

- **Number of divisors**: $2^3 \cdot 3^2 \cdot 5$ has $(3+1)(2+1)(1+1) = 24$ divisors.
- **GCD and LCM**: found by comparing prime factors.
- **Simplifying fractions**: $\frac{360}{84} = \frac{2^3 \cdot 3^2 \cdot 5}{2^2 \cdot 3 \cdot 7} = \frac{30}{7}$.

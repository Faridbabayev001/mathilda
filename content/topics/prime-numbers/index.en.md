---
title: "Prime numbers"
description: "The sieve of Eratosthenes"
tags: [number theory]
order: 2
---

A natural number with exactly two divisors ($1$ and itself) is a **prime**: $2, 3, 5, 7, 11, 13, \ldots$ A number with
more than two divisors is **composite**: $12 = 2 \cdot 6 = 3 \cdot 4$. $1$ is neither prime nor composite.

Primes are the "bricks" of the natural numbers: every number is a product of them.

## Sieve of Eratosthenes

The method of the ancient Greek scholar Eratosthenes finds the primes from $2$ to $100$:

1. $2$ is prime. Cross out all its multiples ($4, 6, 8, \ldots$).
2. The next number not crossed out is $3$, also prime. Cross out its multiples.
3. Then $5$, then $7$.

::manim{scene="Sieve"}

You can stop at $11$: $11^2 = 121 > 100$. A composite number below $100$ always has a prime factor no larger than
$\sqrt{100} = 10$, so it has already been crossed out. The $25$ numbers that remain are prime.

## Is a number prime?

To check whether $n$ is prime, it is enough to divide it by the primes up to $\sqrt n$. $97$: $\sqrt{97} < 10$ and $97$
is not divisible by $2, 3, 5, 7$, so it is prime.

## Fun facts

- $2$ is the only even prime.
- There are infinitely many primes (Euclid).
- **Twin primes** differ by $2$ ($11$ and $13$, $17$ and $19$). Whether there are infinitely many of them is still
  unknown.

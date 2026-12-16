---
title: "Infinitely many primes"
description: "Euclid's proof step by step"
tags: [number theory]
order: 6
---

Primes get rarer as numbers grow. Maybe they run out at some point? Euclid proved $2300$ years ago that they **do not**.

## The proof

Suppose there are only finitely many primes and they are all in a list: $p_1, p_2, \ldots, p_k$. Multiply them all and
add $1$:

$$N = p_1 \cdot p_2 \cdot \ldots \cdot p_k + 1$$

Dividing $N$ by any prime in the list leaves remainder $1$. So $N$ is not divisible by any number in the list. But
$N > 1$ has at least one prime divisor, and that divisor is not in the list: a **contradiction**. So the list can never be
complete.

::manim{scene="EuclidProof"}

## In the video

- $\{2, 3, 5, 7\}$: $N = 211$. Dividing by $2, 3, 5, 7$ leaves remainder $1$. $211$ itself is prime and not in the list.
- $\{2, 3, 5, 7, 11, 13\}$: $N = 30031 = 59 \cdot 509$. This time $N$ is not prime, but its prime factors $59$ and $509$
  are new.

Careful: $N$ is not always prime. The proof only says that its prime factors are outside the list.

## How rare are primes?

The number of primes below $N$ is about $\dfrac{N}{\ln N}$. For example, there are $168$ primes below $1000$, and
$\frac{1000}{\ln 1000} \approx 145$. They thin out, but they never run out.

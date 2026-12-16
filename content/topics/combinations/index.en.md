---
title: "Combinations"
description: "Choosing ignores order: groups merge"
tags: [discrete mathematics]
order: 4
---

In how many ways can $k$ objects be chosen from $n$ **when order does not matter**? For example, a team of $2$ from $4$
people. Such a choice is a **combination**.

## From ordered to unordered

First choose in order: $4$ options for the first, $3$ for the second, $4 \cdot 3 = 12$ ordered pairs in all. But
"blue–green" and "green–blue" are the same team. Each team has been counted $2! = 2$ times, so divide:

$$C_4^2 = \frac{4 \cdot 3}{2!} = 6$$

::manim{scene="GroupsMerge"}

## General formula

$$C_n^k = \binom{n}{k} = \frac{n!}{k!\,(n-k)!}$$

Here $n!$ counts all orderings, $k!$ the orderings among the chosen and $(n-k)!$ the orderings among the rest. In English
texts it is usually written $\binom{n}{k}$ and read "$n$ choose $k$".

## Properties

- $\binom{n}{k} = \binom{n}{n-k}$: choosing $k$ people is the same as choosing the $n - k$ who are left out.
- $\binom{n}{0} = \binom{n}{n} = 1$.
- $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$: the rule of Pascal's triangle.

## Examples

- A "$6$ from $49$" lottery: $\binom{49}{6} = 13\,983\,816$ options.
- $10$ people all shake hands: $\binom{10}{2} = 45$ handshakes.

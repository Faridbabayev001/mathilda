---
title: "Logarithm"
description: "How many doublings does it take? The mirror of the exponential"
tags: [algebra]
order: 23
---

A **logarithm** asks a question: *to which power must we raise the base to get the given number?*

$$\log_2 8 = 3, \quad \text{because} \quad 2^3 = 8$$

In other words, $\log_2 8$ answers "starting from $1$, **how many doublings** reach $8$?": $1 \to 2 \to 4 \to 8$,
three times.

## Definition

$$\log_a b = c \quad\Longleftrightarrow\quad a^c = b \qquad (a > 0,\; a \ne 1,\; b > 0)$$

Examples: $\log_{10} 1000 = 3$, $\log_3 9 = 2$, $\log_2 1 = 0$, $\log_2 \tfrac12 = -1$.

::manim{scene="CountTheDoublings"}

## The graph: a mirror of the exponential

The logarithm is the **inverse** of the exponential function. So the graph of $y = \log_2 x$ is the reflection
of $y = 2^x$ across the line $y = x$: the point $(2, 4)$ becomes $(4, 2)$.

- It is defined only for $x > 0$.
- It passes through $(1, 0)$.
- It grows very slowly: $\log_2 1024 = 10$.

## Special logarithms

$\log x$ or $\lg x$ is $\log_{10} x$ (the common logarithm), and $\ln x = \log_e x$ is the natural logarithm,
$e \approx 2.718$.

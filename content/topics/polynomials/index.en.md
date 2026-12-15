---
title: "Polynomials"
description: "The higher the degree, the more the graph turns"
tags: [algebra]
order: 7
---

A **polynomial** is a sum of powers of $x$, each multiplied by a number:

$$a_n x^n + \dots + a_2 x^2 + a_1 x + a_0$$

The highest power $n$ is the **degree** of the polynomial. For example, $3x^2 - x + 5$ has degree two and
$x^3 - 2x$ has degree three.

## Degree and the shape of the graph

- $n = 1$: a straight line, no turns.
- $n = 2$: a parabola, one turn.
- $n = 3$: up to two turns.
- $n = 4$: up to three turns.

::manim{scene="TurnsWithDegree"}

The general rule: the graph of a degree-$n$ polynomial turns at most $n - 1$ times and crosses the $x$-axis
at most $n$ times. Those crossing points are the **roots** of the polynomial: there its value is zero.

## Operations

To add polynomials, combine the terms with the same power:

$$(2x^2 + 3x) + (x^2 - x + 4) = 3x^2 + 2x + 4$$

To multiply, multiply every term by every term; the degrees add up: a degree-two polynomial times a degree-one
polynomial has degree three.

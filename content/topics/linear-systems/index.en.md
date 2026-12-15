---
title: "Systems of linear equations"
description: "Two equations, two lines; the solution is where they cross"
tags: [algebra]
order: 10
---

Two equations in two unknowns form a **system**:

$$\begin{cases} x + y = 5 \\ y = x + 1 \end{cases}$$

Solving the system means finding the pair $x$, $y$ that satisfies both equations **at the same time**.

## The graphical method

The graph of each linear equation is a straight line. A point satisfying both equations lies on both lines: it is
their **intersection point**. Here the lines cross at $(2, 3)$: $x = 2$, $y = 3$.

## Substitution

From the second equation, $y = x + 1$. Put it into the first one:

$$x + (x + 1) = 5 \;\Rightarrow\; 2x = 4 \;\Rightarrow\; x = 2, \quad y = 3$$

::manim{scene="TwoLinesMeet"}

## Is there always exactly one solution?

- If the lines **cross**: one solution.
- If the lines are **parallel** (for example $y = x + 1$ and $y = x - 2$): they never meet, so there is no solution ($\varnothing$).
- If the lines **coincide**: infinitely many solutions.

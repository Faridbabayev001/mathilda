---
title: "Order of operations"
description: "Brackets, then multiplication and division, then addition and subtraction"
tags: [arithmetic]
order: 6
---

When an expression has several operations, the order in which we do them changes the answer. So that
everyone gets the same answer, there is an agreed rule:

1. First, everything inside **brackets**.
2. Then **multiplication** and **division** (left to right).
3. Last, **addition** and **subtraction** (left to right).

## Step by step

Let's work out $2 + 3 \cdot (8 - 4)$:

$$2 + 3 \cdot (8 - 4) = 2 + 3 \cdot 4 = 2 + 12 = 14$$

::manim{scene="ReduceStepByStep"}

## Why does multiplication come first?

$2 + 3 \cdot 4$ means "two, plus three times four": $2$ dots and $3$ rows of $4$ dots. That is $14$ dots
in total. If we want to add $2 + 3$ first, we have to say so with brackets: $(2 + 3) \cdot 4$ is $5$ rows,
which is $20$ dots.

$$2 + 3 \cdot 4 = 14 \qquad (2 + 3) \cdot 4 = 20$$

::manim{scene="WhyMultiplyFirst"}

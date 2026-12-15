---
title: "Patterns in the multiplication table"
description: "Knowing half of the table is enough"
tags: [arithmetic]
order: 4
---

In the multiplication table, the cell where a row meets a column holds their product. For example, row $3$
and column $4$ meet at $12$. Learning the table becomes easier once we see its structure.

## The diagonal: squares

Along the diagonal from the top-left to the bottom-right corner, each number is multiplied by itself:
$1, 4, 9, 16, \dots, 81$. These are the **squares**: $n \cdot n = n^2$.

## The two halves are the same

$3 \cdot 4$ and $4 \cdot 3$ sit in two different cells, yet both hold $12$. This is true for every pair,
because $a \cdot b = b \cdot a$. So the table is **symmetric** about the diagonal: fold the upper half along
the diagonal and it lands exactly on the lower half.

::manim{scene="TableSymmetry"}

As a result, the $81$-cell table really has only $45$ different products to learn (the $9$ on the diagonal
and the $36$ in one of the halves).

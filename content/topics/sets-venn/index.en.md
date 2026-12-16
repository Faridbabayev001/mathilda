---
title: "Sets and Venn diagrams"
description: "Union, intersection and difference"
tags: [discrete mathematics]
order: 1
---

A **set** is a collection of objects (elements): $A = \{2, 4, 6, 8, 10\}$. Order and repetition do not matter. "$x$
belongs to $A$" is written $x \in A$. The set with no elements is the **empty set**: $\varnothing$.

## Venn diagram

It is convenient to draw sets as circles and all the elements under consideration (the universal set $U$) as a
rectangle.

In the video $U = \{1, 2, \ldots, 10\}$, $A$ is the even numbers and $B$ the multiples of $3$.

::manim{scene="VennRegions"}

## Operations

- **Union** $A \cup B$: elements in at least one of them: $\{2, 3, 4, 6, 8, 9, 10\}$.
- **Intersection** $A \cap B$: elements in both: $\{6\}$.
- **Difference** $A \setminus B$: elements in $A$ but not in $B$: $\{2, 4, 8, 10\}$.
- **Complement** $\bar A$: elements of $U$ not in $A$: $\{1, 3, 5, 7, 9\}$.

## Counting elements

In a union the intersection is counted twice, so it is subtracted once:

$$|A \cup B| = |A| + |B| - |A \cap B| = 5 + 3 - 1 = 7$$

**Example.** In a class, $18$ students like football, $12$ like chess and $5$ like both. Those who like at least one
number $18 + 12 - 5 = 25$.

## Subsets

If every element of $A$ is also in $B$, then $A$ is a **subset** of $B$: $A \subseteq B$. A set with $n$ elements has
$2^n$ subsets: each element is either taken or not.

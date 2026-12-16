---
title: "Mathematical induction"
description: "Falling dominoes"
tags: [discrete mathematics]
order: 6
---

How can you prove a statement for **all** natural numbers? Checking them one by one is impossible. That is what
**mathematical induction** is for.

## Two steps

1. **Base case**: the statement holds for $n = 1$, $P(1)$.
2. **Inductive step**: if it holds for some $k$, it holds for $k + 1$, $P(k) \Rightarrow P(k+1)$.

Then the statement holds for every $n$.

::manim{scene="FallingDominoes"}

Picture a row of dominoes. The first one falls (base case), and every falling domino knocks over the next one
(inductive step). So they all fall, however long the row is.

## Example

$$1 + 2 + \ldots + n = \frac{n(n+1)}{2}$$

- **Base case**: $n = 1$: $1 = \frac{1 \cdot 2}{2}$. True.
- **Inductive step**: suppose $1 + \ldots + k = \frac{k(k+1)}{2}$. Add $k + 1$ to both sides:

$$1 + \ldots + k + (k+1) = \frac{k(k+1)}{2} + (k + 1) = \frac{(k+1)(k+2)}{2}$$

This is exactly the formula for $n = k + 1$. Done.

## Careful

Both steps matter. An inductive step without a base case proves nothing: for the claim $n = n + 1$ the step works,
yet the claim is true for no $n$. If the first domino does not fall, none of them do.

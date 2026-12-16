---
title: "Counting principle"
description: "A tree of choices branching"
tags: [discrete mathematics]
order: 2
---

If a choice is made in several steps, with $n_1$ options at the first step, $n_2$ at the second, and so on, the total
number of outcomes is the **product**:

$$n_1 \cdot n_2 \cdot \ldots \cdot n_k$$

## Tree

First pick one of $3$ colours, then one of $2$ shapes (a square or a triangle). Each colour branches into $2$:

::manim{scene="ChoiceTree"}

$$3 \cdot 2 = 6$$

Every leaf of the tree is one outcome. Since the branches always come in the same number, there is no need to count the
leaves one by one: multiplying is enough.

## Examples

- $3$ shirts, $2$ pairs of trousers and $4$ pairs of shoes: $3 \cdot 2 \cdot 4 = 24$ outfits.
- A $4$-digit PIN: $10$ digits in each place, $10^4 = 10\,000$ options.
- A number plate like "$12$-$AB$-$345$": $10^2 \cdot 26^2 \cdot 10^3$ options (with a $26$-letter alphabet).

## Addition rule

If the choice is made **either** from the first group **or** from the second (not both), the options are **added**. A
café offers $5$ soups **or** $3$ salads: $5 + 3 = 8$ options. "And" means multiply, "or" means add.

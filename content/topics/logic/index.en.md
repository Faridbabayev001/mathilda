---
title: "Logic"
description: "Truth tables"
tags: [discrete mathematics]
order: 7
---

In mathematical logic a **statement** is a sentence that is either true ($1$) or false ($0$). "$7$ is prime" is true;
"$2 > 5$" is false. Statements are combined with connectives, and the truth of a compound statement is given by a
**truth table**.

::manim{scene="TruthTables"}

## Basic operations

- **Negation** $\lnot A$ ("not $A$"): false when $A$ is true, true when $A$ is false.
- **Conjunction** $A \land B$ ("$A$ and $B$"): true only when both are true.
- **Disjunction** $A \lor B$ ("$A$ or $B$"): true when at least one is true.
- **Implication** $A \Rightarrow B$ ("if $A$ then $B$"): false only when $A$ is true and $B$ is false.

The last two rows of the implication can be surprising: when $A$ is false, $A \Rightarrow B$ counts as true. The promise
"if it rains, I will take an umbrella" is not broken on a day without rain.

## De Morgan's laws

$$\lnot(A \land B) \equiv \lnot A \lor \lnot B, \qquad \lnot(A \lor B) \equiv \lnot A \land \lnot B$$

"Not both hot and sunny" = "either not hot or not sunny". You can check this row by row in the table.

## Where it is needed

- In proofs: $A \Rightarrow B$ is equivalent to $\lnot B \Rightarrow \lnot A$ (proof by contradiction relies on this).
- In computers: a processor is made of billions of "and", "or" and "not" gates.
- In programming: `if` conditions are exactly such expressions.

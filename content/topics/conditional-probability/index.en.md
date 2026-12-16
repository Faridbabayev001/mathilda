---
title: "Conditional probability"
description: "An area model narrows down to the given part"
tags: [probability]
order: 7
---

Sometimes extra information changes a probability. The probability of $A$ once we know "$B$ happened" is the
**conditional probability**, written $P(A \mid B)$.

$$P(A \mid B) = \frac{P(A \cap B)}{P(B)}$$

## Area model

Split a square of area $1$ into probabilities:

- the left column is the event $A$: $P(A) = 0.4$;
- within $A$, the share of $B$ is one half: $0.4 \cdot 0.5 = 0.2$;
- outside $A$, the share of $B$ is one quarter: $0.6 \cdot 0.25 = 0.15$.

::manim{scene="AreaModel"}

We know that $B$ happened. So everything outside $B$ is no longer possible: our "world" shrinks to the $B$ strip. Its
area is $0.2 + 0.15 = 0.35$. The part of that strip that lies in $A$ is

$$P(A \mid B) = \frac{0.2}{0.35} = \frac47 \approx 0.57$$

Before the information, $P(A) = 0.4$; once we know $B$, $A$ became more likely.

## Example: a medical test

A disease affects $1\%$ of people. The test is positive for $99\%$ of the sick, but it is also wrongly positive for
$5\%$ of the healthy. If the test is positive, the probability that the person is sick is

$$\frac{0.01 \cdot 0.99}{0.01 \cdot 0.99 + 0.99 \cdot 0.05} \approx 0.17$$

Only $17\%$! Because there are so many healthy people, their false positives outnumber the true positives of the sick.
This calculation is called **Bayes' formula**.

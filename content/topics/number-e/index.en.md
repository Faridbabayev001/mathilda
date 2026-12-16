---
title: "The number e"
description: "Compound interest with ever more steps"
tags: [calculus]
order: 12
---

Put $1$ dollar in a bank at $100\%$ interest a year. At the end of the year you have $2$. What if the interest is
paid twice a year? $50\%$ every half year: $1 \cdot 1.5 \cdot 1.5 = 2.25$. Monthly, in $12$ steps:
$\left(1 + \frac{1}{12}\right)^{12} \approx 2.613$.

In general, with the year split into $n$ steps:

$$\left(1 + \frac{1}{n}\right)^n$$

::manim{scene="CompoundSteps"}

With more steps the amount grows, but not without bound: it approaches a certain number. That number is called
**$e$**:

$$e = \lim_{n\to\infty} \left(1 + \frac{1}{n}\right)^n = 2.718281828\ldots$$

| $n$ | $1$ | $2$ | $12$ | $365$ | $10^6$ |
|---|---|---|---|---|---|
| $\left(1 + \frac1n\right)^n$ | $2$ | $2.25$ | $2.6130$ | $2.7146$ | $2.7183$ |

## Why is $e$ special?

- Like $\pi$, $e$ is irrational, even transcendental.
- The function $y = e^x$ is its own derivative: $(e^x)' = e^x$. At every point of the graph the slope equals the
  height.
- The logarithm to base $e$ is the **natural logarithm**: $\ln x = \log_e x$, and $(\ln x)' = \frac{1}{x}$.

## Where does it show up?

Continuous interest, population growth, radioactive decay, cooling: wherever the rate of change is proportional to
the amount itself, the function $e^{kt}$ appears.

## Another formula

$$e = 1 + \frac{1}{1!} + \frac{1}{2!} + \frac{1}{3!} + \ldots$$

Just $10$ terms give $e$ to $7$ decimal places.

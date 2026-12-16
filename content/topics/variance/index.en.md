---
title: "Spread and variance"
description: "Points spread out around the mean"
tags: [probability]
order: 3
---

Two classes can have the same average grade, yet in one everyone is about average, while the other has both top
students and struggling ones. The mean does not see this. To measure the **spread** we use the variance.

## Definition

Find how far each value **deviates** from the mean ($x_i - \bar x$), square it, and take the average:

$$\sigma^2 = \frac{1}{n}\sum_{i=1}^{n} (x_i - \bar x)^2$$

Geometrically: build a square on each deviation. The variance is the **average area** of these squares.

::manim{scene="SpreadAroundMean"}

The video shows two data sets, both with mean $5$:

- $4,\ 5,\ 5,\ 6$: the squares are small, $\sigma^2 = \frac{1 + 0 + 0 + 1}{4} = 0.5$;
- $1,\ 3,\ 7,\ 9$: the squares are large, $\sigma^2 = \frac{16 + 4 + 4 + 16}{4} = 10$.

## Standard deviation

The variance is measured in the square of the data's unit (for example cm²). So its square root is often used instead:

$$\sigma = \sqrt{\sigma^2}$$

In the examples $\sigma \approx 0.71$ and $\sigma \approx 3.16$. Roughly speaking, $\sigma$ is the typical distance of
a value from the mean.

## Why squares?

The plain sum of the deviations is always zero: the positive and negative ones cancel out. Squaring makes them all
positive and gives large deviations more weight.

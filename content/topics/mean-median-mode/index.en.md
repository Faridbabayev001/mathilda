---
title: "Mean, median and mode"
description: "The mean is the balance point"
tags: [probability]
order: 1
---

With a lot of numbers we want to describe them with one: what is the "typical" value? There are three main ways.

Sample data: $1,\ 3,\ 3,\ 3,\ 5,\ 6,\ 7,\ 12$.

## Mean

Add up all the numbers and divide by how many there are:

$$\bar x = \frac{x_1 + x_2 + \ldots + x_n}{n} = \frac{40}{8} = 5$$

Imagine every number as an equal weight on a beam. The beam balances **exactly at the mean**.

::manim{scene="BalancePoint"}

## Median

The value in the **middle** when the numbers are sorted. Half the numbers are below it, half above. With an even count,
take the average of the two middle numbers: $\mathrm{Me} = \frac{3 + 5}{2} = 4$.

## Mode

The most frequent value: $\mathrm{Mo} = 3$ (three times).

## Which one to use?

The mean is sensitive to extreme values. Change $12$ to $100$ in the example and the mean becomes $16$, while the median
stays $4$. That is why for data with a few very large values, such as salaries or house prices, the **median** is often
the better measure. The mode also works for data that are not numbers, like the best-selling shoe size.

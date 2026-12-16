---
title: "Normal distribution"
description: "A Galton board fills a bell curve"
tags: [probability]
order: 9
---

Heights, exam scores, measurement errors: the histograms of many quantities share one shape, a **bell** that is tall in
the middle and falls off symmetrically to both sides. This is the **normal distribution**.

## Galton board

A ball falls through rows of pegs and at each peg goes left or right at random. After $10$ rows it lands in the bin
matching the number of steps it took to the right.

::manim{scene="GaltonBoard"}

To reach an outer bin the ball has to go the same way every time, which is unlikely. Many paths lead to the middle
bins. In the video $600$ balls land like this: $0,\ 8,\ 24,\ 70,\ 115,\ 138,\ 133,\ 81,\ 26,\ 5,\ 0$. The histogram is
very close to the bell curve.

## Why is it everywhere?

The **central limit theorem**: the sum of many small independent effects is approximately normal. Height is the sum of
many genes and conditions, and a measurement error is the sum of many small errors.

## The curve

$$f(x) = \frac{1}{\sigma\sqrt{2\pi}}\, e^{-\frac{(x - \mu)^2}{2\sigma^2}}$$

Two parameters are enough: $\mu$ (the mean, the centre of the bell) and $\sigma$ (the standard deviation, its width). The
total area under the curve is $1$.

## The 68–95–99.7 rule

- about $68\%$ of the values lie within $\mu \pm \sigma$;
- $95\%$ within $\mu \pm 2\sigma$;
- $99.7\%$ within $\mu \pm 3\sigma$.

**Example.** If heights are distributed with $\mu = 170$ cm and $\sigma = 7$ cm, about $95\%$ of people are between
$156$ and $184$ cm tall.

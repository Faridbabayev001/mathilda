---
title: "Addition formulas"
description: "A geometric proof with two rotations in a row"
tags: [trigonometry]
order: 7
---

$\sin(\alpha + \beta)$ is not $\sin\alpha + \sin\beta$. For example, $\sin(30^\circ + 60^\circ) = 1$, but
$\sin 30^\circ + \sin 60^\circ \approx 1.37$. The correct formula is

$$\sin(\alpha + \beta) = \sin\alpha\cos\beta + \cos\alpha\sin\beta$$

## A geometric proof

Rotate a segment of length $1$ first by $\alpha$ and then by another $\beta$. The height of its tip is
$\sin(\alpha + \beta)$.

1. Build a right triangle with hypotenuse $1$ and angle $\beta$. Its legs are $\cos\beta$ and $\sin\beta$; the
   $\cos\beta$ leg lies at the angle $\alpha$.
2. The tip of the $\cos\beta$ leg is at height $\sin\alpha \cdot \cos\beta$.
3. The $\sin\beta$ leg makes the angle $\alpha$ with the vertical, so its vertical part is $\cos\alpha \cdot \sin\beta$.
4. The two heights add up to the full height of the tip.

::manim{scene="SineOfSum"}

## All the formulas

$$\sin(\alpha \pm \beta) = \sin\alpha\cos\beta \pm \cos\alpha\sin\beta$$

$$\cos(\alpha \pm \beta) = \cos\alpha\cos\beta \mp \sin\alpha\sin\beta$$

$$\tan(\alpha \pm \beta) = \frac{\tan\alpha \pm \tan\beta}{1 \mp \tan\alpha\tan\beta}$$

The subtraction formulas follow from the addition formulas by replacing $\beta$ with $-\beta$.

## Example

$$\sin 75^\circ = \sin(45^\circ + 30^\circ) = \frac{\sqrt2}{2}\cdot\frac{\sqrt3}{2} + \frac{\sqrt2}{2}\cdot\frac12 = \frac{\sqrt6 + \sqrt2}{4}$$

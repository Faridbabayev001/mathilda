---
title: "Limit of a function"
description: "As x gets close, f(x) gets close"
tags: [calculus]
order: 2
---

The function

$$f(x) = \frac{x^2 - 1}{x - 1}$$

is undefined at $x = 1$: it gives $\frac{0}{0}$. But what does $f(x)$ approach as $x$ approaches $1$?

::manim{scene="ApproachFromBothSides"}

In the video $x$ approaches $1$ from the left ($0.9$, $0.99$, $0.999$) and from the right ($1.1$, $1.01$, $1.001$). In
both cases $f(x)$ approaches $2$. The graph is the line $y = x + 1$ with a "hole" at $(1,\,2)$. So

$$\lim_{x \to 1} \frac{x^2 - 1}{x - 1} = 2$$

## Definition

If $f(x)$ gets as close as we like to $L$ whenever $x$ is close enough to $a$ ($x \ne a$), then $L$ is the limit of $f$
at $a$: $\lim_{x\to a} f(x) = L$.

The key point: the limit does not depend on $f(a)$. The function may not even be defined at $a$ and still have a limit
there.

## One-sided limits

The limits from the left and from the right are written $\lim_{x\to a^-} f(x)$ and $\lim_{x\to a^+} f(x)$. The limit
exists only when they are **equal**. For example, $\frac{|x|}{x}$ has left limit $-1$ and right limit $1$ at $0$, so
it has no limit there.

## How to compute

- Simplify: $\frac{x^2 - 1}{x - 1} = \frac{(x-1)(x+1)}{x-1} = x + 1 \to 2$.
- A famous limit: $\displaystyle\lim_{x\to 0} \frac{\sin x}{x} = 1$ (angle in radians).

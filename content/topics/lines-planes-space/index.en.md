---
title: "Lines and planes in space"
description: "A rotating 3D view"
tags: [geometry]
order: 34
---

In a plane, two lines either cross or are parallel. In space there are more possibilities. A **plane** is an
endless flat surface, named with Greek letters: $\alpha$, $\beta$.

## A line and a plane

| Position | Notation | Common points |
|---|---|---|
| The line **lies in** the plane | $c \subset \alpha$ | infinitely many |
| The line is **parallel** to the plane | $b \parallel \alpha$ | none |
| The line **cuts** the plane | $a \cap \alpha = \{P\}$ | one |

If a line that cuts the plane is perpendicular to **every** line in the plane through its foot, it is
**perpendicular to the plane**: $a \perp \alpha$. To check this, it is enough for it to be perpendicular to two
crossing lines in the plane.

::manim{scene="RotatingView"}

## Skew lines

In space, two lines can neither meet nor be parallel. Such lines are **skew**: they run in different directions on
different "levels". The lines $a$ and $b$ in the video are skew. A bridge and a road passing underneath it are an
everyday example.

## What determines a plane?

- three points not on one line;
- a line and a point not on it;
- two crossing lines, or two parallel lines.

That is why a three-legged stool never wobbles: the tips of three legs always lie in one plane.

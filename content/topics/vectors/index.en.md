---
title: "Vectors"
description: "Arrows with length and direction"
tags: [linear algebra]
order: 1
---

Some quantities are fully described by a single number: mass, temperature, time. These are **scalars**. For others,
direction matters too: velocity, force, displacement. "$5$ km north" and "$5$ km south" are different things. Such
quantities are described by **vectors**.

## What is a vector?

A vector is a **directed segment**, that is, an arrow. It has two properties:

- **length** (magnitude): $|\vec a|$;
- **direction**.

::manim{scene="ArrowsWithDirection"}

## Equal vectors

Vectors with the same length and the same direction are **equal**, no matter where they start. In the video several
copies of $\vec a$ are drawn in different places: they are all the same vector $\vec a$. The vector $\vec b$ has the
same length but a different direction, so it is a different vector.

## Special vectors

- The **opposite vector** $-\vec a$: same length, opposite direction.
- The **zero vector** $\vec 0$: length zero; its start and end coincide.
- A **unit vector** has length $1$. It only shows a direction.

## Notation

The vector from point $A$ to point $B$ is written $\overrightarrow{AB}$. Then $\overrightarrow{BA} = -\overrightarrow{AB}$.

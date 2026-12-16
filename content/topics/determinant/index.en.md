---
title: "Determinant"
description: "How much a transformation scales area"
tags: [linear algebra]
order: 7
---

A linear transformation turns the unit square (with sides $\vec i$ and $\vec j$) into a parallelogram. The area of that
parallelogram is the **determinant** of the matrix. Since the transformation scales the area of every shape by the
same factor, the determinant is the "area factor".

$$\det\begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc$$

::manim{scene="AreaScales"}

## In the video

- $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$: $\det = 2 \cdot 2 - 1 \cdot 1 = 3$. The square of area $1$ becomes a
  parallelogram of area $3$.
- $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$: $\det = -1$. The area does not change, but $\vec i$ and $\vec j$ swap
  places: the plane is flipped over.

## What the sign means

- $\det > 0$: the orientation is preserved.
- $\det < 0$: the plane is flipped, as in a mirror.
- $\det = 0$: the plane is squashed onto a line or a point and the area becomes zero. Such a transformation has no
  inverse.

## Properties

- $\det(AB) = \det A \cdot \det B$: the area factors of two transformations multiply.
- A matrix with collinear columns has determinant zero.

**Example.** $\det\begin{pmatrix} 3 & 6 \\ 1 & 2 \end{pmatrix} = 6 - 6 = 0$: the second column is twice the first.

## Systems of equations

The system $\begin{cases} ax + by = e \\ cx + dy = f \end{cases}$ has a unique solution exactly when $ad - bc \ne 0$.

---
title: "Matrices as transformations"
description: "The whole grid warps"
tags: [linear algebra]
order: 6
---

A $2 \times 2$ **matrix** is a table of four numbers. It can be understood as a **transformation** that moves the whole
plane.

## Columns = where $\vec i$ and $\vec j$ land

In the matrix

$$\begin{pmatrix} 2 & 1 \\ 0 & 1 \end{pmatrix}$$

the first column $(2,\,0)$ is the new position of $\vec i$ and the second column $(1,\,1)$ is the new position of
$\vec j$. Everything else follows: the whole coordinate grid moves along with $\vec i$ and $\vec j$.

::manim{scene="GridWarps"}

In the video the grid warps, but:

- straight lines stay straight;
- parallel lines stay parallel;
- the origin stays put.

Such transformations are called **linear**.

## Multiplying a matrix by a vector

Since $(x,\,y) = x\vec i + y\vec j$, its new position is $x \cdot (\text{column 1}) + y \cdot (\text{column 2})$:

$$\begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} ax + by \\ cx + dy \end{pmatrix}$$

In the video the vector $(1,\,1)$ goes to $(3,\,1)$.

## Familiar transformations

- Rotation by $90^\circ$: $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ (at the end of the video).
- Scaling by $k$: $\begin{pmatrix} k & 0 \\ 0 & k \end{pmatrix}$.
- Reflection in the $x$-axis: $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$.

Applying two transformations one after another means **multiplying** their matrices.

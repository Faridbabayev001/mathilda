---
title: "Translation, rotation and reflection"
description: "Each motion moves the shape but never changes it"
tags: [geometry]
order: 26
---

A **rigid motion** moves a shape without changing its size or shape. All distances and angles are kept. There are
three basic motions.

## Translation

Every point slides by the **same vector**: the same direction and the same distance. The shape does not turn.

$$(x, y) \;\to\; (x + a,\; y + b)$$

## Rotation

Every point turns about a **centre** by the **same angle**. The centre itself stays put.

$$90^\circ \text{ rotation}: \quad (x, y) \;\to\; (-y,\; x)$$

## Reflection

Every point jumps to the other side of a line, at the same distance. The shape is **flipped** as in a mirror:
left becomes right.

$$\text{in the } y\text{-axis}: \quad (x, y) \;\to\; (-x,\; y)$$

::manim{scene="ThreeMotions"}

In the video one flag is translated, then rotated, then reflected. Its size stays the same at every step.

## What is kept?

All three motions keep lengths, angles and areas. The difference is **orientation**: translations and rotations
keep the clockwise order of the vertices, while a reflection reverses it.

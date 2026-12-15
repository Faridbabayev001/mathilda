---
title: "Cavalieri's principle"
description: "A stack of coins, pushed sideways"
tags: [geometry]
order: 33
---

Build two stacks from the same coins: one straight, one leaning. Which has the larger volume? Neither! Both stacks
hold the same coins, just arranged differently.

## The principle

If two solids have the same height and, **at every height**, their cross-sections have equal areas, then their
volumes are equal:

$$S_1(h) = S_2(h) \text{ for every } h \;\Rightarrow\; V_1 = V_2$$

::manim{scene="ShearedStack"}

In the video, a horizontal plane moves up through the stacks and at every height cuts the same size of coin from
both.

## Consequences

- An **oblique prism** has the same volume as a straight one: $V = S h$, where $h$ is the vertical height, not the
  slanted edge.
- All pyramids with equal base areas and equal heights have the same volume.
- Archimedes, and later Cavalieri, used this idea to find the volume of a sphere.

Bonaventura Cavalieri stated the principle in 1635; it was one of the first steps towards integral calculus.

---
title: "Graphs"
description: "The bridges of Königsberg"
tags: [discrete mathematics]
order: 8
---

A **graph** consists of points (**vertices**) and lines joining them (**edges**). The shape and length of the lines do
not matter; only what is connected to what does. A metro map, a network of friends, a road system: they are all graphs.

## The bridges of Königsberg

In the 18th century a river divided the city of Königsberg (today Kaliningrad) into four parts, joined by $7$ bridges.
The question: is there a walk that crosses every bridge **exactly once**?

In $1736$ Leonhard Euler replaced the map with a graph: every piece of land became a vertex, every bridge an edge.

::manim{scene="KonigsbergBridges"}

## Degree

The number of edges at a vertex is its **degree**. In Königsberg the degrees are $5$, $3$, $3$, $3$.

Each time a walk passes through a vertex, it arrives by one edge and leaves by another, using edges in pairs. So every
vertex except the start and the end must have **even** degree. A walk using every edge once (an Euler path) exists only
when the number of odd-degree vertices is $0$ or $2$. In Königsberg all four are odd: such a walk is **impossible**.

## Handshake lemma

Every edge has two ends, so the degrees add up to twice the number of edges:

$$\sum \deg v = 2|E|, \qquad 5 + 3 + 3 + 3 = 14 = 2 \cdot 7$$

It follows that the number of odd-degree vertices is always even.

## Where graphs are used

Shortest routes in navigation apps, computer networks, "people you may know" suggestions, the structure of molecules:
all of these are built on graphs.

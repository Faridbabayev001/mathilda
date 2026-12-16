---
title: "Charts and diagrams"
description: "The same data as bars, a pie and a line"
tags: [probability]
order: 2
---

Numbers are exact in a table, but the eye takes them in faster as a picture. The same data can be shown with different
charts, and each has its own strength.

Example: the number of students in a class who chose each of four sports: $5$, $3$, $8$, $4$ (total $20$).

::manim{scene="SameDataThreeWays"}

## Bar chart

Each value is a bar of that height. It is the best for **comparison**: the largest and the smallest stand out at once.
Bars should start at zero, otherwise differences look exaggerated.

## Pie chart

Each value is a slice of the circle with an angle proportional to its **share**:

$$\text{angle} = \frac{\text{value}}{\text{total}} \cdot 360^\circ, \qquad \frac{8}{20} \cdot 360^\circ = 144^\circ = 40\%$$

It answers "how much of the whole?". With many slices it becomes hard to read.

## Line chart

The points are joined by straight lines. It is used to show **change over time**: temperature, prices, population. In
the video it is just another form of the same numbers; for categories, bars are the better fit.

## Histogram

For continuous measurements (height, weight), the values are grouped into intervals and the count in each interval is
shown as a bar. The bell-shaped picture in the normal distribution topic is a histogram.

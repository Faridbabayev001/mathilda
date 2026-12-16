---
title: "Number bases"
description: "Counting in binary with on/off lights"
tags: [number theory]
order: 8
---

We use the **decimal** system: $10$ digits, and each place is worth $10$ times the one before:

$$372 = 3 \cdot 100 + 7 \cdot 10 + 2 \cdot 1$$

There is nothing special about $10$: it was probably chosen just because we have ten fingers. Any number can be a base.

## Binary

In binary there are only two digits, $0$ and $1$, and the places are worth $1, 2, 4, 8, 16, \ldots$ (powers of two).
Picture each place as a lamp: on ($1$) or off ($0$).

::manim{scene="BinaryLights"}

As you count, the lamps change like a car's odometer: when the rightmost lamp goes from $1$ to $0$, the next one to the
left switches on.

$$13 = 8 + 4 + 1 = 1 \cdot 8 + 1 \cdot 4 + 0 \cdot 2 + 1 \cdot 1 = 1101_2$$

## From decimal to binary

Divide by $2$ repeatedly, write down the remainders and read them **backwards**:
$13 \to 6\ (1) \to 3\ (0) \to 1\ (1) \to 0\ (1)$, giving $1101_2$.

## Where is it used?

Computers work in binary: a transistor either lets current through or it does not. One **bit** is one binary digit, and
$8$ bits make a **byte** (values $0$ to $255$). Programmers also use **hexadecimal** (digits $0$–$9$ and $A$–$F$):
$255 = FF_{16}$. Hours and minutes are a leftover of a base-60 system.

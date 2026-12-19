---
title: "Skaler çarpım"
description: "Bir okun diğeri üzerine izdüşümü"
tags: [lineer cebir]
order: 5
---

İki vektörün **skaler (iç) çarpımı** bir vektör değil, bir sayıdır:

$$\vec a \cdot \vec b = |\vec a|\,|\vec b|\cos\theta$$

Burada $\theta$ vektörler arasındaki açıdır.

## Geometrik anlamı

$|\vec b|\cos\theta$, $\vec b$'nin $\vec a$ üzerine düşen "gölgesidir" (izdüşümüdür). Skaler çarpım bu gölgenin
uzunluğunun $|\vec a|$ ile çarpımıdır.

::manim{scene="Projection"}

Videoda $\vec b$ döner, $|\vec a| = 3{,}6$, $|\vec b| = 2{,}4$:

- $\theta < 90^\circ$: gölge $\vec a$ yönündedir, çarpım **pozitiftir**;
- $\theta = 90^\circ$: gölge yoktur, çarpım **sıfırdır**;
- $\theta > 90^\circ$: gölge ters taraftadır, çarpım **negatiftir**.

Buradan en önemli sonuç: $\vec a \perp \vec b \iff \vec a \cdot \vec b = 0$.

## Bileşenlerle

$$\vec a \cdot \vec b = a_x b_x + a_y b_y$$

**Örnek.** $\vec a = (3;\,4)$, $\vec b = (4;\,-3)$: $\vec a \cdot \vec b = 12 - 12 = 0$, yani vektörler diktir.

## Vektörler arasındaki açı

$$\cos\theta = \frac{\vec a \cdot \vec b}{|\vec a|\,|\vec b|}$$

**Örnek.** $\vec a = (1;\,0)$, $\vec b = (1;\,1)$: $\cos\theta = \frac{1}{1 \cdot \sqrt2}$, yani $\theta = 45^\circ$.

## Fizikte

Bir kuvvetin yaptığı iş, kuvvet ile yer değiştirmenin skaler çarpımıdır: $W = \vec F \cdot \vec s$. Harekete dik bir
kuvvet iş yapmaz.

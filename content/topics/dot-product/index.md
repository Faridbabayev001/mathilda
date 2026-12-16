---
title: "Skalyar hasil"
description: "Bir oxun digəri üzərinə proyeksiyası"
tags: [xətti cəbr]
order: 5
---

İki vektorun **skalyar hasili** vektor deyil, ədəddir:

$$\vec a \cdot \vec b = |\vec a|\,|\vec b|\cos\theta$$

Burada $\theta$ vektorlar arasındakı bucaqdır.

## Həndəsi mənası

$|\vec b|\cos\theta$ $\vec b$-nin $\vec a$ üzərinə düşən "kölgəsi"dir (proyeksiyası). Skalyar hasil bu kölgənin
uzunluğunun $|\vec a|$-ya hasilidir.

::manim{scene="Projection"}

Videoda $\vec b$ fırlanır, $|\vec a| = 3{,}6$, $|\vec b| = 2{,}4$:

- $\theta < 90^\circ$: kölgə $\vec a$ istiqamətindədir, hasil **müsbətdir**;
- $\theta = 90^\circ$: kölgə yoxdur, hasil **sıfırdır**;
- $\theta > 90^\circ$: kölgə əks tərəfdədir, hasil **mənfidir**.

Buradan ən vacib nəticə: $\vec a \perp \vec b \iff \vec a \cdot \vec b = 0$.

## Koordinatlarla

$$\vec a \cdot \vec b = a_x b_x + a_y b_y$$

**Nümunə.** $\vec a = (3;\,4)$, $\vec b = (4;\,-3)$: $\vec a \cdot \vec b = 12 - 12 = 0$, yəni vektorlar perpendikulyardır.

## Vektorlar arasındakı bucaq

$$\cos\theta = \frac{\vec a \cdot \vec b}{|\vec a|\,|\vec b|}$$

**Nümunə.** $\vec a = (1;\,0)$, $\vec b = (1;\,1)$: $\cos\theta = \frac{1}{1 \cdot \sqrt2}$, yəni $\theta = 45^\circ$.

## Fizikada

Qüvvənin gördüyü iş qüvvə ilə yerdəyişmənin skalyar hasilidir: $A = \vec F \cdot \vec s$. Hərəkətə perpendikulyar qüvvə
iş görmür.

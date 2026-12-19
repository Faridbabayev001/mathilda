---
title: "Koordinatlarla vektör"
description: "Ok x ve y adımlarına ayrılır"
tags: [lineer cebir]
order: 4
---

Koordinat düzleminde iki birim vektör alalım: $x$ ekseni boyunca $\vec i$ ve $y$ ekseni boyunca $\vec j$. Her vektör
bunlardan "adımlarla" oluşturulur:

$$\vec a = 3\vec i + 2\vec j = (3;\,2)$$

Yani $\vec a$, $x$ boyunca $3$ adım, $y$ boyunca $2$ adım demektir. Bu sayılar vektörün **bileşenleridir**.

::manim{scene="StepsXY"}

## Başlangıcı ve sonu bilinen vektör

$A(x_1;\,y_1)$ noktasından $B(x_2;\,y_2)$ noktasına giden vektörün bileşenleri "son eksi başlangıç"tır:

$$\overrightarrow{AB} = (x_2 - x_1;\ y_2 - y_1)$$

Videoda $A(-4;\,-2)$ ve $B(-1;\,0)$: $\overrightarrow{AB} = (3;\,2)$, yani yine aynı $\vec a$ vektörü.

## Uzunluk

Pisagor teoremine göre:

$$|\vec a| = \sqrt{a_x^2 + a_y^2}, \qquad |(3;\,2)| = \sqrt{13} \approx 3{,}61$$

## Bileşenlerle işlemler

Her şey bileşenler üzerinde ayrı ayrı hesaplanır:

- $(a_x;\,a_y) + (b_x;\,b_y) = (a_x + b_x;\ a_y + b_y)$;
- $k\,(a_x;\,a_y) = (k a_x;\ k a_y)$.

**Örnek.** $(3;\,2) + 2\cdot(1;\,-1) = (3;\,2) + (2;\,-2) = (5;\,0)$.

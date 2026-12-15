---
title: "Tam kvadrat ayırma"
description: "Kvadratın çatışmayan küncünü tamamlamaq"
tags: [cəbr]
order: 14
---

$x^2 + 6x$ ifadəsini $(x + \text{ədəd})^2$ şəklinə gətirmək olarmı? Bunu şəkildə görmək çox asandır.

## Həndəsi fikir

- $x^2$ tərəfi $x$ olan kvadratdır.
- $6x$ eni $6$ olan zolaqdır. Onu iki bərabər hissəyə, $3x$ və $3x$-ə bölək.
- Bir hissəni kvadratın sağına, digərini üstünə qoyaq.

Alınan fiqur demək olar ki, tərəfi $x + 3$ olan kvadratdır, yalnız sağ yuxarı küncdə $3 \times 3 = 9$
ölçülü kiçik kvadrat çatışmır. Deməli:

$$x^2 + 6x = (x + 3)^2 - 9$$

::manim{scene="MissingCorner"}

## Ümumi qayda

$x$-in əmsalının yarısını götürüb kvadrata yüksəldirik:

$$x^2 + px = \left(x + \frac{p}{2}\right)^2 - \left(\frac{p}{2}\right)^2$$

## Tənlik həlli

$x^2 + 6x = 16$ tənliyi:

$$(x+3)^2 - 9 = 16 \;\Rightarrow\; (x+3)^2 = 25 \;\Rightarrow\; x + 3 = \pm 5$$

Buradan $x = 2$ və ya $x = -8$. Kvadrat tənliyin köklər düsturu da məhz bu üsulla çıxarılır.

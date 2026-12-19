---
title: "Tam kareye tamamlama"
description: "Karenin eksik köşesini tamamlamak"
tags: [cebir]
order: 14
---

$x^2 + 6x$ ifadesini $(x + \text{sayı})^2$ biçimine getirebilir miyiz? Bunu bir şekilde görmek çok kolaydır.

## Geometrik fikir

- $x^2$, kenarı $x$ olan bir karedir.
- $6x$, genişliği $6$ olan bir şerittir. Onu iki eş parçaya, $3x$ ve $3x$'e bölelim.
- Bir parçayı karenin sağına, diğerini üstüne koyalım.

Ortaya çıkan şekil neredeyse kenarı $x + 3$ olan bir karedir, yalnızca sağ üst köşede $3 \times 3 = 9$ büyüklüğünde
küçük bir kare eksiktir. Demek ki:

$$x^2 + 6x = (x + 3)^2 - 9$$

::manim{scene="MissingCorner"}

## Genel kural

$x$'in katsayısının yarısını alıp karesini alırız:

$$x^2 + px = \left(x + \frac{p}{2}\right)^2 - \left(\frac{p}{2}\right)^2$$

## Denklem çözümü

$x^2 + 6x = 16$ denklemi:

$$(x+3)^2 - 9 = 16 \;\Rightarrow\; (x+3)^2 = 25 \;\Rightarrow\; x + 3 = \pm 5$$

Buradan $x = 2$ ya da $x = -8$. İkinci dereceden denklemin kök formülü de tam olarak bu yöntemle elde edilir.

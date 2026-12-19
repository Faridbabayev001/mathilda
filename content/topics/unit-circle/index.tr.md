---
title: "Birim çember"
description: "Nokta çember üzerinde döner; sin ve cos onun koordinatlarıdır"
tags: [trigonometri]
order: 2
---

Dik üçgende sinüs ve kosinüs yalnızca dar açılar için anlamlıdır. Onları **herhangi bir** açı için tanımlamak üzere
**birim çember** kullanılır: merkezi başlangıç noktasında, yarıçapı $1$ olan çember.

## Tanım

$x$ ekseninin pozitif yönündeki $(1;\,0)$ noktasını saat yönünün tersine $\theta$ açısı kadar döndürelim. Elde edilen
$P$ noktasının koordinatları:

$$P = (\cos\theta;\ \sin\theta)$$

Yani **kosinüs noktanın apsisi**, **sinüs ise ordinatıdır**.

::manim{scene="RotatingPoint"}

Videoda mavi parça $\cos\theta$'yı, yeşil parça $\sin\theta$'yı gösterir. $\theta$ dar açı olduğunda bunlar
hipotenüsü $1$ olan dik üçgenin dik kenarlarıdır, yani eski tanımla çakışır.

## İşaretler

- I. bölge ($0^\circ$–$90^\circ$): $\sin > 0$, $\cos > 0$.
- II. bölge ($90^\circ$–$180^\circ$): $\sin > 0$, $\cos < 0$.
- III. bölge ($180^\circ$–$270^\circ$): $\sin < 0$, $\cos < 0$.
- IV. bölge ($270^\circ$–$360^\circ$): $\sin < 0$, $\cos > 0$.

Örneğin $\cos 120^\circ = -\frac12$, $\sin 120^\circ = \frac{\sqrt3}{2}$.

## Sonuçlar

- $-1 \le \sin\theta \le 1$ ve $-1 \le \cos\theta \le 1$, çünkü nokta çemberin dışına çıkmaz.
- Bir tam turdan sonra nokta yerine döner: $\sin(\theta + 360^\circ) = \sin\theta$.
- $\sin(-\theta) = -\sin\theta$, $\cos(-\theta) = \cos\theta$: negatif açı noktayı $x$ eksenine göre yansıtır.

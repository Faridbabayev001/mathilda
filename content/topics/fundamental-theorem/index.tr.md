---
title: "Newton–Leibniz formülü"
description: "Alan, yükseklik hızıyla büyür"
tags: [analiz]
order: 15
---

Türev ve integral ilk bakışta tamamen farklı problemler gibi görünür: biri eğim, diğeri alandır. Analizin temel teoremi
bunların **birbirinin tersi** olduğunu söyler.

## Alan fonksiyonu

$A(x)$, $f$'nin grafiği altında $a$'dan $x$'e kadar olan alan olsun. $x$'i küçük bir $dx$ kadar artıralım. Alana
genişliği $dx$, yüksekliği $f(x)$ olan ince bir şerit eklenir:

$$dA = f(x)\,dx \quad\Longrightarrow\quad A'(x) = f(x)$$

::manim{scene="AreaGrowsWithHeight"}

Videoda üstte alan boyanır, altta ise değeri $A(x)$ çizilir. Grafik, $f$'nin büyük olduğu yerde dik, küçük olduğu
yerde yatık yükselir: alan **yükseklik hızıyla** büyür. Demek ki $A$, $f$'nin bir ilkelidir.

## Formül

$F$, $f$'nin herhangi bir ilkeli ise:

$$\int_a^b f(x)\,dx = F(b) - F(a)$$

Bu, alanı limit almadan, yalnızca ilkel fonksiyonla hesaplamamızı sağlar. Gösterim: $F(x)\big|_a^b = F(b) - F(a)$.

## Örnekler

- $\displaystyle\int_0^3 x^2\,dx = \frac{x^3}{3}\Big|_0^3 = 9$.
- $\displaystyle\int_0^\pi \sin x\,dx = -\cos x\,\Big|_0^\pi = 1 + 1 = 2$: sinüsün bir "tepesinin" alanı tam $2$'dir.
- $\displaystyle\int_0^3 \left(\tfrac14 x^2 + \tfrac12\right)dx = \left(\tfrac{x^3}{12} + \tfrac{x}{2}\right)\Big|_0^3 = 2{,}25 + 1{,}5 = 3{,}75$.

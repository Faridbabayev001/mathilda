---
title: "İlkel fonksiyon"
description: "Eğimleri aynı olan eğriler ailesi"
tags: [analiz]
order: 13
---

Türev, fonksiyondan eğimi bulur. Ters problem: eğim $f(x)$ biliniyor, fonksiyonun kendisi nedir?

$F'(x) = f(x)$ ise $F$ fonksiyonu $f$'nin bir **ilkel fonksiyonudur** (ters türevidir). Örneğin $\frac12 x^2$
fonksiyonu $x$'in bir ilkelidir, çünkü $\left(\frac12 x^2\right)' = x$.

## Neden "+ C"?

Sabitin türevi sıfırdır, bu yüzden $\frac12 x^2 + 1$, $\frac12 x^2 - 2$ vb. de $x$'in ilkelleridir. Grafikleri birbirinin
dikey kaydırmasıdır ve **her $x$'te eğimleri aynıdır**.

::manim{scene="FamilyOfCurves"}

Videoda dikey bir doğru hareket ettikçe bütün eğrilerdeki teğetler paralel kalır. Bütün ilkeller ailesine **belirsiz
integral** denir:

$$\int f(x)\,dx = F(x) + C$$

## Tablo

| $f(x)$ | $\int f(x)\,dx$ |
|---|---|
| $x^n$ ($n \ne -1$) | $\frac{x^{n+1}}{n+1} + C$ |
| $\frac{1}{x}$ | $\ln\lvert x\rvert + C$ |
| $e^x$ | $e^x + C$ |
| $\sin x$ | $-\cos x + C$ |
| $\cos x$ | $\sin x + C$ |

## Örnekler

- $\int (3x^2 + 2)\,dx = x^3 + 2x + C$.
- Hız $v(t) = 2t$ m/s ve $t = 0$'da yol $s = 5$ m. O zaman $s(t) = t^2 + C$, $C = 5$, yani $s(t) = t^2 + 5$.
  Başlangıç koşulu aileden bir eğri seçer.

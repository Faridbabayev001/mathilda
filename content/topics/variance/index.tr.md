---
title: "Varyans"
description: "Noktalar ortalamanın etrafına saçılır"
tags: [olasılık]
order: 3
---

İki sınıfın notlarının ortalaması aynı olabilir, ama birinde herkes orta düzeyde okurken diğerinde hem çok başarılı hem
de zayıf öğrenciler vardır. Ortalama bunu görmez. **Yayılımı** ölçmek için varyans kullanılır.

## Tanım

Her değerin ortalamadan **sapmasını** ($x_i - \bar x$) bulur, karesini alır ve ortalamasını hesaplarız:

$$\sigma^2 = \frac{1}{n}\sum_{i=1}^{n} (x_i - \bar x)^2$$

Geometrik olarak: her sapmanın üzerine bir kare kuralım. Varyans bu karelerin **ortalama alanıdır**.

::manim{scene="SpreadAroundMean"}

Videoda iki veri kümesi var, ikisinin de ortalaması $5$:

- $4,\ 5,\ 5,\ 6$: kareler küçüktür, $\sigma^2 = \frac{1 + 0 + 0 + 1}{4} = 0{,}5$;
- $1,\ 3,\ 7,\ 9$: kareler büyüktür, $\sigma^2 = \frac{16 + 4 + 4 + 16}{4} = 10$.

## Standart sapma

Varyansın birimi, verinin biriminin karesidir (örneğin cm²). Bu yüzden çoğu zaman karekökü kullanılır:

$$\sigma = \sqrt{\sigma^2}$$

Örneklerde $\sigma \approx 0{,}71$ ve $\sigma \approx 3{,}16$'dır. Kabaca söylersek $\sigma$, değerlerin ortalamaya tipik
uzaklığıdır.

## Neden kare?

Sapmaların düz toplamı her zaman sıfırdır: pozitifler ile negatifler birbirini götürür. Kare alma hepsini pozitif yapar
ve büyük sapmalara daha fazla ağırlık verir.

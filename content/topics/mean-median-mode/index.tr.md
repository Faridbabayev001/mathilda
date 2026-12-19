---
title: "Ortalama, medyan, mod"
description: "Ortalama denge noktasıdır"
tags: [olasılık]
order: 1
---

Çok sayıda sayı olduğunda onları tek bir sayıyla özetlemek isteriz: "tipik" değer nedir? Bunun üç temel yolu vardır.

Örnek veri: $1,\ 3,\ 3,\ 3,\ 5,\ 6,\ 7,\ 12$.

## Aritmetik ortalama

Bütün sayıların toplamı sayılarının adedine bölünür:

$$\bar x = \frac{x_1 + x_2 + \ldots + x_n}{n} = \frac{40}{8} = 5$$

Her sayıyı bir kirişin üzerinde eşit ağırlıklı bir yük olarak düşünelim. Kiriş **tam olarak ortalamada** dengede kalır.

::manim{scene="BalancePoint"}

## Medyan

Sayıları küçükten büyüğe sıraladığımızda **ortada** duran değerdir. Sayıların yarısı ondan küçük, yarısı büyüktür. Adet
çift olduğunda ortadaki iki sayının ortalaması alınır: $\mathrm{Me} = \frac{3 + 5}{2} = 4$.

## Mod

En çok tekrar eden değerdir: $\mathrm{Mo} = 3$ (üç kez).

## Hangisini seçmeli?

Ortalama uç değerlere duyarlıdır. Örnekte $12$'yi $100$ yaparsak ortalama $16$ olur, medyan ise yine $4$ kalır. Bu yüzden
maaşlar, ev fiyatları gibi birkaç çok büyük değer içeren verilerde çoğu zaman **medyan** daha iyi bir göstergedir. Mod
ise sayı olmayan veriler için de işe yarar: en çok satılan ayakkabı numarası gibi.

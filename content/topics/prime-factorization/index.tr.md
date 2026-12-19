---
title: "Asal çarpanlara ayırma"
description: "Çarpan ağacı"
tags: [sayılar teorisi]
order: 3
---

Her bileşik sayı asal sayıların çarpımı olarak yazılabilir. Buna **asal çarpanlara ayırma** denir.

## Çarpan ağacı

Sayıyı herhangi iki çarpana ayırırız, sonra her çarpanı yine ayırırız ve bu, yalnızca asal sayılar kalana kadar devam
eder.

::manim{scene="FactorTree"}

$$360 = 36 \cdot 10 = (6 \cdot 6) \cdot (2 \cdot 5) = 2 \cdot 3 \cdot 2 \cdot 3 \cdot 2 \cdot 5 = 2^3 \cdot 3^2 \cdot 5$$

## Aritmetiğin temel teoremi

Her $n > 1$ doğal sayısı asal çarpanlara **tek bir biçimde** ayrılır (çarpanların sırası hesaba katılmazsa). Ağacı
başka türlü kursak da ($360 = 8 \cdot 45$) aynı asal sayılara ulaşırız: $2^3 \cdot 3^2 \cdot 5$. Videonun sonunda bu
gösterilir.

## Pratik yöntem

Sayıyı en küçük asal sayılara art arda böleriz:

$$360 : 2 = 180,\quad 180 : 2 = 90,\quad 90 : 2 = 45,\quad 45 : 3 = 15,\quad 15 : 3 = 5,\quad 5 : 5 = 1$$

## Ne işe yarar?

- **Bölen sayısı**: $2^3 \cdot 3^2 \cdot 5$ için $(3+1)(2+1)(1+1) = 24$ bölen vardır.
- **EBOB ve EKOK**: asal çarpanları karşılaştırarak bulunur.
- **Kesirleri sadeleştirme**: $\frac{360}{84} = \frac{2^3 \cdot 3^2 \cdot 5}{2^2 \cdot 3 \cdot 7} = \frac{30}{7}$.

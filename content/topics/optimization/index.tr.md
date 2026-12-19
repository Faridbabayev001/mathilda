---
title: "En büyük ve en küçük değer"
description: "Kâğıttan katlanan kutu ve hacim eğrisi"
tags: [analiz]
order: 11
---

Türevin en faydalı uygulamalarından biri **optimizasyondur**: en çok, en az, en ucuz, en kârlı olanı bulmak.

## Problem

Kenarı $6$ olan kare bir kartondan kapaksız bir kutu yapıyoruz: köşelerden kenarı $x$ olan kareler kesilir, kenarlar
yukarı katlanır. Kutunun hacminin en büyük olması için $x$ ne olmalıdır?

Kutunun tabanı kenarı $6 - 2x$ olan bir kare, yüksekliği $x$'tir:

$$V(x) = x\,(6 - 2x)^2, \qquad 0 < x < 3$$

::manim{scene="FoldedBox"}

Videoda $x$ değişir ve hacim eğrisi çizilir. Küçük $x$'te kutu çok basık, büyük $x$'te taban çok küçüktür. Arada en iyi
bir değer vardır.

## Çözüm

$$V'(x) = (6 - 2x)^2 - 4x(6 - 2x) = (6 - 2x)(6 - 6x) = 0$$

Kökler $x = 3$ (kutu yok) ve $x = 1$'dir. $x = 1$'de $V'$ işareti $+$'dan $-$'ye değişir, demek ki bu bir
**maksimumdur**: $V(1) = 1 \cdot 4^2 = 16$.

## Kapalı aralıkta en büyük ve en küçük değer

Sürekli bir fonksiyon $[a;\,b]$ aralığında en büyük ve en küçük değerini ya **kritik noktalarda** ($f' = 0$) ya da
**aralığın uçlarında** alır. Bu yüzden:

1. Aralığın içindeki kritik noktaları bulun.
2. Fonksiyonun bu noktalardaki ve uçlardaki değerlerini hesaplayın.
3. Bunların en büyüğünü ve en küçüğünü seçin.

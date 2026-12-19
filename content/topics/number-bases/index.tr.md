---
title: "Sayı sistemleri"
description: "Yanıp sönen lambalarla ikili sayma"
tags: [sayılar teorisi]
order: 8
---

Biz **onluk** sayı sistemini kullanırız: $10$ rakam vardır ve her basamak bir öncekinden $10$ kat büyüktür:

$$372 = 3 \cdot 100 + 7 \cdot 10 + 2 \cdot 1$$

$10$'un özel hiçbir yanı yoktur: muhtemelen yalnızca on parmağımız olduğu için seçilmiştir. Herhangi bir sayı taban
olabilir.

## İkili sistem

İkili sistemde yalnızca iki rakam vardır, $0$ ve $1$; basamaklar ise $1, 2, 4, 8, 16, \ldots$ (ikinin kuvvetleri) kadar
"değerlidir". Her basamağı bir lamba gibi düşünelim: yanar ($1$) ya da söner ($0$).

::manim{scene="BinaryLights"}

Saydıkça lambalar bir arabanın kilometre sayacı gibi değişir: sağdaki lamba $1$'den $0$'a geçince soldaki yanar.

$$13 = 8 + 4 + 1 = 1 \cdot 8 + 1 \cdot 4 + 0 \cdot 2 + 1 \cdot 1 = 1101_2$$

## Onluktan ikiliye

Sayıyı art arda $2$'ye bölüp kalanları yazarız ve onları **tersten** okuruz:
$13 \to 6\ (1) \to 3\ (0) \to 1\ (1) \to 0\ (1)$, yani $1101_2$.

## Nerede kullanılır?

Bilgisayarlar ikili sistemde çalışır: bir transistör ya akımı geçirir ya da geçirmez. Bir **bit** bir ikili rakamdır,
$8$ bit ise bir **bayttır** ($0$'dan $255$'e kadar değerler). Programcılar **on altılık** sistemi de kullanır (rakamlar
$0$–$9$ ve $A$–$F$): $255 = FF_{16}$. Saat ve dakikalar ise altmışlık sistemden kalmadır.

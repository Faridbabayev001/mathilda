---
title: "Pisagor teoremi"
description: "Kenarlar üzerindeki kareler; yer değiştirmeyle ispat"
tags: [geometri]
order: 13
---

Dik üçgende dik açıya komşu kenarlara **dik kenarlar** ($a$, $b$), dik açının karşısındaki en uzun kenara ise
**hipotenüs** ($c$) denir. Pisagor teoremi bunları birbirine bağlar:

$$a^2 + b^2 = c^2$$

Geometrik anlamı: dik kenarlar üzerine kurulan iki karenin alanları toplamı, hipotenüs üzerindeki karenin alanına
eşittir.

## Yer değiştirmeyle ispat

Kenarı $a + b$ olan iki özdeş kare alalım ve her birine üçgenin dört kopyasını yerleştirelim:

- Birinci karede üçgenler köşeleri kaplar, ortada kenarı $c$ olan eğik bir kare kalır: alanı $c^2$.
- İkincide aynı dört üçgen iki dikdörtgen biçiminde toplanır, boş yerde iki kare kalır: $a^2$ ve $b^2$.

İki büyük karenin alanı aynıdır ve ikisinden de aynı dört üçgen çıkarılmıştır. Demek ki kalanlar da eşittir.

::manim{scene="Rearrangement"}

## Örnekler

- Dik kenarlar $3$ ve $4$: $c = \sqrt{9 + 16} = 5$.
- Hipotenüs $13$, bir dik kenar $5$: diğer dik kenar $\sqrt{169 - 25} = 12$.

$(3, 4, 5)$, $(5, 12, 13)$, $(8, 15, 17)$ gibi tam sayı üçlülerine **Pisagor üçlüleri** denir. Eski Mısırlılar $3$,
$4$, $5$ düğümlü bir iple dik açı kurarlardı.

## Karşıt teorem

$a^2 + b^2 = c^2$ sağlanıyorsa üçgen dik üçgendir.

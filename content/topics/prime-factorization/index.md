---
title: "Sadə vuruqlara ayırma"
description: "Vuruqlar ağacı"
tags: [ədədlər nəzəriyyəsi]
order: 3
---

Hər mürəkkəb ədədi sadə ədədlərin hasili kimi yazmaq olar. Buna **sadə vuruqlara ayırma** deyilir.

## Vuruqlar ağacı

Ədədi istənilən iki vuruğa ayırırıq, sonra hər vuruğu yenə ayırırıq və bu, yalnız sadə ədədlər qalana qədər davam edir.

::manim{scene="FactorTree"}

$$360 = 36 \cdot 10 = (6 \cdot 6) \cdot (2 \cdot 5) = 2 \cdot 3 \cdot 2 \cdot 3 \cdot 2 \cdot 5 = 2^3 \cdot 3^2 \cdot 5$$

## Arifmetikanın əsas teoremi

Hər natural ədəd $n > 1$ sadə vuruqlara **yeganə şəkildə** ayrılır (vuruqların sırası nəzərə alınmasa). Ağacı başqa
cür qursaq da ($360 = 8 \cdot 45$) eyni sadə ədədlərə gəlirik: $2^3 \cdot 3^2 \cdot 5$. Videonun sonunda bu göstərilir.

## Praktik üsul

Ədədi ən kiçik sadə ədədlərə ardıcıl bölürük:

$$360 : 2 = 180,\quad 180 : 2 = 90,\quad 90 : 2 = 45,\quad 45 : 3 = 15,\quad 15 : 3 = 5,\quad 5 : 5 = 1$$

## Nəyə lazımdır?

- **Bölənlərin sayı**: $2^3 \cdot 3^2 \cdot 5$ üçün $(3+1)(2+1)(1+1) = 24$ bölən var.
- **ƏBOB və ƏKOB**: sadə vuruqları müqayisə edərək tapılır.
- **Kəsrlərin ixtisarı**: $\frac{360}{84} = \frac{2^3 \cdot 3^2 \cdot 5}{2^2 \cdot 3 \cdot 7} = \frac{30}{7}$.

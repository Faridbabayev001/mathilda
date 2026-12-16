---
title: "Say sistemləri"
description: "Yanıb-sönən lampalarla ikilik sayma"
tags: [ədədlər nəzəriyyəsi]
order: 8
---

Biz **onluq** say sistemindən istifadə edirik: $10$ rəqəm var və hər mövqe əvvəlkindən $10$ dəfə böyükdür:

$$372 = 3 \cdot 100 + 7 \cdot 10 + 2 \cdot 1$$

$10$-un xüsusi heç nəyi yoxdur: yəqin ki, sadəcə on barmağımız olduğu üçün seçilib. İstənilən ədəd əsas ola bilər.

## İkilik sistem

İkilik sistemdə yalnız iki rəqəm var, $0$ və $1$, mövqelər isə $1, 2, 4, 8, 16, \ldots$ (ikinin dərəcələri) qədər
"qiymətlidir". Hər mövqeni lampa kimi təsəvvür edək: yanır ($1$) və ya sönür ($0$).

::manim{scene="BinaryLights"}

Saydıqca lampalar avtomobilin yürüş sayğacı kimi dəyişir: sağdakı lampa $1$-dən $0$-a keçəndə soldakı yanır.

$$13 = 8 + 4 + 1 = 1 \cdot 8 + 1 \cdot 4 + 0 \cdot 2 + 1 \cdot 1 = 1101_2$$

## Onluqdan ikiliyə

Ədədi ardıcıl $2$-yə bölüb qalıqları yazırıq və onları **tərsinə** oxuyuruq:
$13 \to 6\ (1) \to 3\ (0) \to 1\ (1) \to 0\ (1)$, yəni $1101_2$.

## Harada istifadə olunur?

Kompüterlər ikilik sistemdə işləyir: tranzistor ya cərəyan buraxır, ya buraxmır. Bir **bit** bir ikilik rəqəmdir, $8$
bit isə bir **baytdır** ($0$-dan $255$-ə qədər qiymətlər). Proqramçılar **on altılıq** sistemdən də istifadə edir
(rəqəmlər $0$–$9$ və $A$–$F$): $255 = FF_{16}$. Saat və dəqiqələr isə altmışlıq sistemin qalığıdır.

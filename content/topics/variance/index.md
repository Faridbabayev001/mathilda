---
title: "Dispersiya"
description: "Nöqtələr orta qiymət ətrafında səpələnir"
tags: [ehtimal]
order: 3
---

İki sinifin qiymətlərinin orta qiyməti eyni ola bilər, amma birində hamı orta səviyyədə oxuyur, digərində isə həm
əlaçılar, həm də zəiflər var. Orta qiymət bunu görmür. **Səpələnməni** ölçmək üçün dispersiyadan istifadə olunur.

## Tərif

Hər qiymətin orta qiymətdən **kənarlaşmasını** ($x_i - \bar x$) tapırıq, kvadrata yüksəldirik və ortasını götürürük:

$$\sigma^2 = \frac{1}{n}\sum_{i=1}^{n} (x_i - \bar x)^2$$

Həndəsi olaraq: hər kənarlaşma üzərində kvadrat quraq. Dispersiya bu kvadratların **orta sahəsidir**.

::manim{scene="SpreadAroundMean"}

Videoda iki verilənlər toplusu var, hər ikisinin orta qiyməti $5$-dir:

- $4,\ 5,\ 5,\ 6$: kvadratlar kiçikdir, $\sigma^2 = \frac{1 + 0 + 0 + 1}{4} = 0{,}5$;
- $1,\ 3,\ 7,\ 9$: kvadratlar böyükdür, $\sigma^2 = \frac{16 + 4 + 4 + 16}{4} = 10$.

## Standart kənarlaşma

Dispersiyanın vahidi verilənlərin vahidinin kvadratıdır (məsələn, sm²). Ona görə çox vaxt onun kökündən istifadə
olunur:

$$\sigma = \sqrt{\sigma^2}$$

Nümunələrdə $\sigma \approx 0{,}71$ və $\sigma \approx 3{,}16$-dır. Kobud desək, $\sigma$ qiymətlərin ortadan tipik
uzaqlığıdır.

## Niyə kvadrat?

Kənarlaşmaların sadə cəmi həmişə sıfırdır: müsbətlər və mənfilər bir-birini silir. Kvadrat hamısını müsbət edir və
böyük kənarlaşmalara daha çox çəki verir.

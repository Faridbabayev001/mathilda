---
title: "Orta qiymət, median, moda"
description: "Orta qiymət tarazlıq nöqtəsidir"
tags: [ehtimal]
order: 1
---

Çox ədəd olanda onları bir ədədlə təsvir etmək istəyirik: "tipik" qiymət nədir? Bunun üç əsas yolu var.

Nümunə verilənlər: $1,\ 3,\ 3,\ 3,\ 5,\ 6,\ 7,\ 12$.

## Orta qiymət

Bütün ədədlərin cəmi onların sayına bölünür:

$$\bar x = \frac{x_1 + x_2 + \ldots + x_n}{n} = \frac{40}{8} = 5$$

Hər ədədi tirin üzərində eyni çəkili yük kimi təsəvvür edək. Tir **məhz orta qiymətdə** tarazlıqda qalır.

::manim{scene="BalancePoint"}

## Median

Ədədləri artma sırası ilə düzəndə **ortada** duran qiymətdir. Ədədlərin yarısı ondan kiçik, yarısı böyükdür. Say cüt
olduqda iki orta ədədin ortası götürülür: $\mathrm{Me} = \frac{3 + 5}{2} = 4$.

## Moda

Ən çox təkrarlanan qiymətdir: $\mathrm{Mo} = 3$ (üç dəfə).

## Hansını seçmək?

Orta qiymət kənar qiymətlərə həssasdır. Nümunədə $12$-ni $100$-ə dəyişsək, orta qiymət $16$ olar, median isə yenə $4$
qalar. Ona görə maaşlar, ev qiymətləri kimi bir neçə çox böyük qiyməti olan verilənlərdə çox vaxt **median** daha
yaxşı göstəricidir. Moda isə ədəd olmayan verilənlər üçün də işləyir: ən çox satılan ayaqqabı ölçüsü kimi.

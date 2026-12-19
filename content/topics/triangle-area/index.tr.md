---
title: "Üçgenin alanı"
description: "Paralelkenarın yarısı"
tags: [geometri]
order: 16
---

Bir üçgenin yanına kendisinin yarım tur döndürülmüş kopyasını koyarsak bir **paralelkenar** elde ederiz. Tabanı $a$,
yüksekliği $h$ olan bu paralelkenarın alanı $a h$'dir, üçgen ise onun tam yarısıdır:

$$S = \frac{1}{2}\,a\,h$$

::manim{scene="HalfParallelogram"}

## Her kenar taban olabilir

Üçgenin üç kenarı vardır ve her birine kendi yüksekliği karşılık gelir. Hangisini alırsak alalım cevap aynı olur:

$$S = \frac{1}{2} a h_a = \frac{1}{2} b h_b = \frac{1}{2} c h_c$$

Geniş açılı üçgende yükseklik üçgenin dışına düşebilir, formül yine çalışır.

## Özel durumlar

- **Dik** üçgen: dik kenarlardan biri diğerine yüksekliktir, $S = \frac{1}{2}ab$.
- İki kenar ve aralarındaki açı biliniyorsa: $S = \frac{1}{2}ab\sin\gamma$.
- Üç kenar biliniyorsa — **Heron formülü**: $S = \sqrt{p(p-a)(p-b)(p-c)}$, burada $p = \frac{a+b+c}{2}$.

**Örnek:** taban $10$, yükseklik $6$: $S = \frac{1}{2} \cdot 10 \cdot 6 = 30$.

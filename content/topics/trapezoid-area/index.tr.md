---
title: "Yamuğun alanı"
description: "İki kopya birleşip bir paralelkenar oluşturur"
tags: [geometri]
order: 17
---

**Yamuk**, yalnızca iki kenarı paralel olan bir dörtgendir. Paralel kenarlara **tabanlar** ($a$ ve $b$), aralarındaki
uzaklığa **yükseklik** ($h$) denir.

## İki kopya

Yamuğun yarım tur döndürülmüş kopyasını yanına koyalım. Birlikte bir **paralelkenar** oluştururlar:

- tabanı $a + b$'dir (bir yamuğun $a$'sı, diğerinin $b$'si);
- yüksekliği $h$'dir.

Paralelkenarın alanı $(a + b)h$, yamuk ise onun yarısıdır:

$$S = \frac{a + b}{2}\,h$$

::manim{scene="TwoCopies"}

## Orta taban

$\frac{a + b}{2}$ ifadesi yamuğun **orta tabanıdır**: yan kenarların orta noktalarını birleştiren doğru parçası.
Demek ki alan "orta taban × yükseklik"tir.

## Kontrol

- $b = a$ ise yamuk paralelkenara dönüşür: $S = a h$.
- $b = 0$ ise üçgene dönüşür: $S = \frac{1}{2} a h$.

**Örnek:** $a = 10$, $b = 6$, $h = 4$: $S = \frac{10 + 6}{2} \cdot 4 = 32$.

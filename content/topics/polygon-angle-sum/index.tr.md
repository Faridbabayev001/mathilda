---
title: "Çokgenin iç açıları toplamı"
description: "Çokgen üçgenlere bölünür"
tags: [geometri]
order: 19
---

Üçgenin iç açıları toplamı $180^\circ$'dir. Peki dörtgenin, beşgenin? Fikir basittir: çokgeni **üçgenlere bölmek**.

## Bir köşeden köşegenler

Dışbükey bir $n$-genin bir köşesinden bütün köşegenleri çizersek $n - 2$ üçgene bölünür. Her üçgen $180^\circ$ verir:

$$\text{toplam} = (n - 2) \cdot 180^\circ$$

::manim{scene="SplitIntoTriangles"}

| $n$ | Şekil | Üçgen | Açılar toplamı |
|---|---|---|---|
| 3 | üçgen | 1 | $180^\circ$ |
| 4 | dörtgen | 2 | $360^\circ$ |
| 5 | beşgen | 3 | $540^\circ$ |
| 6 | altıgen | 4 | $720^\circ$ |

## Düzgün çokgen

Bütün kenarları ve açıları eşit olan bir çokgende her açı:

$$\frac{(n - 2) \cdot 180^\circ}{n}$$

Düzgün altıgenin her açısı $720^\circ / 6 = 120^\circ$'dir. Arı peteğinin gözleri tam da bu biçimdedir.

## Dış açılar

Dışbükey bir çokgenin her köşesinde bir dış açı alırsak toplamları her zaman $360^\circ$'dir: kenar boyunca yürüyen
biri bir tam tur dönüp başladığı yöne geri gelir.

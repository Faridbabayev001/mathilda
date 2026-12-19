---
title: "Öklid algoritması"
description: "Dikdörtgenden en büyük kareleri kesmek"
tags: [sayılar teorisi]
order: 5
---

Büyük sayıların EBOB'unu asal çarpanlara ayırmadan bulmak için Öklid'in $2300$ yıl önce tarif ettiği bir yöntem vardır.

## Temel fikir

$a = bq + r$ ise $a$ ve $b$'yi bölen her sayı $r = a - bq$'yu da böler. Bu yüzden:

$$(a, b) = (b, r)$$

Büyük sayıyı küçüğe bölüp kalanı alırız ve kalan $0$ olana kadar tekrarlarız. Sıfırdan farklı son kalan EBOB'dur.

## Geometrik anlamı

$46 \times 18$'lik bir dikdörtgenden olabildiğince büyük kareler keselim. Her adımda kalan dikdörtgenle aynı işi yaparız.

::manim{scene="CutSquares"}

$$\begin{aligned} 46 &= 2 \cdot 18 + 10 \\ 18 &= 1 \cdot 10 + 8 \\ 10 &= 1 \cdot 8 + 2 \\ 8 &= 4 \cdot 2 + 0 \end{aligned}$$

Son kareler dikdörtgeni tamamen doldurur: kenarları $2$'dir. Bu kare önceki bütün kareleri de boşluksuz kaplar, bu yüzden
hem $46$'yı hem $18$'i böler: $(46, 18) = 2$.

## Neden hızlıdır?

Her iki adımda sayılar en az yarıya iner. Yüz basamaklı sayılar için bile birkaç yüz adım yeterlidir; asal çarpanlara
ayırma ise böyle sayılar için pratikte imkânsızdır. İnternetteki şifreleme de bu algoritmayı kullanır.

## Örnek

$(252, 198)$: $252 = 1 \cdot 198 + 54$, $198 = 3 \cdot 54 + 36$, $54 = 1 \cdot 36 + 18$, $36 = 2 \cdot 18$. Cevap: $18$.

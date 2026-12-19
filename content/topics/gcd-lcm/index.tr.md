---
title: "EBOB ve EKOK"
description: "Buluşan ritimler; karelerle kaplanan dikdörtgen"
tags: [sayılar teorisi]
order: 4
---

- **EBOB** (en büyük ortak bölen): iki sayının ikisini de bölen en büyük sayı. Kısa gösterim: $(a, b)$.
- **EKOK** (en küçük ortak kat): iki sayının ikisine de bölünen en küçük pozitif sayı. Kısa gösterim: $[a, b]$.

## EKOK: ritimlerin buluşması

Bir zil her $12$ dakikada, diğeri her $18$ dakikada bir çalıyor. İkisi de $0$'da çaldıysa yeniden ne zaman birlikte
çalarlar? $12$'nin katları: $12, 24, \mathbf{36}, \ldots$; $18$'in katları: $18, \mathbf{36}, \ldots$ İlk ortak kat
$[12, 18] = 36$'dır.

::manim{scene="RhythmsAndSquares"}

## EBOB: karelerle kaplamak

$12 \times 18$'lik bir dikdörtgeni eş karelerle boşluksuz kaplamak istiyoruz. Karenin kenarı hem $12$'yi hem $18$'i
bölmelidir: $1, 2, 3, 6$ olabilir. En büyüğü $(12, 18) = 6$'dır: altı kare yeterlidir.

## Asal çarpanlarla

$12 = 2^2 \cdot 3$, $18 = 2 \cdot 3^2$:

- EBOB: ortak çarpanların **küçük** kuvvetleri: $2 \cdot 3 = 6$;
- EKOK: bütün çarpanların **büyük** kuvvetleri: $2^2 \cdot 3^2 = 36$.

## İlişki

$$(a, b) \cdot [a, b] = a \cdot b, \qquad 6 \cdot 36 = 12 \cdot 18 = 216$$

EBOB'u bilirsek EKOK'u tek bir bölmeyle buluruz. EBOB'u ise büyük sayılar için bile hızlıca Öklid algoritması verir.

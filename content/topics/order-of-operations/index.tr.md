---
title: "İşlem önceliği"
description: "Parantez, çarpma ve bölme, sonra toplama ve çıkarma"
tags: [aritmetik]
order: 6
---

Bir ifadede birden fazla işlem olduğunda, onları hangi sırayla yaptığımız sonucu değiştirir. Herkesin aynı sonucu
bulması için üzerinde anlaşılmış bir kural vardır:

1. Önce **parantez** içindeki işlemler.
2. Sonra **çarpma** ve **bölme** (soldan sağa).
3. En son **toplama** ve **çıkarma** (soldan sağa).

## Adım adım

$2 + 3 \cdot (8 - 4)$ ifadesini hesaplayalım:

$$2 + 3 \cdot (8 - 4) = 2 + 3 \cdot 4 = 2 + 12 = 14$$

::manim{scene="ReduceStepByStep"}

## Çarpma neden önce gelir?

$2 + 3 \cdot 4$ yazısı "iki, artı üç kere dört" demektir: $2$ nokta ve her birinde $4$ nokta olan $3$ sıra.
Toplam $14$ nokta. Önce $2 + 3$'ü toplamak istiyorsak bunu parantezle açıkça göstermeliyiz: $(2 + 3) \cdot 4$ ise
$5$ sıra, yani $20$ noktadır.

$$2 + 3 \cdot 4 = 14 \qquad (2 + 3) \cdot 4 = 20$$

::manim{scene="WhyMultiplyFirst"}

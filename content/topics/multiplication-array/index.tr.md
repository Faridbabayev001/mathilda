---
title: "Çarpma: dikdörtgen dizilim"
description: "Çarpma aynı sayının tekrar tekrar toplanmasıdır ve çarpanların yeri değişebilir"
tags: [aritmetik]
order: 3
---

**Çarpma**, aynı sayıyı birkaç kez toplamanın kısa yazılışıdır:

$$3 \cdot 4 = 4 + 4 + 4 = 12$$

Bunu noktalardan oluşan bir **dikdörtgen dizilim** olarak düşünmek kolaydır: $3$ satır, her satırda $4$ nokta.
Satırları tek tek sayınca $4$, $8$, $12$ elde edilir.

## Çarpanların yerini değiştirmek

Şimdi aynı dizilimi $90°$ döndürelim. Noktaların sayısı değişmez, ama artık $4$ satır ve her satırda $3$ nokta vardır.
Demek ki:

$$3 \cdot 4 = 4 \cdot 3$$

::manim{scene="ArrayRotation"}

Bu, çarpmanın **değişme özelliğidir**: her $a$ ve $b$ için $a \cdot b = b \cdot a$. Faydalı bir sonucu da var:
$9 \cdot 2$ zor görünürse, $2 \cdot 9 = 9 + 9 = 18$ olarak hesaplayabiliriz.

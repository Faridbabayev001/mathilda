---
title: "Karmaşık düzlem"
description: "a + bi sayısı düzlemde bir nokta olarak"
tags: [karmaşık sayılar]
order: 2
---

Gerçel sayılar bir doğruyu, sayı doğrusunu doldurur. Bir karmaşık sayı $z = a + bi$ iki sayıyla verilir, bu yüzden onu
**düzlemde bir nokta** olarak göstermek doğaldır: $z = a + bi$ sayısı $(a, b)$ noktasıdır.

- Yatay eksen **gerçel eksendir**: $a$ sayıları orada bulunur ($b = 0$).
- Dikey eksen **sanal eksendir**: $bi$ sayıları orada bulunur ($a = 0$).

::manim{scene="PointInPlane"}

## Mutlak değer (modül)

Başlangıç noktasından $z$ noktasına olan uzaklığa $z$'nin **modülü** denir. Pisagor teoremine göre:

$$|z| = \sqrt{a^2 + b^2}$$

Videoda $|3 + 2i| = \sqrt{9 + 4} = \sqrt{13}$. Başka bir örnek: $|-3 + 4i| = \sqrt{9 + 16} = 5$. Gerçel bir sayı için
modül olağan mutlak değerle aynıdır.

## Eşlenik

$z = a + bi$ sayısının **eşleniği** $\bar z = a - bi$'dir: nokta gerçel eksene göre yansıtılır. Bir sayıyı eşleniğiyle
çarparsak gerçel bir sayı elde ederiz:

$$z \cdot \bar z = (a + bi)(a - bi) = a^2 - b^2 i^2 = a^2 + b^2 = |z|^2$$

Örneğin $(3 + 2i)(3 - 2i) = 9 + 4 = 13$.

## Eşitlik

İki karmaşık sayı ancak hem gerçel hem de sanal kısımları eşitse eşittir. Düzlemde bu, aynı nokta demektir. Karmaşık
sayılar "büyük" ve "küçük" diye karşılaştırılamaz, ama modülleri karşılaştırılabilir.

## Tarihten

Karmaşık sayıları düzlemde nokta olarak düşünme fikri XVIII. yüzyılın sonu, XIX. yüzyılın başında ortaya çıktı
(Wessel, Argand, Gauss). Bundan sonra "sanal" sayılar görünür hâle geldi ve onlardan çekinilmez oldu.

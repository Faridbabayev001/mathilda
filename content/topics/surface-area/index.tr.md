---
title: "Yüzey alanı"
description: "Cisim açınıma dönüşür"
tags: [geometri]
order: 32
---

Bir cismin **yüzey alanı**, bütün yüzlerinin alanları toplamıdır. Bir hediye kutusunu sarmak için ne kadar kâğıt
gerektiğini, bir duvarı boyamak için ne kadar boya gideceğini bu ölçü söyler.

## Açınım

En kolay yol, cismi kesip düzleme **açmaktır**. Açınım düz şekillerden oluşur ve onların alanlarını bulmayı zaten
biliyoruz.

Küp açılınca **altı eş kare** elde edilir:

$$S = 6a^2$$

::manim{scene="CubeUnfolds"}

## Temel cisimler

| Cisim | Yüzey alanı |
|---|---|
| Küp, ayrıtı $a$ | $6a^2$ |
| Dikdörtgenler prizması $a \times b \times c$ | $2(ab + bc + ca)$ |
| Silindir | $2\pi r h + 2\pi r^2$ |
| Koni | $\pi r l + \pi r^2$ |
| Küre | $4\pi r^2$ |

## Örnek

$4 \times 3 \times 2$ boyutlarındaki kutu: $S = 2(12 + 6 + 8) = 52$ birim kare.

Bir küpün $11$ farklı açınımı vardır; haç biçimi bunlardan yalnızca biridir.

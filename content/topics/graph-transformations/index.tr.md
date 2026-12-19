---
title: "Grafik dönüşümleri"
description: "Öteleme, germe ve yansıma"
tags: [cebir]
order: 18
---

Bir fonksiyonun grafiğini biliyorsanız ona benzeyen onlarca fonksiyonun grafiğini de çizebilirsiniz. Her değişiklik
grafiği belirli bir şekilde **hareket ettirir**.

## Dört temel dönüşüm

| Değişiklik | Ne olur |
|---|---|
| $y = f(x - h)$ | $h$ birim **sağa** kayar |
| $y = f(x) + k$ | $k$ birim **yukarı** kayar |
| $y = a \cdot f(x)$, $a > 1$ | dikey yönde $a$ kat **gerilir** |
| $y = -f(x)$ | $x$ eksenine göre **yansır** |

Dikkat: $x - 2$ grafiği sola değil **sağa** götürür. Nedeni: eski grafikte $x = 0$'da olan nokta yeni grafikte
$x = 2$'de olur, çünkü orada $x - 2 = 0$.

::manim{scene="ShiftStretchReflect"}

## Örnek

$y = x^2$'den başlayarak:

$$y = x^2 \;\to\; y = (x-2)^2 \;\to\; y = (x-2)^2 + 1 \;\to\; y = -(x-2)^2 + 1$$

Son parabolün tepesi $(2;\,1)$ noktasındadır ve kolları aşağı bakar. Bu yazılış biçiminden tepeyi hemen okuyabiliriz.

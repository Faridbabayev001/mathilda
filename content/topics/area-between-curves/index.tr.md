---
title: "Eğriler arasındaki alan"
description: "İki grafik arasındaki dikey şeritler"
tags: [analiz]
order: 16
---

İki grafik arasındaki şekli de ince **dikey şeritlere** bölebiliriz. $f(x) \ge g(x)$ olan yerde şeridin yüksekliği
$f(x) - g(x)$, genişliği $dx$'tir. Şeritleri toplarsak:

$$S = \int_a^b \big(f(x) - g(x)\big)\,dx$$

Bu formül şeklin $x$ ekseninin üstünde ya da altında olmasına bağlı değildir: yalnızca "üst eğri eksi alt eğri"
önemlidir.

::manim{scene="VerticalStrips"}

## Örnek

$f(x) = 4x - x^2$ parabolü ile $g(x) = x$ doğrusu arasındaki alan.

1. **Kesişim noktaları**: $4x - x^2 = x \Rightarrow x(3 - x) = 0 \Rightarrow x = 0$, $x = 3$.
2. **Hangisi üstte?** Örneğin $x = 1$'de $f(1) = 3 > g(1) = 1$, demek ki parabol üsttedir.
3. **İntegral**:

$$S = \int_0^3 (3x - x^2)\,dx = \left(\frac{3x^2}{2} - \frac{x^3}{3}\right)\Big|_0^3 = \frac{27}{2} - 9 = 4{,}5$$

## Dikkat

Eğriler arada birkaç kez kesişiyorsa hangisinin üstte olduğu değişir. O zaman aralığı kesişim noktalarından bölüp her
parçayı ayrı hesaplamak gerekir.

---
title: "Əyrilər arasındakı sahə"
description: "İki qrafik arasındakı şaquli zolaqlar"
tags: [analiz]
order: 16
---

İki qrafik arasındakı fiquru da nazik **şaquli zolaqlara** bölmək olar. $f(x) \ge g(x)$ olan yerdə zolağın
hündürlüyü $f(x) - g(x)$, eni $dx$-dir. Zolaqları toplasaq:

$$S = \int_a^b \big(f(x) - g(x)\big)\,dx$$

Bu düstur fiqurun $x$ oxundan yuxarıda və ya aşağıda olmasından asılı deyil: yalnız "yuxarı əyri çıx aşağı əyri"
vacibdir.

::manim{scene="VerticalStrips"}

## Nümunə

$f(x) = 4x - x^2$ parabolası ilə $g(x) = x$ düz xətti arasındakı sahə.

1. **Kəsişmə nöqtələri**: $4x - x^2 = x \Rightarrow x(3 - x) = 0 \Rightarrow x = 0$, $x = 3$.
2. **Hansı yuxarıdadır?** Məsələn, $x = 1$-də $f(1) = 3 > g(1) = 1$, deməli parabola yuxarıdadır.
3. **İnteqral**:

$$S = \int_0^3 (3x - x^2)\,dx = \left(\frac{3x^2}{2} - \frac{x^3}{3}\right)\Big|_0^3 = \frac{27}{2} - 9 = 4{,}5$$

## Diqqət

Əyrilər arada bir neçə dəfə kəsişirsə, hansının yuxarıda olduğu dəyişir. Onda parçanı kəsişmə nöqtələrində bölüb hər
hissəni ayrıca hesablamaq lazımdır.

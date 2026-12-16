---
title: "Eyler düsturu"
description: "e^{iθ} vahid çevrə üzrə hərəkət edir"
tags: [kompleks ədədlər]
order: 6
---

Modulu $1$ olan kompleks ədədlər mərkəzi başlanğıcda olan **vahid çevrə** üzərindədir: $\cos\theta + i\sin\theta$.
Eyler bu ifadəni üstlü funksiya ilə bağladı:

$$e^{i\theta} = \cos\theta + i\sin\theta$$

Burada $\theta$ radianla ölçülür.

::manim{scene="WalkAroundCircle"}

$\theta$ artdıqca $e^{i\theta}$ nöqtəsi çevrə üzrə saat əqrəbinin əksinə hərəkət edir və qət etdiyi qövsün uzunluğu
düz $\theta$ olur. Nöqtənin həqiqi oxa kölgəsi $\cos\theta$, xəyali oxa kölgəsi isə $\sin\theta$-dır.

## Xüsusi qiymətlər

$$e^{i\pi/2} = i, \qquad e^{i\pi} = -1, \qquad e^{2\pi i} = 1$$

İkinci bərabərliyi başqa cür yazsaq, məşhur **Eyler eyniliyi** alınır:

$$e^{i\pi} + 1 = 0$$

Burada riyaziyyatın beş əsas ədədi bir yerə toplanıb: $0$, $1$, $\pi$, $e$ və $i$.

## Niyə üstlü funksiya?

Triqonometrik şəkildə vurduqda bucaqlar **toplanır**. Üstlü funksiyada da vurduqda üstlər toplanır:

$$e^{i\alpha} \cdot e^{i\beta} = e^{i(\alpha + \beta)}$$

Bu bərabərliyin hər iki tərəfini açsaq, $\cos(\alpha + \beta)$ və $\sin(\alpha + \beta)$ üçün cəm düsturları alınır.

Daha dəqiq izah sıralardan gəlir. $e^x = 1 + x + \dfrac{x^2}{2!} + \dfrac{x^3}{3!} + \dots$ sırasına $x = i\theta$
yazıb $i^2 = -1$ istifadə etsək, həqiqi hədlər $\cos\theta$ sırasını, xəyali hədlər isə $\sin\theta$ sırasını verir.

## Qısa yazılış

Hər kompleks ədədi indi qısa yazmaq olar: $z = re^{i\varphi}$. Məsələn, $1 + i = \sqrt{2}\,e^{i\pi/4}$.
Maraqlı nəticə: $i = e^{i\pi/2}$ olduğundan $i^i = e^{-\pi/2} \approx 0{,}208$, yəni həqiqi ədəddir.

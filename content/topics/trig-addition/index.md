---
title: "Toplama düsturları"
description: "İki ardıcıl dönmə ilə həndəsi sübut"
tags: [triqonometriya]
order: 7
---

$\sin(\alpha + \beta)$ heç də $\sin\alpha + \sin\beta$ deyil. Məsələn, $\sin(30^\circ + 60^\circ) = 1$, amma
$\sin 30^\circ + \sin 60^\circ \approx 1{,}37$. Doğru düstur belədir:

$$\sin(\alpha + \beta) = \sin\alpha\cos\beta + \cos\alpha\sin\beta$$

## Həndəsi sübut

Uzunluğu $1$ olan parçanı əvvəlcə $\alpha$, sonra daha $\beta$ qədər döndərək. Onun ucunun hündürlüyü
$\sin(\alpha + \beta)$-dır.

1. Hipotenuzu $1$, bucağı $\beta$ olan düzbucaqlı üçbucaq quraq. Onun katetləri $\cos\beta$ və $\sin\beta$-dır;
   $\cos\beta$ kateti $\alpha$ bucağı altında yatır.
2. $\cos\beta$ katetinin ucunun hündürlüyü $\sin\alpha \cdot \cos\beta$-dır.
3. $\sin\beta$ kateti şaquli ilə $\alpha$ bucağı əmələ gətirir, ona görə onun şaquli hissəsi $\cos\alpha \cdot \sin\beta$-dır.
4. İki hündürlüyün cəmi ucun tam hündürlüyüdür.

::manim{scene="SineOfSum"}

## Bütün düsturlar

$$\sin(\alpha \pm \beta) = \sin\alpha\cos\beta \pm \cos\alpha\sin\beta$$

$$\cos(\alpha \pm \beta) = \cos\alpha\cos\beta \mp \sin\alpha\sin\beta$$

$$\operatorname{tg}(\alpha \pm \beta) = \frac{\operatorname{tg}\alpha \pm \operatorname{tg}\beta}{1 \mp \operatorname{tg}\alpha\operatorname{tg}\beta}$$

Çıxma düsturları toplama düsturlarından $\beta$-nı $-\beta$ ilə əvəz etməklə alınır.

## Nümunə

$$\sin 75^\circ = \sin(45^\circ + 30^\circ) = \frac{\sqrt2}{2}\cdot\frac{\sqrt3}{2} + \frac{\sqrt2}{2}\cdot\frac12 = \frac{\sqrt6 + \sqrt2}{4}$$

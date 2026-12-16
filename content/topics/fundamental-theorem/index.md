---
title: "Nyuton–Leybnis düsturu"
description: "Sahə hündürlük sürəti ilə böyüyür"
tags: [analiz]
order: 15
---

Törəmə və inteqral əvvəlcə tamamilə fərqli məsələlər kimi görünür: biri meyl, digəri sahədir. Analizin əsas teoremi
onların **bir-birinin tərsi** olduğunu deyir.

## Sahə funksiyası

$A(x)$ $f$-in qrafiki altında $a$-dan $x$-ə qədər olan sahə olsun. $x$-i kiçik $dx$ qədər artıraq. Sahəyə eni $dx$,
hündürlüyü $f(x)$ olan nazik zolaq əlavə olunur:

$$dA = f(x)\,dx \quad\Longrightarrow\quad A'(x) = f(x)$$

::manim{scene="AreaGrowsWithHeight"}

Videoda yuxarıda sahə rənglənir, aşağıda isə onun qiyməti $A(x)$ çəkilir. Qrafik $f$ böyük olan yerdə dik, kiçik
olan yerdə yatıq qalxır: sahə **hündürlük sürəti ilə** böyüyür. Deməli $A$ $f$-in ibtidaisidir.

## Düstur

$F$ $f$-in istənilən ibtidaisidirsə:

$$\int_a^b f(x)\,dx = F(b) - F(a)$$

Bu, sahəni limitsiz, sadəcə ibtidai funksiya ilə hesablamağa imkan verir. Yazılış: $F(x)\big|_a^b = F(b) - F(a)$.

## Nümunələr

- $\displaystyle\int_0^3 x^2\,dx = \frac{x^3}{3}\Big|_0^3 = 9$.
- $\displaystyle\int_0^\pi \sin x\,dx = -\cos x\,\Big|_0^\pi = 1 + 1 = 2$: sinusun bir "təpəsinin" sahəsi düz $2$-dir.
- $\displaystyle\int_0^3 \left(\tfrac14 x^2 + \tfrac12\right)dx = \left(\tfrac{x^3}{12} + \tfrac{x}{2}\right)\Big|_0^3 = 2{,}25 + 1{,}5 = 3{,}75$.

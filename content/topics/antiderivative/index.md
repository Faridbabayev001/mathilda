---
title: "İbtidai funksiya"
description: "Meylləri eyni olan əyrilər ailəsi"
tags: [analiz]
order: 13
---

Törəmə funksiyadan meyli tapır. Tərs məsələ: meyl $f(x)$ məlumdur, funksiyanın özü nədir?

$F'(x) = f(x)$ olarsa, $F$ funksiyası $f$-in **ibtidai funksiyasıdır**. Məsələn, $\frac12 x^2$ funksiyası $x$-in
ibtidaisidir, çünki $\left(\frac12 x^2\right)' = x$.

## Niyə "+ C"?

Sabitin törəməsi sıfırdır, ona görə $\frac12 x^2 + 1$, $\frac12 x^2 - 2$ və s. də $x$-in ibtidaisidir. Onların
qrafikləri bir-birinin şaquli sürüşməsidir və **hər $x$-də meylləri eynidir**.

::manim{scene="FamilyOfCurves"}

Videoda şaquli xətt hərəkət etdikcə bütün əyrilərdə toxunanlar paralel qalır. Bütün ibtidailər ailəsi **qeyri-müəyyən
inteqral** adlanır:

$$\int f(x)\,dx = F(x) + C$$

## Cədvəl

| $f(x)$ | $\int f(x)\,dx$ |
|---|---|
| $x^n$ ($n \ne -1$) | $\frac{x^{n+1}}{n+1} + C$ |
| $\frac{1}{x}$ | $\ln\lvert x\rvert + C$ |
| $e^x$ | $e^x + C$ |
| $\sin x$ | $-\cos x + C$ |
| $\cos x$ | $\sin x + C$ |

## Nümunələr

- $\int (3x^2 + 2)\,dx = x^3 + 2x + C$.
- Sürət $v(t) = 2t$ m/s-dir və $t = 0$-da yol $s = 5$ m-dir. Onda $s(t) = t^2 + C$, $C = 5$, yəni $s(t) = t^2 + 5$.
  Başlanğıc şərt ailədən bir əyrini seçir.

---
title: "Monotonluq və ekstremumlar"
description: "f′-in işarəsi qrafikin qalxıb-enməsini həll edir"
tags: [analiz]
order: 9
---

Törəmə toxunanın meylidir. Ona görə onun **işarəsi** qrafikin hara getdiyini deyir:

- $f'(x) > 0$ olan intervalda funksiya **artır**;
- $f'(x) < 0$ olan intervalda funksiya **azalır**.

::manim{scene="SignOfDerivative"}

Videoda $f(x) = \frac12(x^3 - 3x)$ funksiyası və onun törəməsi $f'(x) = \frac32(x^2 - 1)$ alt-alta çəkilib. Törəmə
müsbət olan yerlərdə (yaşıl) qrafik qalxır, mənfi olan yerdə (qırmızı) enir.

## Ekstremumlar

Funksiyanın artmadan azalmağa keçdiyi nöqtə **maksimum**, azalmadan artmağa keçdiyi nöqtə isə **minimum**dur. Bu
nöqtələrdə toxunan üfüqidir:

$$f'(x) = 0$$

Videoda bu $x = -1$ (maksimum) və $x = 1$ (minimum) nöqtələridir.

Diqqət: $f'(x) = 0$ ekstremum üçün kifayət deyil. $f(x) = x^3$ üçün $f'(0) = 0$, amma funksiya hər yerdə artır. Həlledici
olan törəmənin **işarəsini dəyişməsidir**.

## Alqoritm

1. $f'(x)$-i tapın.
2. $f'(x) = 0$ tənliyini həll edin (və $f'$ olmayan nöqtələri tapın).
3. Bu nöqtələr arasındakı intervallarda $f'$-in işarəsini müəyyən edin.
4. İşarə $+$-dan $-$-ya keçirsə maksimum, $-$-dan $+$-ya keçirsə minimum.

**Nümunə.** $f(x) = x^2 - 4x + 1$: $f'(x) = 2x - 4 = 0 \Rightarrow x = 2$. Soldan $f' < 0$, sağdan $f' > 0$, yəni
$x = 2$ minimum nöqtəsidir, $f(2) = -3$.

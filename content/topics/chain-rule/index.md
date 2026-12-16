---
title: "Mürəkkəb funksiyanın törəməsi"
description: "Sürətlər dişli çarxlar kimi vurulur"
tags: [analiz]
order: 7
---

$y = \sin(x^2)$ kimi funksiyalar **mürəkkəbdir**: əvvəlcə $u = x^2$ hesablanır, sonra $y = \sin u$. Belə
funksiyanın törəməsi zəncir qaydası ilə tapılır:

$$\frac{dy}{dx} = \frac{dy}{du} \cdot \frac{du}{dx}$$

## Dişli çarxlar

Üç dişli çarx təsəvvür edək. Birinci çarx ($x$) bir dəfə fırlananda ikinci ($u$) üç dəfə fırlanır: $\frac{du}{dx} = 3$.
İkinci bir dəfə fırlananda üçüncü ($y$) iki dəfə fırlanır: $\frac{dy}{du} = 2$. Onda üçüncü çarx birincidən
$3 \cdot 2 = 6$ dəfə sürətlə fırlanır.

::manim{scene="Gears"}

Dəyişmə sürətləri **vurulur**. Zəncir qaydasının mənası budur.

## Düstur şəklində

$$\big(f(g(x))\big)' = f'(g(x)) \cdot g'(x)$$

"Xarici funksiyanın törəməsi (daxili toxunulmadan) vurulsun daxili funksiyanın törəməsinə."

## Nümunələr

- $\left(\sin x^2\right)' = \cos x^2 \cdot 2x$.
- $\left((3x + 1)^5\right)' = 5(3x + 1)^4 \cdot 3 = 15(3x + 1)^4$.
- $\left(e^{-x^2}\right)' = e^{-x^2} \cdot (-2x)$.
- $\left(\sqrt{1 + x^2}\right)' = \frac{1}{2\sqrt{1 + x^2}} \cdot 2x = \frac{x}{\sqrt{1 + x^2}}$.

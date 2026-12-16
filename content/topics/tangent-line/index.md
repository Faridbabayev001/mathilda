---
title: "Toxunanın tənliyi"
description: "Nöqtənin yaxınlığında əyriyə ən yaxşı uyğun gələn düz xətt"
tags: [analiz]
order: 8
---

$y = f(x)$ qrafikinin $x = a$ nöqtəsindəki toxunanı həmin nöqtədən keçən və meyli $f'(a)$ olan düz xəttdir:

$$y = f(a) + f'(a)\,(x - a)$$

## Niyə məhz bu düz xətt?

Qrafiki toxunma nöqtəsinin ətrafında getdikcə böyüdək. Əyri tədricən düzəlir və toxunanla üst-üstə düşür. Bu
nöqtənin yaxınlığında əyrini **ən yaxşı** təsvir edən düz xətt toxunandır.

::manim{scene="ZoomIn"}

## Nümunə

$f(x) = \frac13 x^3 - x + 1$, $a = 1{,}5$.

1. $f(1{,}5) = 1{,}125 - 1{,}5 + 1 = 0{,}625$.
2. $f'(x) = x^2 - 1$, deməli $f'(1{,}5) = 1{,}25$.
3. $y = 0{,}625 + 1{,}25(x - 1{,}5) = 1{,}25x - 1{,}25$.

## Təqribi hesablama

Toxunanın yaxınlıqda əyriyə uyğun gəlməsi təqribi hesablamaya imkan verir:

$$f(a + h) \approx f(a) + f'(a)\,h$$

**Nümunə.** $\sqrt{x}$ üçün $a = 4$: $\sqrt{4{,}1} \approx 2 + \frac{1}{2 \cdot 2} \cdot 0{,}1 = 2{,}025$. Dəqiq qiymət
$2{,}0248\ldots$-dir.

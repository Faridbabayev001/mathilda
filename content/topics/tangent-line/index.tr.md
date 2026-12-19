---
title: "Teğet doğrusunun denklemi"
description: "Bir noktanın yakınında eğriye en iyi uyan doğru"
tags: [analiz]
order: 8
---

$y = f(x)$ grafiğinin $x = a$ noktasındaki teğeti, o noktadan geçen ve eğimi $f'(a)$ olan doğrudur:

$$y = f(a) + f'(a)\,(x - a)$$

## Neden tam bu doğru?

Grafiği değme noktası çevresinde giderek büyütelim. Eğri yavaş yavaş düzleşir ve teğetle çakışır. Bu noktanın yakınında
eğriyi **en iyi** temsil eden doğru teğettir.

::manim{scene="ZoomIn"}

## Örnek

$f(x) = \frac13 x^3 - x + 1$, $a = 1{,}5$.

1. $f(1{,}5) = 1{,}125 - 1{,}5 + 1 = 0{,}625$.
2. $f'(x) = x^2 - 1$, demek ki $f'(1{,}5) = 1{,}25$.
3. $y = 0{,}625 + 1{,}25(x - 1{,}5) = 1{,}25x - 1{,}25$.

## Yaklaşık hesap

Teğetin yakında eğriye uyması yaklaşık hesaplamaya olanak verir:

$$f(a + h) \approx f(a) + f'(a)\,h$$

**Örnek.** $\sqrt{x}$ için $a = 4$: $\sqrt{4{,}1} \approx 2 + \frac{1}{2 \cdot 2} \cdot 0{,}1 = 2{,}025$. Gerçek değer
$2{,}0248\ldots$'dir.

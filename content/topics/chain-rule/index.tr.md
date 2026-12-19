---
title: "Bileşke fonksiyonun türevi"
description: "Hızlar dişli çarklar gibi çarpılır"
tags: [analiz]
order: 7
---

$y = \sin(x^2)$ gibi fonksiyonlar **bileşkedir**: önce $u = x^2$ hesaplanır, sonra $y = \sin u$. Böyle bir fonksiyonun
türevi zincir kuralıyla bulunur:

$$\frac{dy}{dx} = \frac{dy}{du} \cdot \frac{du}{dx}$$

## Dişli çarklar

Üç dişli çark düşünelim. Birinci çark ($x$) bir tur döndüğünde ikincisi ($u$) üç tur döner: $\frac{du}{dx} = 3$. İkinci
bir tur döndüğünde üçüncüsü ($y$) iki tur döner: $\frac{dy}{du} = 2$. O zaman üçüncü çark birinciden
$3 \cdot 2 = 6$ kat hızlı döner.

::manim{scene="Gears"}

Değişim hızları **çarpılır**. Zincir kuralının anlamı budur.

## Formül olarak

$$\big(f(g(x))\big)' = f'(g(x)) \cdot g'(x)$$

"Dış fonksiyonun türevi (içe dokunmadan) çarpı iç fonksiyonun türevi."

## Örnekler

- $\left(\sin x^2\right)' = \cos x^2 \cdot 2x$.
- $\left((3x + 1)^5\right)' = 5(3x + 1)^4 \cdot 3 = 15(3x + 1)^4$.
- $\left(e^{-x^2}\right)' = e^{-x^2} \cdot (-2x)$.
- $\left(\sqrt{1 + x^2}\right)' = \frac{1}{2\sqrt{1 + x^2}} \cdot 2x = \frac{x}{\sqrt{1 + x^2}}$.

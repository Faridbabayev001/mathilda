---
title: "Törəmənin qaydaları"
description: "Böyüyən kvadratdan (x²)′ = 2x"
tags: [analiz]
order: 5
---

Törəməni hər dəfə limitlə hesablamaq çətindir. Bir neçə qayda bunu sadələşdirir.

## $(x^2)' = 2x$ niyə?

Tərəfi $x$ olan kvadratın sahəsi $x^2$-dir. Tərəfi kiçik $dx$ qədər artıraq. Sahəyə üç parça əlavə olunur: iki
nazik zolaq ($x \cdot dx$) və kiçik künc kvadratı ($dx^2$):

$$d(x^2) = 2x\,dx + dx^2$$

::manim{scene="GrowingSquare"}

$dx$-ə bölsək, $2x + dx$ alınır. $dx \to 0$ olduqda künc yox olur və $(x^2)' = 2x$ qalır. Kub üçün eyni fikir üç
nazik lövhə verir: $(x^3)' = 3x^2$.

## Əsas düsturlar

| Funksiya | Törəmə |
|---|---|
| $c$ (sabit) | $0$ |
| $x^n$ | $n\,x^{n-1}$ |
| $\sqrt{x}$ | $\frac{1}{2\sqrt{x}}$ |
| $\sin x$ | $\cos x$ |
| $\cos x$ | $-\sin x$ |
| $e^x$ | $e^x$ |
| $\ln x$ | $\frac{1}{x}$ |

## Hesablama qaydaları

$$(c\,f)' = c\,f', \qquad (f \pm g)' = f' \pm g'$$

**Nümunə.** $(3x^4 - 5x^2 + 7)' = 12x^3 - 10x$.

Hasil, nisbət və mürəkkəb funksiyanın törəməsi üçün ayrıca qaydalar var.

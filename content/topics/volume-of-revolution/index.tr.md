---
title: "Dönel cismin hacmi"
description: "Eğri döner ve bir cisme dönüşür"
tags: [analiz]
order: 17
---

$y = f(x)$ eğrisini $[a;\,b]$ aralığında $x$ ekseni etrafında döndürelim. Uzayda bir **dönel cisim** oluşur: vazo,
kadeh, paraboloit.

## Disk yöntemi

Cismi $x$ eksenine dik ince **disklere** keselim. $x$ noktasındaki diskin yarıçapı $f(x)$, kalınlığı $dx$'tir, hacmi
ise

$$dV = \pi f(x)^2\,dx$$

Diskleri toplarsak:

$$V = \pi \int_a^b f(x)^2\,dx$$

::manim{scene="SpinIntoSolid"}

## Örnek

$y = \sqrt{x}$ eğrisi $[0;\,4]$ aralığında döner (videodaki paraboloit):

$$V = \pi \int_0^4 (\sqrt{x})^2\,dx = \pi \int_0^4 x\,dx = \pi \cdot \frac{x^2}{2}\Big|_0^4 = 8\pi \approx 25{,}1$$

İlginçtir: bu, aynı yarıçap ve yükseklikteki silindirin ($\pi \cdot 2^2 \cdot 4 = 16\pi$) tam yarısıdır.

## Bilinen formüllerin kontrolü

- Koni: $y = \frac{r}{h}x$, $[0;\,h]$: $V = \pi \int_0^h \frac{r^2}{h^2}x^2\,dx = \frac13 \pi r^2 h$.
- Küre: $y = \sqrt{r^2 - x^2}$, $[-r;\,r]$: $V = \pi \int_{-r}^{r} (r^2 - x^2)\,dx = \frac43 \pi r^3$.

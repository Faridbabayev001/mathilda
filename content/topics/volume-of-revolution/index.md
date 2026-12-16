---
title: "Fırlanma cisminin həcmi"
description: "Əyri fırlanıb cismə çevrilir"
tags: [analiz]
order: 17
---

$y = f(x)$ əyrisini $[a;\,b]$ parçasında $x$ oxu ətrafında fırladaq. Fəzada **fırlanma cismi** alınır: vaza, qədəh,
paraboloid.

## Disklər üsulu

Cismi $x$ oxuna perpendikulyar nazik **disklərə** kəsək. $x$ nöqtəsindəki diskin radiusu $f(x)$, qalınlığı $dx$-dir,
həcmi isə

$$dV = \pi f(x)^2\,dx$$

Diskləri toplasaq:

$$V = \pi \int_a^b f(x)^2\,dx$$

::manim{scene="SpinIntoSolid"}

## Nümunə

$y = \sqrt{x}$ əyrisi $[0;\,4]$ parçasında fırlanır (videodakı paraboloid):

$$V = \pi \int_0^4 (\sqrt{x})^2\,dx = \pi \int_0^4 x\,dx = \pi \cdot \frac{x^2}{2}\Big|_0^4 = 8\pi \approx 25{,}1$$

Maraqlıdır: bu, eyni radiuslu və hündürlüklü silindrin ($\pi \cdot 2^2 \cdot 4 = 16\pi$) düz yarısıdır.

## Tanış düsturların yoxlanması

- Konus: $y = \frac{r}{h}x$, $[0;\,h]$: $V = \pi \int_0^h \frac{r^2}{h^2}x^2\,dx = \frac13 \pi r^2 h$.
- Kürə: $y = \sqrt{r^2 - x^2}$, $[-r;\,r]$: $V = \pi \int_{-r}^{r} (r^2 - x^2)\,dx = \frac43 \pi r^3$.

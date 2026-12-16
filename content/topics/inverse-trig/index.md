---
title: "Tərs triqonometrik funksiyalar"
description: "Məhdudlaşdırılmış dalğa y = x düz xəttinə görə əks olunur"
tags: [triqonometriya]
order: 12
---

$\sin x = \frac12$ olduqda $x$ nədir? Cavab çoxdur: $\frac{\pi}{6}$, $\frac{5\pi}{6}$, $\frac{13\pi}{6}$ və s. Funksiyanın
tərsini qurmaq üçün hər qiymət **bir dəfə** alınmalıdır, sinus isə hər qiyməti sonsuz sayda alır.

## Həll: oblastı məhdudlaşdırmaq

Sinus dalğasından yalnız $\left[-\frac{\pi}{2};\,\frac{\pi}{2}\right]$ parçasını saxlayaq. Burada sinus artır və
$-1$-dən $1$-ə qədər hər qiyməti düz bir dəfə alır. Bu parçanı $y = x$ düz xəttinə görə əks etdirsək, **arksinusun**
qrafiki alınır.

::manim{scene="RestrictAndReflect"}

$$\arcsin a = x \quad\Longleftrightarrow\quad \sin x = a, \quad x \in \left[-\tfrac{\pi}{2};\,\tfrac{\pi}{2}\right]$$

Yəni $\arcsin a$ sinusu $a$-ya bərabər olan bucaqdır (ən "yaxın" bucaq). Məsələn,
$\arcsin\frac12 = \frac{\pi}{6}$, $\arcsin(-1) = -\frac{\pi}{2}$.

## Digər tərs funksiyalar

| Funksiya | Təyin oblastı | Qiymətlər oblastı |
|---|---|---|
| $\arcsin x$ | $[-1;\,1]$ | $\left[-\frac{\pi}{2};\,\frac{\pi}{2}\right]$ |
| $\arccos x$ | $[-1;\,1]$ | $[0;\,\pi]$ |
| $\operatorname{arctg} x$ | bütün ədədlər | $\left(-\frac{\pi}{2};\,\frac{\pi}{2}\right)$ |

Kosinus üçün $[0;\,\pi]$ parçası seçilir, çünki kosinus orada azalır. Məsələn, $\arccos\left(-\frac12\right) = \frac{2\pi}{3}$,
$\operatorname{arctg} 1 = \frac{\pi}{4}$.

## Faydalı bərabərliklər

- $\arcsin(-x) = -\arcsin x$, $\arccos(-x) = \pi - \arccos x$.
- $\arcsin x + \arccos x = \frac{\pi}{2}$.

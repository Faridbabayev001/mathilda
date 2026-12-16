---
title: "Triqonometrik tənliklər"
description: "Üfüqi düz xətt dalğanı sonsuz sayda nöqtədə kəsir"
tags: [triqonometriya]
order: 11
---

$\sin x = a$ tənliyini həll etmək $y = \sin x$ dalğası ilə $y = a$ üfüqi düz xəttinin kəsişmə nöqtələrini tapmaq
deməkdir.

::manim{scene="LineCutsWave"}

Videoda görünür:

- $|a| < 1$ olduqda düz xətt dalğanı **sonsuz sayda** nöqtədə kəsir: hər dövrdə iki dəfə.
- $a = \pm 1$ olduqda düz xətt dalğaya yalnız zirvələrdə toxunur: hər dövrdə bir həll.
- $|a| > 1$ olduqda kəsişmə yoxdur: **həll yoxdur**.

## $\sin x = \frac12$

Bir dövr daxilində iki həll var: $x = \frac{\pi}{6}$ və $x = \pi - \frac{\pi}{6} = \frac{5\pi}{6}$. Sinusun dövrü
$2\pi$ olduğu üçün qalan həllər bunlara $2\pi$-nin tam misillərini əlavə etməklə alınır:

$$x = \frac{\pi}{6} + 2\pi k, \qquad x = \frac{5\pi}{6} + 2\pi k, \qquad k \in \mathbb{Z}$$

## Ümumi düsturlar

$$\sin x = a: \quad x = (-1)^k \arcsin a + \pi k$$

$$\cos x = a: \quad x = \pm\arccos a + 2\pi k$$

$$\operatorname{tg} x = a: \quad x = \operatorname{arctg} a + \pi k$$

Burada $k \in \mathbb{Z}$; sinus və kosinus üçün $|a| \le 1$ olmalıdır.

## Nümunə

$2\cos x + 1 = 0 \;\Rightarrow\; \cos x = -\frac12 \;\Rightarrow\; x = \pm\frac{2\pi}{3} + 2\pi k$.

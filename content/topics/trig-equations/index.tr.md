---
title: "Trigonometrik denklemler"
description: "Yatay bir doğru dalgayı sonsuz sayıda noktada keser"
tags: [trigonometri]
order: 11
---

$\sin x = a$ denklemini çözmek, $y = \sin x$ dalgası ile yatay $y = a$ doğrusunun kesişim noktalarını bulmak demektir.

::manim{scene="LineCutsWave"}

Videoda görüldüğü gibi:

- $|a| < 1$ iken doğru dalgayı **sonsuz sayıda** noktada keser: her periyotta iki kez.
- $a = \pm 1$ iken doğru dalgaya yalnızca tepelerde değer: her periyotta bir çözüm.
- $|a| > 1$ iken kesişim yoktur: **çözüm yoktur**.

## $\sin x = \frac12$

Bir periyot içinde iki çözüm vardır: $x = \frac{\pi}{6}$ ve $x = \pi - \frac{\pi}{6} = \frac{5\pi}{6}$. Sinüsün periyodu
$2\pi$ olduğu için diğer çözümler bunlara $2\pi$'nin tam katları eklenerek bulunur:

$$x = \frac{\pi}{6} + 2\pi k, \qquad x = \frac{5\pi}{6} + 2\pi k, \qquad k \in \mathbb{Z}$$

## Genel formüller

$$\sin x = a: \quad x = (-1)^k \arcsin a + \pi k$$

$$\cos x = a: \quad x = \pm\arccos a + 2\pi k$$

$$\tan x = a: \quad x = \arctan a + \pi k$$

Burada $k \in \mathbb{Z}$; sinüs ve kosinüs için $|a| \le 1$ olmalıdır.

## Örnek

$2\cos x + 1 = 0 \;\Rightarrow\; \cos x = -\frac12 \;\Rightarrow\; x = \pm\frac{2\pi}{3} + 2\pi k$.

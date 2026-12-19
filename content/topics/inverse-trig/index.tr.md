---
title: "Ters trigonometrik fonksiyonlar"
description: "Kısıtlanmış dalga y = x doğrusuna göre yansıtılır"
tags: [trigonometri]
order: 12
---

$\sin x = \frac12$ ise $x$ nedir? Cevap çoktur: $\frac{\pi}{6}$, $\frac{5\pi}{6}$, $\frac{13\pi}{6}$ vb. Bir fonksiyonun
tersini kurmak için her değerin **bir kez** alınması gerekir, sinüs ise her değeri sonsuz kez alır.

## Çözüm: tanım kümesini kısıtlamak

Sinüs dalgasının yalnızca $\left[-\frac{\pi}{2};\,\frac{\pi}{2}\right]$ parçasını tutalım. Burada sinüs artandır ve
$-1$'den $1$'e kadar her değeri tam bir kez alır. Bu parçayı $y = x$ doğrusuna göre yansıtırsak **arksinüsün** grafiği
elde edilir.

::manim{scene="RestrictAndReflect"}

$$\arcsin a = x \quad\Longleftrightarrow\quad \sin x = a, \quad x \in \left[-\tfrac{\pi}{2};\,\tfrac{\pi}{2}\right]$$

Yani $\arcsin a$, sinüsü $a$'ya eşit olan açıdır (en "yakın" açı). Örneğin $\arcsin\frac12 = \frac{\pi}{6}$,
$\arcsin(-1) = -\frac{\pi}{2}$.

## Diğer ters fonksiyonlar

| Fonksiyon | Tanım kümesi | Görüntü kümesi |
|---|---|---|
| $\arcsin x$ | $[-1;\,1]$ | $\left[-\frac{\pi}{2};\,\frac{\pi}{2}\right]$ |
| $\arccos x$ | $[-1;\,1]$ | $[0;\,\pi]$ |
| $\arctan x$ | bütün sayılar | $\left(-\frac{\pi}{2};\,\frac{\pi}{2}\right)$ |

Kosinüs için $[0;\,\pi]$ aralığı seçilir, çünkü kosinüs orada azalandır. Örneğin
$\arccos\left(-\frac12\right) = \frac{2\pi}{3}$, $\arctan 1 = \frac{\pi}{4}$.

## Faydalı eşitlikler

- $\arcsin(-x) = -\arcsin x$, $\arccos(-x) = \pi - \arccos x$.
- $\arcsin x + \arccos x = \frac{\pi}{2}$.

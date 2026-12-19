---
title: "Kosinüs teoremi"
description: "Pisagor teoremi ve düzeltme terimi"
tags: [trigonometri]
order: 10
---

Bir üçgenin iki kenarı $a$, $b$ ve aralarındaki $\gamma$ açısı biliniyorsa üçüncü kenar şöyle bulunur:

$$c^2 = a^2 + b^2 - 2ab\cos\gamma$$

Bu, **Pisagor teoreminin genelleştirilmesidir**. $\gamma = 90^\circ$ iken $\cos\gamma = 0$ olur ve formül
$c^2 = a^2 + b^2$'ye dönüşür. $-2ab\cos\gamma$ terimi, açının dik açıdan ne kadar farklı olduğunu hesaba katan bir
**düzeltmedir**.

::manim{scene="CorrectionTerm"}

Videoda $a = 3$, $b = 4$ kenarları $\gamma$ açısı etrafında bir "menteşe" gibi açılıp kapanır:

- $\gamma = 90^\circ$: $c^2 = 25$, $c = 5$.
- $\gamma < 90^\circ$ (dar açı): $\cos\gamma > 0$, düzeltme negatiftir, $c$ kısalır. $\gamma = 60^\circ$ iken $c^2 = 13$.
- $\gamma > 90^\circ$ (geniş açı): $\cos\gamma < 0$, düzeltme pozitiftir, $c$ uzar. $\gamma = 120^\circ$ iken $c^2 = 37$.

## İspat fikri

$A$ köşesinden $a$ kenarına bir yükseklik indirelim. Yükseklik $b\sin\gamma$'dır, ayağı ise $C$'den $b\cos\gamma$
uzaklıktadır. Küçük dik üçgende Pisagor teoremi:

$$c^2 = (b\sin\gamma)^2 + (a - b\cos\gamma)^2 = a^2 + b^2 - 2ab\cos\gamma$$

## Açıyı bulmak

Üç kenar biliniyorsa formülü açıya göre çözeriz:

$$\cos\gamma = \frac{a^2 + b^2 - c^2}{2ab}$$

**Örnek.** Kenarları $5$, $7$, $8$ olan üçgende $7$ kenarının karşısındaki açı:
$\cos\gamma = \frac{25 + 64 - 49}{2 \cdot 5 \cdot 8} = \frac12$, yani $\gamma = 60^\circ$.

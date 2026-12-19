---
title: "Tümevarım"
description: "Devrilen domino taşları"
tags: [ayrık matematik]
order: 6
---

Bir iddiayı **bütün** doğal sayılar için nasıl ispatlarız? Onları tek tek kontrol etmek imkânsızdır. Bunun için
**matematiksel tümevarım** yöntemi vardır.

## İki adım

1. **Başlangıç adımı**: iddia $n = 1$ için doğrudur, $P(1)$.
2. **Tümevarım adımı**: iddia bir $k$ için doğruysa $k + 1$ için de doğrudur, $P(k) \Rightarrow P(k+1)$.

O zaman iddia bütün $n$ için doğrudur.

::manim{scene="FallingDominoes"}

Domino taşlarını düşünün. İlk taş devrilir (başlangıç), devrilen her taş kendisinden sonrakini devirir (adım). Demek ki
sıra ne kadar uzun olursa olsun hepsi devrilir.

## Örnek

$$1 + 2 + \ldots + n = \frac{n(n+1)}{2}$$

- **Başlangıç**: $n = 1$: $1 = \frac{1 \cdot 2}{2}$. Doğru.
- **Adım**: $1 + \ldots + k = \frac{k(k+1)}{2}$ olsun. İki tarafa $k + 1$ ekleyelim:

$$1 + \ldots + k + (k+1) = \frac{k(k+1)}{2} + (k + 1) = \frac{(k+1)(k+2)}{2}$$

Bu da formülün $n = k + 1$ için yazılışıdır. İspat tamamlandı.

## Dikkat

İki adım da önemlidir. Başlangıç olmadan "adım" hiçbir şey vermez: $n = n + 1$ iddiası için adım doğrudur, ama iddia
hiçbir $n$ için doğru değildir. İlk taş devrilmezse hiçbiri devrilmez.

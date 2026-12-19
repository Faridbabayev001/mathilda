---
title: "Artanlık, azalanlık ve ekstremumlar"
description: "f′'nin işareti grafiğin yükselip alçalmasını belirler"
tags: [analiz]
order: 9
---

Türev teğetin eğimidir. Bu yüzden **işareti** grafiğin nereye gittiğini söyler:

- $f'(x) > 0$ olan aralıkta fonksiyon **artandır**;
- $f'(x) < 0$ olan aralıkta fonksiyon **azalandır**.

::manim{scene="SignOfDerivative"}

Videoda $f(x) = \frac12(x^3 - 3x)$ fonksiyonu ve türevi $f'(x) = \frac32(x^2 - 1)$ alt alta çizilmiştir. Türevin pozitif
olduğu yerlerde (yeşil) grafik yükselir, negatif olduğu yerde (kırmızı) alçalır.

## Ekstremumlar

Fonksiyonun artmaktan azalmaya geçtiği nokta **maksimum**, azalmaktan artmaya geçtiği nokta ise **minimumdur**. Bu
noktalarda teğet yataydır:

$$f'(x) = 0$$

Videoda bunlar $x = -1$ (maksimum) ve $x = 1$ (minimum) noktalarıdır.

Dikkat: $f'(x) = 0$ ekstremum için yeterli değildir. $f(x) = x^3$ için $f'(0) = 0$, ama fonksiyon her yerde artandır.
Belirleyici olan türevin **işaret değiştirmesidir**.

## Algoritma

1. $f'(x)$'i bulun.
2. $f'(x) = 0$ denklemini çözün (ve $f'$'nin olmadığı noktaları bulun).
3. Bu noktalar arasındaki aralıklarda $f'$'nin işaretini belirleyin.
4. İşaret $+$'dan $-$'ye geçiyorsa maksimum, $-$'den $+$'ya geçiyorsa minimum.

**Örnek.** $f(x) = x^2 - 4x + 1$: $f'(x) = 2x - 4 = 0 \Rightarrow x = 2$. Solda $f' < 0$, sağda $f' > 0$, yani $x = 2$
bir minimum noktasıdır, $f(2) = -3$.

---
title: "Diskriminant"
description: "D'nin işareti ikinci dereceden denklemin kaç kökü olduğunu söyler"
tags: [cebir]
order: 15
---

$ax^2 + bx + c = 0$ denkleminin kökleri, $y = ax^2 + bx + c$ parabolünün $x$ eksenini **kestiği noktalardır**. Parabol
ekseni iki noktada kesebilir, ona bir noktada teğet olabilir ya da tamamen üstünde (altında) kalabilir.

## Diskriminant

Hangi durumun gerçekleştiğini tek bir sayı söyler:

$$D = b^2 - 4ac$$

| $D$ | Kök sayısı | Parabol |
|---|---|---|
| $D > 0$ | $2$ | ekseni iki noktada keser |
| $D = 0$ | $1$ | eksene teğettir |
| $D < 0$ | $0$ | eksene ulaşmaz |

::manim{scene="ThreeCases"}

Videoda $y = x^2 - 2x + c$ parabolü $c$ değiştikçe yukarı çıkar:

- $c = -3$: $D = 4 + 12 = 16 > 0$, kökler $-1$ ve $3$.
- $c = 1$: $D = 4 - 4 = 0$, tek kök $x = 1$.
- $c = 3$: $D = 4 - 12 = -8 < 0$, gerçel kök yoktur.

## Kök formülü

$D \ge 0$ olduğunda:

$$x = \frac{-b \pm \sqrt{D}}{2a}$$

$\pm$ işareti iki kökü verir; $D = 0$ iken ikisi çakışır. $D < 0$ iken negatif bir sayının karekökü alınamaz, bu yüzden
gerçel kök yoktur.

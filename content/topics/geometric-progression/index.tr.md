---
title: "Geometrik dizi"
description: "1/2 + 1/4 + 1/8 + … = 1"
tags: [cebir]
order: 26
---

**Geometrik dizide** her terim bir öncekinin aynı sayıyla çarpımıdır. Bu sayıya **ortak çarpan** denir ve burada $q$
ile gösterilir.

$$3,\; 6,\; 12,\; 24,\; \dots \quad (q = 2) \qquad\qquad 1,\; \tfrac12,\; \tfrac14,\; \tfrac18,\; \dots \quad \left(q = \tfrac12\right)$$

## n. terim ve toplam

$$b_n = b_1 \cdot q^{\,n-1}, \qquad S_n = b_1 \cdot \frac{q^n - 1}{q - 1} \quad (q \ne 1)$$

Örneğin $1 + 2 + 4 + \dots + 512$ ($10$ terim): $S_{10} = \frac{2^{10} - 1}{2 - 1} = 1023$.

## Sonsuz toplam

Sonsuz sayıda sayının toplamı sonlu olabilir mi? Kenarı $1$ olan bir kareye bakalım:

- Yarısını boyayalım: $\frac12$.
- Kalan kısmın yarısını: $\frac14$.
- Yine kalanın yarısını: $\frac18$ ve böyle devam eder.

Her adımda boş kalan kısım yarıya iner, ama karenin dışına asla çıkmayız. Boyalı alan $1$'e istediğimiz kadar yaklaşır:

$$\frac12 + \frac14 + \frac18 + \frac1{16} + \dots = 1$$

::manim{scene="HalvesFillSquare"}

## Formül

$|q| < 1$ iken sonsuz geometrik dizinin toplamı:

$$S = \frac{b_1}{1 - q}$$

Kontrol: $b_1 = \frac12$, $q = \frac12$: $S = \frac{1/2}{1/2} = 1$.

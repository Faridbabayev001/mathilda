---
title: "Həndəsi silsilə"
description: "1/2 + 1/4 + 1/8 + … = 1"
tags: [cəbr]
order: 26
---

**Həndəsi silsilədə** hər hədd əvvəlkinin eyni ədədə hasilidir. Bu ədəd **vuruq** adlanır və $q$ ilə işarə olunur.

$$3,\; 6,\; 12,\; 24,\; \dots \quad (q = 2) \qquad\qquad 1,\; \tfrac12,\; \tfrac14,\; \tfrac18,\; \dots \quad \left(q = \tfrac12\right)$$

## n-ci hədd və cəm

$$b_n = b_1 \cdot q^{\,n-1}, \qquad S_n = b_1 \cdot \frac{q^n - 1}{q - 1} \quad (q \ne 1)$$

Məsələn, $1 + 2 + 4 + \dots + 512$ ($10$ hədd): $S_{10} = \frac{2^{10} - 1}{2 - 1} = 1023$.

## Sonsuz cəm

Sonsuz sayda ədədin cəmi sonlu ola bilərmi? Tərəfi $1$ olan kvadrata baxaq:

- Yarısını rəngləyək: $\frac12$.
- Qalan hissənin yarısını: $\frac14$.
- Yenə qalanın yarısını: $\frac18$, və s.

Hər addımda boş qalan hissə yarıya enir, amma kvadratdan kənara heç vaxt çıxmırıq. Rənglənmiş sahə $1$-ə
istənilən qədər yaxınlaşır:

$$\frac12 + \frac14 + \frac18 + \frac1{16} + \dots = 1$$

::manim{scene="HalvesFillSquare"}

## Düstur

$|q| < 1$ olduqda sonsuz həndəsi silsilənin cəmi:

$$S = \frac{b_1}{1 - q}$$

Yoxlama: $b_1 = \frac12$, $q = \frac12$: $S = \frac{1/2}{1/2} = 1$.

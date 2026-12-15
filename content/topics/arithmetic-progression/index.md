---
title: "Ədədi silsilə"
description: "Gauss pilləkəni düzbucaqlıya çevrilir"
tags: [cəbr]
order: 25
---

**Ədədi silsilədə** hər hədd əvvəlkindən eyni ədəd qədər fərqlənir. Bu ədəd **fərq** adlanır və $d$ ilə işarə
olunur.

$$3,\; 7,\; 11,\; 15,\; 19,\; \dots \qquad (d = 4)$$

## n-ci hədd

Birinci həddən başlayıb $n - 1$ dəfə $d$ əlavə edirik:

$$a_n = a_1 + (n - 1)\,d$$

Məsələn, yuxarıdakı silsilənin $10$-cu həddi: $a_{10} = 3 + 9 \cdot 4 = 39$.

## Cəm: Gauss üsulu

Rəvayətə görə kiçik Gauss $1$-dən $100$-ə qədər ədədləri bir neçə saniyəyə toplayıb. Fikri şəkildə görmək olur:

- $1 + 2 + \dots + 8$ cəmi pilləkən şəklində xanalardır.
- Eyni pilləkənin çevrilmiş nüsxəsi onu tam $8 \times 9$ düzbucaqlıya tamamlayır.
- Deməli iki cəm $8 \cdot 9 = 72$, bir cəm isə $36$-dır.

::manim{scene="GaussStaircase"}

Ümumi düstur:

$$S_n = \frac{(a_1 + a_n)\,n}{2}$$

Gaussun məsələsi: $1 + 2 + \dots + 100 = \frac{(1 + 100) \cdot 100}{2} = 5050$.

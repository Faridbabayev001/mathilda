---
title: "Üstel fonksiyon"
description: "İki katına çıkma doğrusal artışı nasıl geride bırakır"
tags: [cebir]
order: 22
---

**Üstel fonksiyon** $y = a^x$ biçimindedir ($a > 0$, $a \ne 1$). Burada değişken üstedir. Bu küçük fark çok büyük bir
sonuç doğurur.

## İki tür artış

- **Doğrusal** artış $y = 2x$: her adımda aynı sayı **eklenir**: $2, 4, 6, 8, 10, 12$.
- **Üstel** artış $y = 2^x$: her adımda aynı sayıyla **çarpılır**: $2, 4, 8, 16, 32, 64$.

Başta birlikte giderler, ama kısa sürede iki katına çıkma doğrusal artışı geçer ve hızla uzaklaşır.

::manim{scene="DoublingVsLinear"}

## Grafiğin özellikleri

- Her zaman $(0;\,1)$ noktasından geçer, çünkü $a^0 = 1$.
- Her zaman pozitiftir: $a^x > 0$.
- $a > 1$ iken artar, $0 < a < 1$ iken azalır.
- Sol tarafta $x$ eksenine yaklaşır ama ona hiçbir zaman değmez.

## Hayatta

Bir bakteri kolonisi her saat iki katına çıkıyorsa $10$ saat sonra $2^{10} = 1024$ kat büyür. Banka faizi, nüfus artışı
ve radyoaktif bozunma da üstel fonksiyonla tanımlanır.

---
title: "e sayısı"
description: "Faizin giderek daha fazla parçaya bölünmesi"
tags: [analiz]
order: 12
---

Bankaya $1$ lira yatırıyoruz, yıllık faiz $\%100$. Yılın sonunda $2$ lira olur. Faizi yılda iki kez işletirsek ne olur?
Her yarım yılda $\%50$: $1 \cdot 1{,}5 \cdot 1{,}5 = 2{,}25$. Ayda bir kez, $12$ parça:
$\left(1 + \frac{1}{12}\right)^{12} \approx 2{,}613$.

Genel olarak yılı $n$ parçaya bölersek:

$$\left(1 + \frac{1}{n}\right)^n$$

::manim{scene="CompoundSteps"}

Parça sayısı arttıkça tutar artar, ama sınırsız artmaz: belirli bir sayıya yaklaşır. Bu sayıya **$e$** denir:

$$e = \lim_{n\to\infty} \left(1 + \frac{1}{n}\right)^n = 2{,}718281828\ldots$$

| $n$ | $1$ | $2$ | $12$ | $365$ | $10^6$ |
|---|---|---|---|---|---|
| $\left(1 + \frac1n\right)^n$ | $2$ | $2{,}25$ | $2{,}6130$ | $2{,}7146$ | $2{,}7183$ |

## $e$ neden özeldir?

- $e$, $\pi$ gibi irrasyonel, hatta aşkın bir sayıdır.
- $y = e^x$ fonksiyonunun türevi kendisine eşittir: $(e^x)' = e^x$. Grafiğin her noktasında eğim yüksekliğe eşittir.
- $e$ tabanlı logaritmaya **doğal logaritma** denir: $\ln x = \log_e x$ ve $(\ln x)' = \frac{1}{x}$.

## Nerede karşımıza çıkar?

Sürekli faiz, nüfus artışı, radyoaktif bozunma, soğuma: değişim hızının miktarın kendisiyle orantılı olduğu her yerde
$e^{kt}$ fonksiyonu ortaya çıkar.

## Başka bir formül

$$e = 1 + \frac{1}{1!} + \frac{1}{2!} + \frac{1}{3!} + \ldots$$

Yalnızca $10$ terim $e$'yi $7$ ondalık basamak doğrulukla verir.

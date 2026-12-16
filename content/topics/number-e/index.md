---
title: "e ədədi"
description: "Faizin getdikcə daha çox hissəyə bölünməsi"
tags: [analiz]
order: 12
---

Banka $1$ manat qoyuruq, illik faiz $100\%$-dir. İlin sonunda $2$ manat olur. Faizi ildə iki dəfə hesablasaq nə
olar? Hər yarım ildə $50\%$: $1 \cdot 1{,}5 \cdot 1{,}5 = 2{,}25$. Ayda bir dəfə, $12$ hissə:
$\left(1 + \frac{1}{12}\right)^{12} \approx 2{,}613$.

Ümumiyyətlə, ili $n$ hissəyə bölsək:

$$\left(1 + \frac{1}{n}\right)^n$$

::manim{scene="CompoundSteps"}

Hissələr çoxaldıqca məbləğ artır, amma sonsuz artmır: müəyyən ədədə yaxınlaşır. Bu ədəd **$e$** adlanır:

$$e = \lim_{n\to\infty} \left(1 + \frac{1}{n}\right)^n = 2{,}718281828\ldots$$

| $n$ | $1$ | $2$ | $12$ | $365$ | $10^6$ |
|---|---|---|---|---|---|
| $\left(1 + \frac1n\right)^n$ | $2$ | $2{,}25$ | $2{,}6130$ | $2{,}7146$ | $2{,}7183$ |

## Niyə $e$ xüsusidir?

- $e$ $\pi$ kimi irrasional, hətta transsendent ədəddir.
- $y = e^x$ funksiyasının törəməsi özünə bərabərdir: $(e^x)' = e^x$. Qrafikin hər nöqtəsində meyl hündürlüyə
  bərabərdir.
- $e$ əsaslı loqarifm **natural loqarifm** adlanır: $\ln x = \log_e x$, və $(\ln x)' = \frac{1}{x}$.

## Harada rast gəlinir?

Kəsilməz faiz, əhali artımı, radioaktiv parçalanma, soyuma: dəyişmə sürəti miqdarın özünə mütənasib olan hər yerdə
$e^{kt}$ funksiyası çıxır.

## Başqa düstur

$$e = 1 + \frac{1}{1!} + \frac{1}{2!} + \frac{1}{3!} + \ldots$$

Cəmi $10$ həd $e$-ni $7$ onluq rəqəm dəqiqliyi ilə verir.

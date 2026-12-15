---
title: "İki nöqtə arasındakı məsafə"
description: "Koordinat şəbəkəsində Pifaqor teoremi"
tags: [həndəsə]
order: 27
---

Koordinat müstəvisində iki nöqtə verilib: $A(1;\,1)$ və $B(5;\,4)$. Onların arasındakı məsafəni xətkeşsiz necə
tapaq?

## Düzbucaqlı üçbucaq

$A$-dan üfüqi, $B$-dən şaquli xətt çəkək. Düzbucaqlı üçbucaq alınır:

- üfüqi katet: $5 - 1 = 4$ (absislərin fərqi);
- şaquli katet: $4 - 1 = 3$ (ordinatların fərqi);
- hipotenuz isə axtardığımız məsafədir.

Pifaqor teoremi ilə:

$$d^2 = 4^2 + 3^2 = 25 \;\Rightarrow\; d = 5$$

::manim{scene="PythagorasOnGrid"}

## Ümumi düstur

$A(x_1;\,y_1)$ və $B(x_2;\,y_2)$ üçün:

$$d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$$

Fərqlər kvadrata yüksəldildiyi üçün nöqtələrin sırası və mənfi işarələr nəticəyə təsir etmir.

**Nümunə:** $(-2;\,3)$ və $(4;\,-5)$: $d = \sqrt{6^2 + 8^2} = \sqrt{100} = 10$.

## Parçanın ortası

Elə həmin iki nöqtənin **ortası** koordinatların ədədi ortasıdır:
$M\left(\frac{x_1 + x_2}{2};\,\frac{y_1 + y_2}{2}\right)$.

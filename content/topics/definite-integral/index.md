---
title: "Müəyyən inteqral"
description: "Riman düzbucaqlıları getdikcə nazikləşir"
tags: [analiz]
order: 14
---

Əyri altındakı sahəni necə hesablamaq olar? Düzbucaqlının sahəsini bilirik, ona görə sahəni **nazik
düzbucaqlılara** bölək.

## Riman cəmi

$[a;\,b]$ parçasını eni $\Delta x = \frac{b - a}{n}$ olan $n$ hissəyə bölək. Hər hissədə hündürlüyü $f(x_i)$ olan
düzbucaqlı quraq və sahələri toplayaq:

$$S_n = \sum_{i=1}^{n} f(x_i)\,\Delta x$$

::manim{scene="RiemannRectangles"}

Videoda $f(x) = \frac14 x^2 + \frac12$ üçün $[0;\,3]$ parçasında düzbucaqlılar nazikləşir: $n = 3$-də cəm $2{,}75$,
$n = 150$-də $3{,}728$ olur və $3{,}75$-ə yaxınlaşır. Bu limit **müəyyən inteqraldır**:

$$\int_a^b f(x)\,dx = \lim_{n\to\infty} \sum_{i=1}^{n} f(x_i)\,\Delta x$$

$\int$ işarəsi uzadılmış $S$ hərfidir (lat. *summa*), $dx$ isə sonsuz nazik düzbucaqlının enidir.

## Xassələr

- $\int_a^b \big(f + g\big)\,dx = \int_a^b f\,dx + \int_a^b g\,dx$, $\int_a^b c\,f\,dx = c\int_a^b f\,dx$.
- $\int_a^b f\,dx + \int_b^c f\,dx = \int_a^c f\,dx$.
- $x$ oxunun altında qalan hissə mənfi işarə ilə sayılır.

## Mənası

Sahədən başqa, inteqral "kiçik hissələrin cəmi" olan hər şeyi hesablayır: sürətdən keçilən yolu, gücdən görülən
işi, sıxlıqdan kütləni. Praktik hesablama üçün Nyuton–Leybnis düsturu var.

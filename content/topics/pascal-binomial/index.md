---
title: "Paskal üçbucağı və Nyuton binomu"
description: "Hər ədəd yuxarıdakı iki ədədin cəmidir"
tags: [diskret riyaziyyat]
order: 5
---

**Paskal üçbucağı** belə qurulur: kənarlarda $1$, içəridə hər ədəd yuxarısındakı iki ədədin cəmidir.

::manim{scene="PathsAndCoefficients"}

$n$-ci sətrin $k$-cı ədədi (hər ikisi $0$-dan sayılır) $C_n^k$-dır. Məsələn, $4$-cü sətir: $1,\ 4,\ 6,\ 4,\ 1$.

## Yollar

Ədəd həm də zirvədən ona aparan yolların sayıdır: hər addımda sola və ya sağa enirik. $4$-cü sətrin ortasına çatmaq
üçün $4$ addımdan $2$-si sağa olmalıdır: $C_4^2 = 6$ yol. Toplama qaydası da buradan çıxır: ədədə yalnız yuxarıdakı iki
qonşudan gəlmək olar.

## Nyuton binomu

$(a + b)^n$-i açanda əmsallar üçbucağın $n$-ci sətridir:

$$(a + b)^4 = a^4 + 4a^3b + 6a^2b^2 + 4ab^3 + b^4$$

Səbəb: $(a+b)(a+b)(a+b)(a+b)$ hasilində $a^2b^2$ almaq üçün $4$ mötərizədən $2$-sindən $b$ seçilməlidir: $C_4^2 = 6$
yol. Ümumi düstur:

$$(a + b)^n = \sum_{k=0}^{n} C_n^k\, a^{n-k} b^k$$

## Maraqlı xassələr

- Sətrin cəmi $2^n$-dir: $1 + 4 + 6 + 4 + 1 = 16$ ($a = b = 1$ qoyun).
- Üçbucaq simmetrikdir: $C_n^k = C_n^{n-k}$.
- $(1{,}01)^{10} \approx 1 + 10 \cdot 0{,}01 + 45 \cdot 0{,}0001 = 1{,}1045$.

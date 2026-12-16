---
title: "Kombinasiyalar"
description: "Seçimdə sıra nəzərə alınmır: qruplar birləşir"
tags: [diskret riyaziyyat]
order: 4
---

$n$ obyektdən $k$-sını **sırası nəzərə alınmadan** neçə cür seçmək olar? Məsələn, $4$ nəfərdən $2$ nəfərlik komanda.
Belə seçim **kombinasiya** (birləşmə) adlanır.

## Sıralı seçimdən sırasıza

Əvvəlcə sıra ilə seçək: birinci üçün $4$, ikinci üçün $3$ variant, cəmi $4 \cdot 3 = 12$ sıralı cüt. Amma
"mavi–yaşıl" ilə "yaşıl–mavi" eyni komandadır. Hər komanda $2! = 2$ dəfə sayılıb, ona görə bölürük:

$$C_4^2 = \frac{4 \cdot 3}{2!} = 6$$

::manim{scene="GroupsMerge"}

## Ümumi düstur

$$C_n^k = \frac{n!}{k!\,(n-k)!}$$

Burada $n!$ bütün düzülüşlər, $k!$ seçilənlərin öz aralarında, $(n-k)!$ isə seçilməyənlərin öz aralarında
yerdəyişmələridir.

## Xassələr

- $C_n^k = C_n^{n-k}$: $k$ nəfəri seçmək qalan $n - k$ nəfəri seçmək deməkdir.
- $C_n^0 = C_n^n = 1$.
- $C_n^k = C_{n-1}^{k-1} + C_{n-1}^k$: Paskal üçbucağının qaydası.

## Nümunələr

- "$6$-dan $49$" lotereyası: $C_{49}^6 = 13\,983\,816$ variant.
- $10$ nəfər bir-biri ilə əl sıxır: $C_{10}^2 = 45$ əl sıxma.

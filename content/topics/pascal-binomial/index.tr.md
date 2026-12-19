---
title: "Pascal üçgeni ve binom açılımı"
description: "Her sayı üstündeki iki sayının toplamıdır"
tags: [ayrık matematik]
order: 5
---

**Pascal üçgeni** şöyle kurulur: kenarlarda $1$, içeride her sayı üstündeki iki sayının toplamıdır.

::manim{scene="PathsAndCoefficients"}

$n$. satırın $k$. sayısı (ikisi de $0$'dan sayılır) $C(n, k)$'dir. Örneğin $4$. satır: $1,\ 4,\ 6,\ 4,\ 1$. Videoda bu
sayı $C_4^2$ biçiminde yazılmıştır.

## Yollar

Sayı aynı zamanda tepeden ona giden yolların sayısıdır: her adımda sola ya da sağa ineriz. $4$. satırın ortasına varmak
için $4$ adımdan $2$'si sağa olmalıdır: $C(4, 2) = 6$ yol. Toplama kuralı da buradan çıkar: bir sayıya yalnızca üstteki
iki komşudan gelinebilir.

## Binom açılımı

$(a + b)^n$ açıldığında katsayılar üçgenin $n$. satırıdır:

$$(a + b)^4 = a^4 + 4a^3b + 6a^2b^2 + 4ab^3 + b^4$$

Nedeni: $(a+b)(a+b)(a+b)(a+b)$ çarpımında $a^2b^2$ elde etmek için $4$ parantezin $2$'sinden $b$ seçilmelidir:
$C(4, 2) = 6$ yol. Genel formül:

$$(a + b)^n = \sum_{k=0}^{n} \binom{n}{k}\, a^{n-k} b^k$$

## İlginç özellikler

- Bir satırın toplamı $2^n$'dir: $1 + 4 + 6 + 4 + 1 = 16$ ($a = b = 1$ koyun).
- Üçgen simetriktir: $C(n, k) = C(n, n-k)$.
- $(1{,}01)^{10} \approx 1 + 10 \cdot 0{,}01 + 45 \cdot 0{,}0001 = 1{,}1045$.

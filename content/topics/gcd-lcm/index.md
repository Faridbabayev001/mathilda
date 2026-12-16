---
title: "ƏBOB və ƏKOB"
description: "Görüşən ritmlər; kvadratlarla örtülən düzbucaqlı"
tags: [ədədlər nəzəriyyəsi]
order: 4
---

- **ƏBOB** (ən böyük ortaq bölən): iki ədədin hər ikisini bölən ən böyük ədəd. Qısa yazılış: $(a, b)$.
- **ƏKOB** (ən kiçik ortaq bölünən): iki ədədin hər ikisinə bölünən ən kiçik müsbət ədəd. Qısa yazılış: $[a, b]$.

## ƏKOB: ritmlərin görüşü

Bir zəng hər $12$ dəqiqədən, digəri hər $18$ dəqiqədən bir çalır. Hər ikisi $0$-da çaldısa, yenidən nə vaxt birlikdə
çalacaqlar? $12$-nin misilləri: $12, 24, \mathbf{36}, \ldots$; $18$-in misilləri: $18, \mathbf{36}, \ldots$ İlk ortaq
misil $[12, 18] = 36$-dır.

::manim{scene="RhythmsAndSquares"}

## ƏBOB: kvadratlarla örtmək

$12 \times 18$ ölçülü düzbucaqlını eyni kvadratlarla boşluqsuz örtmək istəyirik. Kvadratın tərəfi həm $12$-ni, həm də
$18$-i bölməlidir: $1, 2, 3, 6$ olar. Ən böyüyü $(12, 18) = 6$-dır: altı kvadrat kifayət edir.

## Sadə vuruqlarla

$12 = 2^2 \cdot 3$, $18 = 2 \cdot 3^2$:

- ƏBOB: ortaq vuruqların **kiçik** dərəcələri: $2 \cdot 3 = 6$;
- ƏKOB: bütün vuruqların **böyük** dərəcələri: $2^2 \cdot 3^2 = 36$.

## Əlaqə

$$(a, b) \cdot [a, b] = a \cdot b, \qquad 6 \cdot 36 = 12 \cdot 18 = 216$$

ƏBOB-u bilsək, ƏKOB-u bir bölmə ilə tapırıq. ƏBOB-u isə böyük ədədlər üçün belə tez Evklid alqoritmi verir.

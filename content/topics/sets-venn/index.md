---
title: "Çoxluqlar və Venn diaqramları"
description: "Birləşmə, kəsişmə və fərq"
tags: [diskret riyaziyyat]
order: 1
---

**Çoxluq** obyektlərin (elementlərin) toplusudur: $A = \{2, 4, 6, 8, 10\}$. Elementin sırası və təkrarı əhəmiyyət
daşımır. "$x$ $A$-ya daxildir" belə yazılır: $x \in A$. Elementi olmayan çoxluq **boş çoxluqdur**: $\varnothing$.

## Venn diaqramı

Çoxluqları dairələrlə, baxılan bütün elementləri (universal çoxluq $U$) isə düzbucaqlı ilə göstərmək rahatdır.

Videoda $U = \{1, 2, \ldots, 10\}$, $A$ cüt ədədlər, $B$ isə $3$-ə bölünən ədədlərdir.

::manim{scene="VennRegions"}

## Əməllər

- **Birləşmə** $A \cup B$: ən azı birinə daxil olan elementlər: $\{2, 3, 4, 6, 8, 9, 10\}$.
- **Kəsişmə** $A \cap B$: hər ikisinə daxil olanlar: $\{6\}$.
- **Fərq** $A \setminus B$: $A$-da olub $B$-də olmayanlar: $\{2, 4, 8, 10\}$.
- **Tamamlayıcı** $\bar A$: $U$-da olub $A$-da olmayanlar: $\{1, 3, 5, 7, 9\}$.

## Elementləri saymaq

Birləşmədə kəsişmə iki dəfə sayılır, ona görə bir dəfə çıxılır:

$$|A \cup B| = |A| + |B| - |A \cap B| = 5 + 3 - 1 = 7$$

**Nümunə.** Sinifdə $18$ şagird futbol, $12$ şagird şahmat sevir, $5$ şagird hər ikisini. Ən azı birini sevənlər
$18 + 12 - 5 = 25$ nəfərdir.

## Altçoxluq

$A$-nın hər elementi $B$-yə də daxildirsə, $A$ $B$-nin **altçoxluğudur**: $A \subseteq B$. $n$ elementli çoxluğun
$2^n$ altçoxluğu var: hər element ya götürülür, ya götürülmür.

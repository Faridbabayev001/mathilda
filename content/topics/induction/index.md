---
title: "Riyazi induksiya"
description: "Yıxılan domino daşları"
tags: [diskret riyaziyyat]
order: 6
---

Bir iddianı **bütün** natural ədədlər üçün necə sübut etmək olar? Onları bir-bir yoxlamaq mümkün deyil. Bunun üçün
**riyazi induksiya** üsulu var.

## İki addım

1. **Baza**: iddia $n = 1$ üçün doğrudur, $P(1)$.
2. **Keçid**: iddia hansısa $k$ üçün doğrudursa, $k + 1$ üçün də doğrudur, $P(k) \Rightarrow P(k+1)$.

Onda iddia bütün $n$ üçün doğrudur.

::manim{scene="FallingDominoes"}

Domino daşlarını təsəvvür edin. Birinci daş yıxılır (baza), hər yıxılan daş özündən sonrakını yıxır (keçid). Deməli,
hamısı yıxılır, nə qədər uzun sıra olsa da.

## Nümunə

$$1 + 2 + \ldots + n = \frac{n(n+1)}{2}$$

- **Baza**: $n = 1$: $1 = \frac{1 \cdot 2}{2}$. Doğrudur.
- **Keçid**: tutaq ki, $1 + \ldots + k = \frac{k(k+1)}{2}$. Hər iki tərəfə $k + 1$ əlavə edək:

$$1 + \ldots + k + (k+1) = \frac{k(k+1)}{2} + (k + 1) = \frac{(k+1)(k+2)}{2}$$

Bu isə düsturun $n = k + 1$ üçün yazılışıdır. Sübut bitdi.

## Diqqət

Hər iki addım vacibdir. Bazasız "keçid" heç nə vermir: $n = n + 1$ iddiası üçün keçid düzgündür, amma iddia heç bir
$n$ üçün doğru deyil. Birinci daş yıxılmasa, heç biri yıxılmır.

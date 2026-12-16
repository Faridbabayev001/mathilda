---
title: "Evklid alqoritmi"
description: "Düzbucaqlıdan ən böyük kvadratları kəsmək"
tags: [ədədlər nəzəriyyəsi]
order: 5
---

Böyük ədədlərin ƏBOB-unu sadə vuruqlara ayırmadan tapmaq üçün $2300$ il əvvəl Evklidin təsvir etdiyi üsul var.

## Əsas fikir

$a = bq + r$ olarsa, $a$ və $b$-ni bölən hər ədəd $r = a - bq$-ni də bölür. Ona görə:

$$(a, b) = (b, r)$$

Böyük ədədi kiçiyə bölüb qalığı götürürük və qalıq $0$ olana qədər təkrarlayırıq. Sonuncu sıfırdan fərqli qalıq ƏBOB-dur.

## Həndəsi mənası

$46 \times 18$ ölçülü düzbucaqlıdan mümkün qədər böyük kvadratları kəsək. Hər addımda qalan düzbucaqlı ilə eyni işi
görürük.

::manim{scene="CutSquares"}

$$\begin{aligned} 46 &= 2 \cdot 18 + 10 \\ 18 &= 1 \cdot 10 + 8 \\ 10 &= 1 \cdot 8 + 2 \\ 8 &= 4 \cdot 2 + 0 \end{aligned}$$

Sonuncu kvadratlar düzbucaqlını tam doldurur: onların tərəfi $2$-dir. Bu kvadrat bütün əvvəlki kvadratları da boşluqsuz
örtür, ona görə həm $46$-nı, həm $18$-i bölür: $(46, 18) = 2$.

## Niyə sürətlidir?

Hər iki addımda ədədlər ən azı iki dəfə kiçilir. Yüzrəqəmli ədədlər üçün də bir neçə yüz addım kifayətdir, sadə
vuruqlara ayırma isə belə ədədlər üçün praktiki olaraq mümkün deyil. İnternetdə şifrələmə də bu alqoritmdən istifadə
edir.

## Nümunə

$(252, 198)$: $252 = 1 \cdot 198 + 54$, $198 = 3 \cdot 54 + 36$, $54 = 1 \cdot 36 + 18$, $36 = 2 \cdot 18$. Cavab: $18$.

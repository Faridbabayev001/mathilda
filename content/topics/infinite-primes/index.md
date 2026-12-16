---
title: "Sadə ədədlərin sonsuzluğu"
description: "Evklidin sübutu addım-addım"
tags: [ədədlər nəzəriyyəsi]
order: 6
---

Sadə ədədlər böyüdükcə seyrəkləşir. Bəlkə nə vaxtsa tamamilə bitirlər? Evklid $2300$ il əvvəl sübut etdi ki, **yox**.

## Sübut

Tutaq ki, sadə ədədlər sonludur və hamısı siyahıdadır: $p_1, p_2, \ldots, p_k$. Hamısını vurub $1$ əlavə edək:

$$N = p_1 \cdot p_2 \cdot \ldots \cdot p_k + 1$$

$N$-i siyahıdakı istənilən sadə ədədə bölsək, qalıq $1$ olur. Deməli, $N$ siyahıdakı heç bir ədədə bölünmür. Amma
$N > 1$-in ən azı bir sadə böləni var. O bölən siyahıda yoxdur: **ziddiyyət**. Deməli, siyahı heç vaxt tam ola bilməz.

::manim{scene="EuclidProof"}

## Videoda

- $\{2, 3, 5, 7\}$: $N = 211$. Onu $2, 3, 5, 7$-yə böləndə qalıq $1$ qalır. $211$ özü sadədir, siyahıda isə yoxdur.
- $\{2, 3, 5, 7, 11, 13\}$: $N = 30031 = 59 \cdot 509$. Bu dəfə $N$ sadə deyil, amma onun sadə bölənləri $59$ və $509$
  yenidir.

Diqqət: $N$ həmişə sadə olmur. Sübut yalnız onu deyir ki, onun sadə bölənləri siyahıdan kənardadır.

## Sadə ədədlər nə qədər seyrəkdir?

$N$-dən kiçik sadə ədədlərin sayı təxminən $\dfrac{N}{\ln N}$-dir. Məsələn, $1000$-ə qədər $168$ sadə ədəd var,
$\frac{1000}{\ln 1000} \approx 145$. Seyrəkləşirlər, amma heç vaxt bitmirlər.

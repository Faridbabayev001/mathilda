---
title: "Sadə ədədlər"
description: "Eratosfen ələyi"
tags: [ədədlər nəzəriyyəsi]
order: 2
---

Yalnız iki böləni olan natural ədəd ($1$ və özü) **sadə ədəd** adlanır: $2, 3, 5, 7, 11, 13, \ldots$ İkidən çox böləni
olan ədəd **mürəkkəbdir**: $12 = 2 \cdot 6 = 3 \cdot 4$. $1$ nə sadə, nə də mürəkkəbdir.

Sadə ədədlər bütün natural ədədlərin "kərpicləridir": hər ədəd onların hasilidir.

## Eratosfen ələyi

$2$-dən $100$-ə qədər sadə ədədləri tapmaq üçün qədim yunan alimi Eratosfenin üsulu:

1. $2$ sadədir. Onun bütün misillərini ($4, 6, 8, \ldots$) silirik.
2. Silinməmiş növbəti ədəd $3$-dür, o da sadədir. Onun misillərini silirik.
3. Sonra $5$, sonra $7$.

::manim{scene="Sieve"}

$11$-ə çatanda dayanmaq olar: $11^2 = 121 > 100$. $100$-dən kiçik mürəkkəb ədədin $\sqrt{100} = 10$-dan böyük olmayan
sadə böləni mütləq var, ona görə o artıq silinib. Qalan $25$ ədəd sadədir.

## Ədəd sadədirmi?

$n$-in sadə olduğunu yoxlamaq üçün onu $\sqrt n$-dən kiçik sadə ədədlərə bölmək kifayətdir. $97$: $\sqrt{97} < 10$,
$97$ $2, 3, 5, 7$-yə bölünmür, deməli sadədir.

## Maraqlı faktlar

- $2$ yeganə cüt sadə ədəddir.
- Sadə ədədlər sonsuz çoxdur (Evklid).
- **Əkiz sadə ədədlər**: fərqi $2$ olanlar ($11$ və $13$, $17$ və $19$). Onların sonsuz çox olub-olmadığı hələ də
  məlum deyil.

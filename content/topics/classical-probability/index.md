---
title: "Klassik ehtimal"
description: "İki zərin 6×6 cədvəli"
tags: [ehtimal]
order: 5
---

Təcrübənin bütün nəticələri **eyni dərəcədə mümkündürsə**, ehtimalı saymaqla tapmaq olar:

$$P(A) = \frac{m}{n} = \frac{\text{əlverişli nəticələrin sayı}}{\text{bütün nəticələrin sayı}}$$

## İki zər

İki zər atılır. Hər zərdə $6$ nəticə var, cüt halında $6 \cdot 6 = 36$. Onları $6 \times 6$ cədvəl kimi düzmək rahatdır:
sətir birinci zər, sütun ikinci zərdir, xanada isə xalların cəmi yazılıb.

::manim{scene="TwoDiceGrid"}

- Cəmin $7$ olması: $(1;6), (2;5), (3;4), (4;3), (5;2), (6;1)$, yəni $6$ xana. $P = \frac{6}{36} = \frac16$.
- Cəmin $10$ olması: $(4;6), (5;5), (6;4)$, cəmi $3$ xana. $P = \frac{3}{36} = \frac{1}{12}$.

$7$ ən çox ehtimal olunan cəmdir: cədvəlin ən uzun diaqonalı ondadır. $2$ və $12$ isə ən az ehtimal olunanlardır,
hər biri $\frac{1}{36}$.

## Diqqət: nəticələr bərabər olmalıdır

"Cəm ya $2$-dir, ya da $2$ deyil, deməli ehtimal $\frac12$-dir" mülahizəsi səhvdir: bu iki nəticə eyni dərəcədə mümkün
deyil. Düzgün sayma üçün həmişə bərabər ehtimallı nəticələrə qədər bölmək lazımdır. Burada $(1;2)$ və $(2;1)$ fərqli
nəticələrdir.

## Daha bir nümunə

Torbada $3$ qırmızı və $5$ göy kürəcik var. Təsadüfi götürülən kürəciyin qırmızı olması ehtimalı $\frac{3}{8}$-dir.

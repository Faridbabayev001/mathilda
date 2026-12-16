---
title: "Normal paylanma"
description: "Galton lövhəsi zəng əyrisini doldurur"
tags: [ehtimal]
order: 9
---

Boy, imtahan balları, ölçmə xətaları: bir çox kəmiyyətin histoqramı eyni formaya malikdir: ortada hündür, kənarlara
doğru simmetrik enən **zəng**. Bu, **normal paylanmadır**.

## Galton lövhəsi

Kürəcik mismarlar arasından düşür və hər mismarda təsadüfən sola və ya sağa gedir. $10$ sıradan sonra o, sağa getdiyi
addımların sayına uyğun qutuya düşür.

::manim{scene="GaltonBoard"}

Kənar qutulara çatmaq üçün kürəcik hər dəfə eyni tərəfə getməlidir: bu az ehtimallıdır. Orta qutulara isə çox yol
aparır. Videoda $600$ kürəcik qutulara belə paylanır: $0,\ 8,\ 24,\ 70,\ 115,\ 138,\ 133,\ 81,\ 26,\ 5,\ 0$. Histoqram
zəng əyrisinə çox yaxındır.

## Niyə hər yerdədir?

**Mərkəzi limit teoremi**: çoxlu kiçik, asılı olmayan təsirlərin cəmi təxminən normal paylanır. Boy da çoxlu gen və
şəraitin cəmidir, ölçmə xətası da çoxlu kiçik səhvlərin cəmidir.

## Əyri

$$f(x) = \frac{1}{\sigma\sqrt{2\pi}}\, e^{-\frac{(x - \mu)^2}{2\sigma^2}}$$

İki parametr kifayətdir: $\mu$ (orta qiymət, zəngin mərkəzi) və $\sigma$ (standart kənarlaşma, zəngin eni). Əyri altındakı
ümumi sahə $1$-dir.

## 68–95–99,7 qaydası

- qiymətlərin təxminən $68\%$-i $\mu \pm \sigma$ aralığındadır;
- $95\%$-i $\mu \pm 2\sigma$ aralığındadır;
- $99{,}7\%$-i $\mu \pm 3\sigma$ aralığındadır.

**Nümunə.** Boy $\mu = 170$ sm, $\sigma = 7$ sm ilə paylanırsa, insanların təxminən $95\%$-inin boyu $156$ ilə $184$ sm
arasındadır.

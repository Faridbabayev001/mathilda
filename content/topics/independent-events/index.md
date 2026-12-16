---
title: "Asılı olmayan hadisələr"
description: "Ağac diaqramı; ehtimallar vurulur"
tags: [ehtimal]
order: 6
---

Hadisələrdən birinin baş verməsi digərinin ehtimalını dəyişmirsə, onlar **asılı deyil**. Məsələn, pulun nəticəsi zərin
nəticəsinə təsir etmir.

## Vurma qaydası

Asılı olmayan hadisələrin hər ikisinin baş verməsi ehtimalı ehtimalların hasilidir:

$$P(A \cap B) = P(A) \cdot P(B)$$

## Ağac diaqramı

Əvvəlcə pul atılır ($A$: gerb, $P = \frac12$), sonra zər ($B$: $6$ düşməsi, $P = \frac16$). Ağacın hər budağında
ehtimal yazılır. Bir yolun sonundakı ehtimal yol boyu ehtimalların **hasilidir**.

::manim{scene="TreeDiagram"}

- Gerb və $6$: $\frac12 \cdot \frac16 = \frac{1}{12}$.
- Gerb və $6$ deyil: $\frac12 \cdot \frac56 = \frac{5}{12}$.

Bütün yolların ehtimallarının cəmi $1$-dir: nəsə mütləq baş verir.

## "Ən azı bir dəfə"

Belə suallarda əks hadisədən istifadə etmək rahatdır. Zər $4$ dəfə atılır, ən azı bir dəfə $6$ düşməsi ehtimalı:

$$1 - \left(\frac56\right)^4 \approx 1 - 0{,}48 = 0{,}52$$

## Asılı hadisələr

Torbadan kürəcikləri **geri qaytarmadan** götürsək, ikinci götürmə birincidən asılıdır. Onda ikinci budaqda ehtimallar
dəyişir və şərti ehtimal lazım olur.

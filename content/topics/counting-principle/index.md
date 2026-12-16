---
title: "Hasil qaydası"
description: "Seçimlər ağacı budaqlanır"
tags: [diskret riyaziyyat]
order: 2
---

Seçim bir neçə addımdan ibarətdirsə və birinci addımda $n_1$, ikincidə $n_2$ variant varsa, bütün variantların sayı
**hasildir**:

$$n_1 \cdot n_2 \cdot \ldots \cdot n_k$$

## Ağac

Əvvəlcə $3$ rəngdən birini, sonra $2$ fiqurdan (kvadrat və ya üçbucaq) birini seçirik. Hər rəngdən $2$ budaq çıxır:

::manim{scene="ChoiceTree"}

$$3 \cdot 2 = 6$$

Ağacın hər yarpağı bir nəticədir. Budaqlar həmişə eyni sayda olduğu üçün yarpaqları tək-tək saymağa ehtiyac yoxdur:
vurmaq kifayətdir.

## Nümunələr

- $3$ köynək, $2$ şalvar və $4$ cüt ayaqqabı: $3 \cdot 2 \cdot 4 = 24$ geyim variantı.
- $4$ rəqəmli PIN kod: hər mövqedə $10$ rəqəm, $10^4 = 10\,000$ variant.
- Avtomobil nömrəsi "$12$-$AB$-$345$": $10^2 \cdot 26^2 \cdot 10^3$ variant (latın əlifbasında $26$ hərf varsa).

## Toplama qaydası

Seçim **ya** birinci qrupdan, **ya** ikincidən edilirsə (eyni vaxtda yox), variantlar **toplanır**. Kafedə $5$ şorba
**və ya** $3$ salat seçmək olar: $5 + 3 = 8$ variant. "Və" vurma, "və ya" toplama deməkdir.

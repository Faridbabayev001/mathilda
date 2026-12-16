---
title: "Məntiq"
description: "Doğruluq cədvəlləri"
tags: [diskret riyaziyyat]
order: 7
---

Riyazi məntiqdə **mülahizə** ya doğru ($1$), ya da yalan ($0$) olan cümlədir. "$7$ sadə ədəddir" doğrudur,
"$2 > 5$" yalandır. Mülahizələr bağlayıcılarla birləşdirilir və mürəkkəb mülahizənin doğruluğu **doğruluq cədvəli**
ilə müəyyən olunur.

::manim{scene="TruthTables"}

## Əsas əməllər

- **İnkar** $\lnot A$ ("$A$ deyil"): $A$ doğrudursa yalan, yalandırsa doğrudur.
- **Konyunksiya** $A \land B$ ("$A$ və $B$"): yalnız hər ikisi doğru olanda doğrudur.
- **Dizyunksiya** $A \lor B$ ("$A$ və ya $B$"): ən azı biri doğru olanda doğrudur.
- **İmplikasiya** $A \Rightarrow B$ ("$A$-dırsa, $B$-dir"): yalnız $A$ doğru, $B$ yalan olanda yalandır.

İmplikasiyanın son iki sətri təəccüblü görünə bilər: $A$ yalandırsa, $A \Rightarrow B$ doğru sayılır. "Yağış yağsa,
çətir götürəcəm" vədi yağış yağmayan gün pozulmur.

## De Morqan qanunları

$$\lnot(A \land B) \equiv \lnot A \lor \lnot B, \qquad \lnot(A \lor B) \equiv \lnot A \land \lnot B$$

"Həm isti, həm günəşli deyil" = "ya isti deyil, ya günəşli deyil". Bunu cədvəldə sətir-sətir yoxlamaq olar.

## Harada lazımdır?

- Sübutlarda: $A \Rightarrow B$ ilə $\lnot B \Rightarrow \lnot A$ eynigüclüdür (əksini fərz etmə üsulu buna əsaslanır).
- Kompüterlərdə: prosessor milyardlarla "və", "və ya", "deyil" qapısından ibarətdir.
- Proqramlaşdırmada: `if` şərtləri məhz belə ifadələrdir.

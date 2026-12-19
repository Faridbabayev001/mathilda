---
title: "Kümeler ve Venn şemaları"
description: "Birleşim, kesişim ve fark"
tags: [ayrık matematik]
order: 1
---

**Küme**, nesnelerin (elemanların) bir topluluğudur: $A = \{2, 4, 6, 8, 10\}$. Elemanların sırası ve tekrarı önemli
değildir. "$x$, $A$'nın elemanıdır" şöyle yazılır: $x \in A$. Hiç elemanı olmayan kümeye **boş küme** denir: $\varnothing$.

## Venn şeması

Kümeleri dairelerle, ele alınan bütün elemanları (evrensel küme $U$) ise bir dikdörtgenle göstermek kolaydır.

Videoda $U = \{1, 2, \ldots, 10\}$, $A$ çift sayılar, $B$ ise $3$'e bölünen sayılardır.

::manim{scene="VennRegions"}

## İşlemler

- **Birleşim** $A \cup B$: en az birine ait olan elemanlar: $\{2, 3, 4, 6, 8, 9, 10\}$.
- **Kesişim** $A \cap B$: ikisine de ait olanlar: $\{6\}$.
- **Fark** $A \setminus B$: $A$'da olup $B$'de olmayanlar: $\{2, 4, 8, 10\}$.
- **Tümleyen** $\bar A$: $U$'da olup $A$'da olmayanlar: $\{1, 3, 5, 7, 9\}$.

## Elemanları saymak

Birleşimde kesişim iki kez sayılır, bu yüzden bir kez çıkarılır:

$$|A \cup B| = |A| + |B| - |A \cap B| = 5 + 3 - 1 = 7$$

**Örnek.** Sınıfta $18$ öğrenci futbolu, $12$ öğrenci satrancı seviyor, $5$ öğrenci ikisini de. En az birini sevenler
$18 + 12 - 5 = 25$ kişidir.

## Alt küme

$A$'nın her elemanı $B$'ye de aitse $A$, $B$'nin bir **alt kümesidir**: $A \subseteq B$. $n$ elemanlı bir kümenin $2^n$
alt kümesi vardır: her eleman ya alınır ya alınmaz.

---
title: "Matris çevirmə kimi"
description: "Bütün tor əyilir"
tags: [xətti cəbr]
order: 6
---

$2 \times 2$ ölçülü **matris** dörd ədəddən ibarət cədvəldir. Onu müstəvini dəyişən **çevirmə** kimi başa düşmək olar.

## Sütunlar = $\vec i$ və $\vec j$ hara gedir

$$\begin{pmatrix} 2 & 1 \\ 0 & 1 \end{pmatrix}$$

matrisinin birinci sütunu $(2;\,0)$ $\vec i$-nin, ikinci sütunu $(1;\,1)$ isə $\vec j$-nin yeni yeridir. Qalan hər şey
bunlardan çıxır: bütün koordinat toru $\vec i$ və $\vec j$-nin ardınca hərəkət edir.

::manim{scene="GridWarps"}

Videoda tor əyilir, amma:

- düz xətlər düz qalır;
- paralel xətlər paralel qalır;
- koordinat başlanğıcı yerində qalır.

Belə çevirmələr **xətti** adlanır.

## Matrisin vektora vurulması

$(x;\,y) = x\vec i + y\vec j$ olduğundan, onun yeni yeri $x \cdot (\text{1-ci sütun}) + y \cdot (\text{2-ci sütun})$-dur:

$$\begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} ax + by \\ cx + dy \end{pmatrix}$$

Videoda $(1;\,1)$ vektoru $(3;\,1)$-ə keçir.

## Tanış çevirmələr

- $90^\circ$ dönmə: $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ (videonun sonunda).
- $k$ dəfə böyütmə: $\begin{pmatrix} k & 0 \\ 0 & k \end{pmatrix}$.
- $x$ oxuna görə əks etdirmə: $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$.

İki çevirməni ardıcıl tətbiq etmək matrisləri **vurmaq** deməkdir.

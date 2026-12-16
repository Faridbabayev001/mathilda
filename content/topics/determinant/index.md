---
title: "Determinant"
description: "Çevirmə sahəni neçə dəfə dəyişir"
tags: [xətti cəbr]
order: 7
---

Xətti çevirmə vahid kvadratı (tərəfləri $\vec i$ və $\vec j$) paraleloqrama çevirir. Bu paraleloqramın sahəsi matrisin
**determinantıdır**. Çevirmə bütün fiqurların sahəsini eyni dəfə dəyişdiyi üçün determinant "sahə əmsalıdır".

$$\det\begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc$$

::manim{scene="AreaScales"}

## Videoda

- $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$: $\det = 2 \cdot 2 - 1 \cdot 1 = 3$. Sahəsi $1$ olan kvadrat sahəsi $3$ olan
  paraleloqrama çevrilir.
- $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$: $\det = -1$. Sahə dəyişmir, amma $\vec i$ və $\vec j$ yerlərini
  dəyişir: müstəvi "tərsinə çevrilir".

## İşarənin mənası

- $\det > 0$: istiqamət (oriyentasiya) saxlanılır.
- $\det < 0$: müstəvi güzgüdə əks olunmuş kimi çevrilir.
- $\det = 0$: müstəvi düz xəttə və ya nöqtəyə sıxılır, sahə sıfır olur. Belə çevirmənin tərsi yoxdur.

## Xassələr

- $\det(AB) = \det A \cdot \det B$: iki çevirmənin sahə əmsalları vurulur.
- Sütunları kollinear olan matrisin determinantı sıfırdır.

**Nümunə.** $\det\begin{pmatrix} 3 & 6 \\ 1 & 2 \end{pmatrix} = 6 - 6 = 0$: ikinci sütun birincinin iki mislidir.

## Tənliklər sistemi

$\begin{cases} ax + by = e \\ cx + dy = f \end{cases}$ sisteminin yeganə həlli yalnız $ad - bc \ne 0$ olduqda var.

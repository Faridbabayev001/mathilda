---
title: "Determinant"
description: "Dönüşüm alanı kaç katına çıkarır"
tags: [lineer cebir]
order: 7
---

Doğrusal bir dönüşüm birim kareyi (kenarları $\vec i$ ve $\vec j$) bir paralelkenara çevirir. Bu paralelkenarın alanı
matrisin **determinantıdır**. Dönüşüm bütün şekillerin alanını aynı oranda değiştirdiği için determinant bir "alan
katsayısıdır".

$$\det\begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc$$

::manim{scene="AreaScales"}

## Videoda

- $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$: $\det = 2 \cdot 2 - 1 \cdot 1 = 3$. Alanı $1$ olan kare, alanı $3$ olan
  bir paralelkenara dönüşür.
- $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$: $\det = -1$. Alan değişmez, ama $\vec i$ ile $\vec j$ yer değiştirir:
  düzlem "ters döner".

## İşaretin anlamı

- $\det > 0$: yön (yönelim) korunur.
- $\det < 0$: düzlem aynada yansımış gibi ters döner.
- $\det = 0$: düzlem bir doğruya ya da bir noktaya sıkışır, alan sıfır olur. Böyle bir dönüşümün tersi yoktur.

## Özellikler

- $\det(AB) = \det A \cdot \det B$: iki dönüşümün alan katsayıları çarpılır.
- Sütunları doğrusal olan matrisin determinantı sıfırdır.

**Örnek.** $\det\begin{pmatrix} 3 & 6 \\ 1 & 2 \end{pmatrix} = 6 - 6 = 0$: ikinci sütun birincinin iki katıdır.

## Denklem sistemleri

$\begin{cases} ax + by = e \\ cx + dy = f \end{cases}$ sisteminin tek çözümü yalnızca $ad - bc \ne 0$ olduğunda vardır.

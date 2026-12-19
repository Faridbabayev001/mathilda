---
title: "Dönüşüm olarak matris"
description: "Bütün ızgara bükülür"
tags: [lineer cebir]
order: 6
---

$2 \times 2$ boyutlu bir **matris**, dört sayıdan oluşan bir tablodur. Onu düzlemi değiştiren bir **dönüşüm** olarak
anlayabiliriz.

## Sütunlar = $\vec i$ ve $\vec j$ nereye gider

$$\begin{pmatrix} 2 & 1 \\ 0 & 1 \end{pmatrix}$$

matrisinin birinci sütunu $(2;\,0)$, $\vec i$'nin; ikinci sütunu $(1;\,1)$ ise $\vec j$'nin yeni yeridir. Geri kalan her
şey bunlardan çıkar: bütün koordinat ızgarası $\vec i$ ve $\vec j$'nin ardından hareket eder.

::manim{scene="GridWarps"}

Videoda ızgara bükülür, ama:

- doğrular doğru kalır;
- paralel doğrular paralel kalır;
- başlangıç noktası yerinde kalır.

Bu tür dönüşümlere **doğrusal (lineer)** dönüşüm denir.

## Matrisin vektörle çarpımı

$(x;\,y) = x\vec i + y\vec j$ olduğundan yeni yeri $x \cdot (\text{1. sütun}) + y \cdot (\text{2. sütun})$'dur:

$$\begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} ax + by \\ cx + dy \end{pmatrix}$$

Videoda $(1;\,1)$ vektörü $(3;\,1)$'e gider.

## Tanıdık dönüşümler

- $90^\circ$ dönme: $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ (videonun sonunda).
- $k$ kat büyütme: $\begin{pmatrix} k & 0 \\ 0 & k \end{pmatrix}$.
- $x$ eksenine göre yansıma: $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$.

İki dönüşümü art arda uygulamak, matrisleri **çarpmak** demektir.

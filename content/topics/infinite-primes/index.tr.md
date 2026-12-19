---
title: "Asal sayıların sonsuzluğu"
description: "Öklid'in ispatı adım adım"
tags: [sayılar teorisi]
order: 6
---

Asal sayılar büyüdükçe seyrekleşir. Belki bir gün tamamen biterler? Öklid $2300$ yıl önce bunun **olmadığını** ispatladı.

## İspat

Asal sayıların sonlu olduğunu ve hepsinin bir listede bulunduğunu varsayalım: $p_1, p_2, \ldots, p_k$. Hepsini çarpıp
$1$ ekleyelim:

$$N = p_1 \cdot p_2 \cdot \ldots \cdot p_k + 1$$

$N$'yi listedeki herhangi bir asal sayıya bölersek kalan $1$ olur. Demek ki $N$ listedeki hiçbir sayıya bölünmez. Ama
$N > 1$'in en az bir asal böleni vardır. O bölen listede yoktur: **çelişki**. Demek ki liste hiçbir zaman tam olamaz.

::manim{scene="EuclidProof"}

## Videoda

- $\{2, 3, 5, 7\}$: $N = 211$. Onu $2, 3, 5, 7$'ye bölünce kalan $1$'dir. $211$'in kendisi asaldır, listede ise yoktur.
- $\{2, 3, 5, 7, 11, 13\}$: $N = 30031 = 59 \cdot 509$. Bu sefer $N$ asal değildir, ama asal bölenleri $59$ ve $509$
  yenidir.

Dikkat: $N$ her zaman asal olmaz. İspat yalnızca onun asal bölenlerinin listenin dışında olduğunu söyler.

## Asal sayılar ne kadar seyrek?

$N$'den küçük asal sayıların sayısı yaklaşık $\dfrac{N}{\ln N}$'dir. Örneğin $1000$'e kadar $168$ asal sayı vardır,
$\frac{1000}{\ln 1000} \approx 145$. Seyrekleşirler, ama hiçbir zaman bitmezler.

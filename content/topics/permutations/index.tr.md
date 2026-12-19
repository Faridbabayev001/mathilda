---
title: "Permütasyonlar"
description: "Renkli bilyelerin n! sıralanışı"
tags: [ayrık matematik]
order: 3
---

$n$ farklı nesne bir sıraya kaç farklı biçimde dizilebilir? Her böyle diziliş bir **permütasyondur**.

## Hesaplama

Birinci yere $n$ nesneden birini koyabiliriz, ikinci yere kalan $n - 1$ nesneden birini vb. Çarpma ilkesine göre:

$$P_n = n \cdot (n-1) \cdot \ldots \cdot 2 \cdot 1 = n!$$

$n!$ "$n$ faktöriyel" diye okunur. Anlaşmaya göre $0! = 1$.

::manim{scene="OrderingBalls"}

Videoda $3$ bilye üç yere dizilir: $3 \cdot 2 \cdot 1 = 6$ seçenek. Dördüncü bilye bu $6$ sıranın her birinde $4$ yere
konabilir: $4! = 4 \cdot 3! = 24$.

## Faktöriyel çok hızlı büyür

| $n$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $10$ |
|---|---|---|---|---|---|---|---|
| $n!$ | $1$ | $2$ | $6$ | $24$ | $120$ | $720$ | $3\,628\,800$ |

Bir iskambil destesinin ($52$ kart) diziliş sayısı $52! \approx 8 \cdot 10^{67}$'dir. İyi karıştırılmış bir destenin tam
bu dizilişi büyük olasılıkla tarihte hiç tekrarlanmamıştır.

## Örnekler

- $5$ kitap bir rafa $5! = 120$ farklı biçimde dizilebilir.
- $8$ koşucu için ilk üç sıranın dizilişi: $8 \cdot 7 \cdot 6 = 336$ seçenek. Bu, $n$'nin $k$'lı permütasyonudur:
  $P(n, k) = \frac{n!}{(n-k)!}$.

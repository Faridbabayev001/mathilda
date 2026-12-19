---
title: "Asal sayılar"
description: "Eratosthenes kalburu"
tags: [sayılar teorisi]
order: 2
---

Yalnızca iki böleni olan ($1$ ve kendisi) doğal sayıya **asal sayı** denir: $2, 3, 5, 7, 11, 13, \ldots$ İkiden fazla
böleni olan sayı **bileşiktir**: $12 = 2 \cdot 6 = 3 \cdot 4$. $1$ ne asal ne de bileşiktir.

Asal sayılar bütün doğal sayıların "tuğlalarıdır": her sayı onların çarpımıdır.

## Eratosthenes kalburu

$2$'den $100$'e kadar asal sayıları bulmak için eski Yunan bilgini Eratosthenes'in yöntemi:

1. $2$ asaldır. Bütün katlarını ($4, 6, 8, \ldots$) sileriz.
2. Silinmemiş bir sonraki sayı $3$'tür, o da asaldır. Katlarını sileriz.
3. Sonra $5$, sonra $7$.

::manim{scene="Sieve"}

$11$'e gelince durabiliriz: $11^2 = 121 > 100$. $100$'den küçük bir bileşik sayının $\sqrt{100} = 10$'dan büyük olmayan
bir asal böleni mutlaka vardır, bu yüzden zaten silinmiştir. Kalan $25$ sayı asaldır.

## Sayı asal mı?

$n$'nin asal olduğunu kontrol etmek için onu $\sqrt n$'den küçük asal sayılara bölmek yeterlidir. $97$: $\sqrt{97} < 10$,
$97$; $2, 3, 5, 7$'ye bölünmez, demek ki asaldır.

## İlginç gerçekler

- $2$ tek çift asal sayıdır.
- Asal sayılar sonsuz çoktur (Öklid).
- **İkiz asallar**: farkı $2$ olanlar ($11$ ve $13$, $17$ ve $19$). Sonsuz sayıda olup olmadıkları hâlâ bilinmiyor.

---
title: "Kombinasyonlar"
description: "Seçimde sıra önemli değil: gruplar birleşir"
tags: [ayrık matematik]
order: 4
---

$n$ nesneden $k$ tanesi **sırası önemsenmeden** kaç farklı biçimde seçilebilir? Örneğin $4$ kişiden $2$ kişilik bir
takım. Böyle bir seçime **kombinasyon** denir.

## Sıralı seçimden sırasıza

Önce sırayla seçelim: birinci için $4$, ikinci için $3$ seçenek, toplam $4 \cdot 3 = 12$ sıralı çift. Ama "mavi–yeşil"
ile "yeşil–mavi" aynı takımdır. Her takım $2! = 2$ kez sayıldı, bu yüzden böleriz:

$$C(4, 2) = \frac{4 \cdot 3}{2!} = 6$$

::manim{scene="GroupsMerge"}

Videoda aynı sayı $C_4^2$ biçiminde yazılmıştır; bu, $C(4, 2)$ ve $\binom{4}{2}$ ile aynı anlama gelir.

## Genel formül

$$C(n, k) = \binom{n}{k} = \frac{n!}{k!\,(n-k)!}$$

Burada $n!$ bütün dizilişler, $k!$ seçilenlerin kendi aralarındaki, $(n-k)!$ ise seçilmeyenlerin kendi aralarındaki
permütasyonlardır.

## Özellikler

- $C(n, k) = C(n, n-k)$: $k$ kişiyi seçmek, kalan $n - k$ kişiyi seçmek demektir.
- $C(n, 0) = C(n, n) = 1$.
- $C(n, k) = C(n-1, k-1) + C(n-1, k)$: Pascal üçgeninin kuralı.

## Örnekler

- "$49$'dan $6$" piyangosu: $C(49, 6) = 13\,983\,816$ seçenek.
- $10$ kişi birbiriyle tokalaşıyor: $C(10, 2) = 45$ tokalaşma.

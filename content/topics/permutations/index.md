---
title: "Yerdəyişmələr"
description: "Rəngli kürəciklərin n! düzülüşü"
tags: [diskret riyaziyyat]
order: 3
---

$n$ müxtəlif obyekti bir sıraya neçə cür düzmək olar? Hər belə düzülüş **yerdəyişmə** adlanır.

## Hesablama

Birinci yerə $n$ obyektdən birini qoya bilərik, ikinci yerə qalan $n - 1$-dən birini və s. Hasil qaydasına görə:

$$P_n = n \cdot (n-1) \cdot \ldots \cdot 2 \cdot 1 = n!$$

$n!$ "en faktorial" oxunur. Razılaşmaya görə $0! = 1$.

::manim{scene="OrderingBalls"}

Videoda $3$ kürəcik üç yerə düzülür: $3 \cdot 2 \cdot 1 = 6$ variant. Dördüncü kürəcik bu $6$ sıranın hər birində $4$
yerə qoyula bilər: $4! = 4 \cdot 3! = 24$.

## Faktorial çox sürətlə böyüyür

| $n$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $10$ |
|---|---|---|---|---|---|---|---|
| $n!$ | $1$ | $2$ | $6$ | $24$ | $120$ | $720$ | $3\,628\,800$ |

Kart dəstinin ($52$ kart) düzülüşlərinin sayı $52! \approx 8 \cdot 10^{67}$-dir. Yaxşı qarışdırılmış dəstin dəqiq bu
düzülüşü, demək olar ki, tarixdə heç vaxt təkrarlanmayıb.

## Nümunələr

- $5$ kitabı rəfə $5! = 120$ cür düzmək olar.
- $8$ qaçışçı üçün ilk üç yeri tutanların sırası: $8 \cdot 7 \cdot 6 = 336$ variant. Bu, **yerləşdirmədir**:
  $A_n^k = \frac{n!}{(n-k)!}$.

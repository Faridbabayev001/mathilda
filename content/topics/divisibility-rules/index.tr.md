---
title: "Bölünebilme kuralları"
description: "Rakamlar toplamı 3 ve 9 için neden işe yarar"
tags: [sayılar teorisi]
order: 1
---

Büyük bir sayının bölünüp bölünmediğini bölme yapmadan anlayabiliriz. Bazı kurallar basittir:

- **2 ile**: son rakam çifttir.
- **5 ile**: son rakam $0$ ya da $5$'tir.
- **10 ile**: son rakam $0$'dır.
- **4 ile**: son iki rakamın oluşturduğu sayı $4$'e bölünür ($316$: $16$ bölünür).

## 3 ve 9 ile bölünebilme

Bir sayı ancak **rakamları toplamı** $3$'e (ya da $9$'a) bölünüyorsa $3$'e (ya da $9$'a) bölünür.

Neden? $372$'yi alalım:

$$372 = 3 \cdot 100 + 7 \cdot 10 + 2 = 3 \cdot (99 + 1) + 7 \cdot (9 + 1) + 2 = (3 \cdot 99 + 7 \cdot 9) + (3 + 7 + 2)$$

::manim{scene="DigitSum"}

Her yüzlük $99 + 1$, her onluk $9 + 1$'dir. $99$ ve $9$ kısımları her zaman $9$'a (dolayısıyla $3$'e de) bölünür. Videoda
artan "birler" bir yerde toplanır: sayıları rakamlar toplamıdır, $3 + 7 + 2 = 12$. Bölünebilme yalnızca bu toplama
bağlıdır:

- $12$, $3$'e bölünür, demek ki $372$ de bölünür: $372 = 3 \cdot 124$.
- $12$, $9$'a bölünmez, demek ki $372$ de bölünmez.

## 11 ile bölünebilme

$10 = 11 - 1$ olduğu için rakamlar sırayla **toplanıp çıkarılır**: $918\,082$ için $2 - 8 + 0 - 8 + 1 - 9 = -22$, bu
$11$'e bölünür, demek ki sayı da bölünür.

## 6 ile bölünebilme

Bir sayı hem $2$'ye hem $3$'e bölünüyorsa $6$'ya da bölünür: $372$ çifttir ve $3$'e bölünür, demek ki
$372 = 6 \cdot 62$.

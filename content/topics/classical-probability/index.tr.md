---
title: "Klasik olasılık"
description: "İki zarın 6×6 tablosu"
tags: [olasılık]
order: 5
---

Bir deneyin bütün sonuçları **eşit olasılıklıysa** olasılık sayarak bulunabilir:

$$P(A) = \frac{m}{n} = \frac{\text{istenen sonuçların sayısı}}{\text{bütün sonuçların sayısı}}$$

## İki zar

İki zar atılıyor. Her zarda $6$ sonuç vardır, ikisi birlikte $6 \cdot 6 = 36$. Bunları $6 \times 6$'lık bir tablo olarak
dizmek kolaydır: satır birinci zar, sütun ikinci zardır, hücreye ise gelen sayıların toplamı yazılır.

::manim{scene="TwoDiceGrid"}

- Toplamın $7$ olması: $(1;6), (2;5), (3;4), (4;3), (5;2), (6;1)$, yani $6$ hücre. $P = \frac{6}{36} = \frac16$.
- Toplamın $10$ olması: $(4;6), (5;5), (6;4)$, toplam $3$ hücre. $P = \frac{3}{36} = \frac{1}{12}$.

$7$ en olası toplamdır: tablonun en uzun köşegeni ona aittir. $2$ ve $12$ ise en az olası olanlardır, her biri
$\frac{1}{36}$.

## Dikkat: sonuçlar eşit olasılıklı olmalı

"Toplam ya $2$'dir ya da $2$ değildir, demek ki olasılık $\frac12$'dir" akıl yürütmesi yanlıştır: bu iki sonuç eşit
olasılıklı değildir. Doğru saymak için her zaman eşit olasılıklı sonuçlara kadar bölmek gerekir. Burada $(1;2)$ ve
$(2;1)$ farklı sonuçlardır.

## Bir örnek daha

Bir torbada $3$ kırmızı ve $5$ mavi bilye var. Rastgele çekilen bilyenin kırmızı olma olasılığı $\frac{3}{8}$'dir.

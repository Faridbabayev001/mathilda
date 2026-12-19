---
title: "Çarpım tablosundaki düzenler"
description: "Tablonun yarısını bilmek yeterlidir"
tags: [aritmetik]
order: 4
---

Çarpım tablosunda bir satır ile bir sütunun kesiştiği hücreye onların çarpımı yazılır. Örneğin $3$. satır ile
$4$. sütunun kesişiminde $12$ durur. Tablonun yapısını görürsek ezberlemek kolaylaşır.

## Köşegen: kareler

Sol üst köşeden sağ alt köşeye uzanan köşegen boyunca sayıyı kendisiyle çarparız: $1, 4, 9, 16, \dots, 81$.
Bunlar **karelerdir**: $n \cdot n = n^2$.

## İki yarı aynıdır

$3 \cdot 4$ ile $4 \cdot 3$ tabloda iki farklı hücrededir, ama ikisinde de $12$ yazar. Bu her çift için doğrudur,
çünkü $a \cdot b = b \cdot a$. Bu yüzden tablo köşegene göre **simetriktir**: üst yarıyı köşegen boyunca katlarsak
alt yarının üstüne düşer.

::manim{scene="TableSymmetry"}

Sonuç: $81$ hücreli tabloda aslında yalnızca $45$ farklı çarpımı öğrenmek gerekir (köşegendeki $9$ ve yarılardan
birindeki $36$).

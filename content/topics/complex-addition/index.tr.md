---
title: "Karmaşık sayılarda toplama"
description: "Okları uç uca eklemek"
tags: [karmaşık sayılar]
order: 3
---

Karmaşık sayılar kısım kısım toplanır: gerçel kısımlar ayrı, sanal kısımlar ayrı.

$$(a + bi) + (c + di) = (a + c) + (b + d)i$$

Örneğin $(1 + 2i) + (3 + i) = 4 + 3i$.

## Düzlemde

Her karmaşık sayıyı başlangıç noktasından çıkan bir ok olarak çizelim. Toplamak için ikinci oku birincinin ucuna
taşırız; toplam, başlangıçtan son uca giden oktur. Bu, vektör toplamasıyla aynıdır: karmaşık sayılar düzlemde vektörler
gibi toplanır.

::manim{scene="HeadToTail"}

Okları hangi sırayla eklersek ekleyelim aynı noktaya varırız: iki yol birlikte bir **paralelkenar** oluşturur ve toplam
onun köşegenidir. Demek ki $z_1 + z_2 = z_2 + z_1$.

## Çıkarma

Çıkarma da kısım kısım yapılır:

$$(5 + 2i) - (1 + 3i) = 4 - i$$

$z_1 - z_2$ sayısı, $z_2$ noktasından $z_1$ noktasına giden oktur. Bu yüzden iki nokta arasındaki uzaklık
$|z_1 - z_2|$'ye eşittir. Örneğin $1 + 2i$ ile $4 + 6i$ arasındaki uzaklık $|3 + 4i| = 5$'tir.

## Üçgen eşitsizliği

Oklar uç uca eklenince bir üçgen oluşur ve üçgenin bir kenarı diğer ikisinin toplamından uzun olamaz:

$$|z_1 + z_2| \le |z_1| + |z_2|$$

Eşitlik yalnızca oklar aynı yöne baktığında olur.

## Gerçel sayıyla çarpma

Bir karmaşık sayıyı gerçel bir $k$ sayısıyla çarptığımızda iki kısım da $k$ katına çıkar: $2(3 + i) = 6 + 2i$. Ok aynı
doğru üzerinde kalır, yalnızca uzar ya da kısalır ($k < 0$ ise yönü de ters döner).

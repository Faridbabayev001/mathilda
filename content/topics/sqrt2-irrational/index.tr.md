---
title: "√2 irrasyoneldir"
description: "Birim karenin köşegeni"
tags: [sayılar teorisi]
order: 7
---

Kenarı $1$ olan karenin köşegeni Pisagor teoremine göre $\sqrt{1^2 + 1^2} = \sqrt2 \approx 1{,}414$'tür. Bu sayı, sayı
doğrusunda gerçek bir noktadır: köşegeni doğrunun üzerine çevirmek yeterlidir.

::manim{scene="Diagonal"}

Ama $\sqrt2$'yi **hiçbir kesirle** tam olarak yazmak mümkün değildir. Bu tür sayılara **irrasyonel** denir.

## İspat (olmayana ergi)

$\sqrt2 = \frac{p}{q}$ olsun ve kesir sadeleşmez olsun, yani $p$ ile $q$'nun ortak böleni olmasın.

1. Karesini alalım: $p^2 = 2q^2$. Demek ki $p^2$ çifttir, o zaman $p$ de çifttir: $p = 2k$.
2. Yerine koyalım: $4k^2 = 2q^2$, yani $q^2 = 2k^2$. Demek ki $q$ de çifttir.
3. $p$ ve $q$'nun ikisi de $2$'ye bölünür. Bu ise kesrin sadeleşmez olmasıyla **çelişir**.

Demek ki varsayım yanlıştır: $\sqrt2 \notin \mathbb{Q}$.

## Tarih

Anlatılana göre bu keşif Pisagorcuları sarsmıştı: onlar her şeyin tam sayıların oranıyla ifade edildiğine
inanıyorlardı. Karenin kenarı ile köşegeni için ortak bir ölçü birimi yoktur.

## Diğer irrasyonel sayılar

Aynı yöntemle $\sqrt3$, $\sqrt5$ ve genel olarak tam kare olmayan bir sayının kökünün irrasyonel olduğu ispatlanır.
$\pi$ ve $e$ de irrasyoneldir, ama bunların ispatı daha zordur.

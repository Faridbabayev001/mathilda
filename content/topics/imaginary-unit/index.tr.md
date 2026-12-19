---
title: "Sanal birim"
description: "Karesi −1 olan sayı"
tags: [karmaşık sayılar]
order: 1
---

Hiçbir gerçel sayının karesi negatif değildir: $3^2 = 9$, $(-3)^2 = 9$, $0^2 = 0$. Bu yüzden $x^2 + 1 = 0$ denkleminin
gerçel kökü yoktur. Matematikçiler yeni bir sayı tanımladılar: **sanal birim** $i$.

$$i^2 = -1$$

## Dönme olarak çarpma

Sayı doğrusunda $-1$ ile çarpmak doğruyu $180^\circ$ döndürür: $1$, $-1$'e gider, bir kez daha çarparsak geri döner. Peki
**iki kez** çarpmanın $-1$ ile çarpmakla aynı olduğu bir sayı var mı? Bu, yarım dönüşün yarısı, yani $90^\circ$'lik bir
dönmedir. Böyle bir dönme bizi sayı doğrusundan çıkarır: $1$, yukarı bakan eksene geçer. O nokta $i$'dir.

::manim{scene="QuarterTurns"}

## $i$'nin kuvvetleri

Her çarpma bir $90^\circ$ dönme daha demektir ve dört dönmeden sonra başa döneriz:

$$i^1 = i, \quad i^2 = -1, \quad i^3 = -i, \quad i^4 = 1, \quad i^5 = i, \ \dots$$

Bu yüzden $i^n$ için yalnızca $n$'nin $4$'e bölümünden kalana bakmak yeterlidir. Örneğin $2026 = 4 \cdot 506 + 2$,
demek ki $i^{2026} = i^2 = -1$.

## Negatif sayıların karekökü

$i$ ile negatif sayıların karekökü alınabilir: $\sqrt{-9} = 3i$, çünkü $(3i)^2 = 9i^2 = -9$. $x^2 + 4 = 0$ denkleminin
kökleri $x = \pm 2i$'dir.

Diskriminantı negatif olan ikinci dereceden denklemin de kökleri bulunur:

$$x^2 - 2x + 5 = 0, \qquad D = 4 - 20 = -16, \qquad x = \frac{2 \pm 4i}{2} = 1 \pm 2i$$

$a + bi$ biçimindeki sayılara ($a$ ve $b$ gerçel) **karmaşık sayılar** denir. $a$ **gerçel kısım**, $b$ ise **sanal
kısımdır**.

## Tarihten

XVI. yüzyılda Cardano ve Bombelli kübik denklemleri çözerken, cevap sıradan bir gerçel sayı çıksa bile negatif sayıların
kökleriyle hesap yapmak zorunda kaldılar. "Sanal" adı o zamandan kalmıştır. $i$ simgesini $1777$'de Euler getirdi.
Bugün karmaşık sayılar elektrik mühendisliğinde, sinyal işlemede ve kuantum fiziğinde her gün kullanılır.

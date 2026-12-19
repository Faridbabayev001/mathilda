---
title: "Birimin kökleri"
description: "Çember üzerinde düzgün bir çokgen"
tags: [karmaşık sayılar]
order: 7
---

$z^n = 1$ denkleminin gerçel sayılar arasında en fazla iki kökü vardır ($1$ ve $-1$). Karmaşık sayılar arasında ise tam
$n$ kökü vardır. Bunlara **birimin $n$. dereceden kökleri** denir.

## Kökler nerede?

$|z^n| = |z|^n = 1$ olduğundan bütün kökler birim çember üzerindedir. Kuvvet alınınca açı $n$ katına çıkar, bu yüzden
açının $n$ katı tam bir tur sayısı ($360^\circ$'nin katı) olmalıdır:

$$z_k = \cos\frac{360^\circ \cdot k}{n} + i\sin\frac{360^\circ \cdot k}{n}, \qquad k = 0, 1, \dots, n - 1$$

Kökler çemberi $n$ eş parçaya böler, yani bir **düzgün $n$-genin** köşeleridir. Köşelerden biri her zaman $1$'dir.

::manim{scene="RegularPolygons"}

## Örnekler

- $n = 2$: $1$ ve $-1$.
- $n = 3$: $1$ ve $-\dfrac{1}{2} \pm \dfrac{\sqrt{3}}{2}i$ (eşkenar üçgen).
- $n = 4$: $1$, $i$, $-1$, $-i$ (kare).

## Bir kök hepsini verir

$\omega = \cos\dfrac{360^\circ}{n} + i\sin\dfrac{360^\circ}{n}$ alalım. Onunla çarpmak düzlemi $\dfrac{360^\circ}{n}$
döndürür, bu yüzden diğer kökler onun kuvvetleridir: $1, \omega, \omega^2, \dots, \omega^{n-1}$. Videoda $n = 6$ için ok
her adımda $60^\circ$ döner ve altı adımdan sonra $\omega^6 = 1$ olur.

## Köklerin toplamı sıfırdır

$n \ge 2$ için:

$$1 + \omega + \omega^2 + \dots + \omega^{n-1} = 0$$

Nedeni simetridir: bütün köşeleri $\omega$ ile çarparsak çokgen kendi üstüne gelir, toplam ise $\omega$ ile çarpılır.
$\omega \ne 1$ olduğu için toplam ancak sıfır olabilir.

## Herhangi bir sayının kökleri

Aynı şekilde $z^n = w$ denkleminin de $n$ kökü vardır: yarıçapı $\sqrt[n]{|w|}$ olan çember üzerinde düzgün bir çokgen
oluştururlar. Örneğin $z^3 = 8$ denkleminin kökleri $2$ ve $-1 \pm i\sqrt{3}$'tür.

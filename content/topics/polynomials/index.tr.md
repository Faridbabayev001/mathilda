---
title: "Polinomlar"
description: "Derece arttıkça grafik daha çok döner"
tags: [cebir]
order: 7
---

**Polinom**, $x$'in kuvvetlerinin sayılarla çarpılıp toplanmasıdır:

$$a_n x^n + \dots + a_2 x^2 + a_1 x + a_0$$

$x$'in en büyük kuvveti $n$, polinomun **derecesidir**. Örneğin $3x^2 - x + 5$ ikinci dereceden, $x^3 - 2x$ üçüncü
dereceden bir polinomdur.

## Derece ve grafiğin biçimi

- $n = 1$: doğru, hiç dönmez.
- $n = 2$: parabol, bir kez döner.
- $n = 3$: iki kez dönebilir.
- $n = 4$: üç kez dönebilir.

::manim{scene="TurnsWithDegree"}

Genel kural: $n$. dereceden bir polinomun grafiği en çok $n - 1$ kez döner ve $x$ eksenini en çok $n$ noktada keser.
Bu kesişim noktaları polinomun **kökleridir**: orada değer sıfırdır.

## İşlemler

Polinomları toplarken aynı kuvvetli terimleri birleştiririz:

$$(2x^2 + 3x) + (x^2 - x + 4) = 3x^2 + 2x + 4$$

Çarparken ise her terimi her terimle çarparız ve dereceler toplanır: ikinci dereceden bir polinomun birinci dereceden
bir polinomla çarpımı üçüncü derecedendir.

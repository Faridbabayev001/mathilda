---
title: "Vieta formülleri"
description: "Köklerin toplamı ve çarpımı katsayılarla bağlantılıdır"
tags: [cebir]
order: 16
---

İkinci dereceden bir denklemin kökleri $x_1$ ve $x_2$ ise onu şöyle yazabiliriz:

$$(x - x_1)(x - x_2) = x^2 - (x_1 + x_2)\,x + x_1 x_2$$

Bunu $x^2 - px + q = 0$ ile karşılaştırırsak **Vieta formüllerini** elde ederiz:

$$x_1 + x_2 = p, \qquad x_1 \cdot x_2 = q$$

Yani köklerin **toplamı** $x$'in katsayısının ters işaretlisine, **çarpımı** ise sabit terime eşittir.

::manim{scene="RootsSumProduct"}

Videoda kökler eksen üzerinde hareket eder, parabol onları izleyerek değişir, toplam ve çarpım ise anında güncellenir.

## Genel durum

$ax^2 + bx + c = 0$ için:

$$x_1 + x_2 = -\frac{b}{a}, \qquad x_1 x_2 = \frac{c}{a}$$

## Ne işe yarar?

**Kökleri tahmin etmek.** $x^2 - 5x + 6 = 0$: toplamı $5$, çarpımı $6$ olan iki sayı $2$ ve $3$'tür.

**Köklerden denklem kurmak.** Kökleri $-1$ ve $4$ olan denklem: $x^2 - 3x - 4 = 0$, çünkü $-1 + 4 = 3$ ve
$(-1) \cdot 4 = -4$.

**İşaretleri bilmek.** Çarpım negatifse kökler zıt işaretlidir.

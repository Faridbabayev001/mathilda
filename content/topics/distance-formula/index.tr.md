---
title: "İki nokta arasındaki uzaklık"
description: "Koordinat ızgarasında Pisagor teoremi"
tags: [geometri]
order: 27
---

Koordinat düzleminde iki nokta verilmiş: $A(1;\,1)$ ve $B(5;\,4)$. Aralarındaki uzaklığı cetvel kullanmadan nasıl
buluruz?

## Dik üçgen

$A$'dan yatay, $B$'den dikey bir doğru çizelim. Bir dik üçgen oluşur:

- yatay dik kenar: $5 - 1 = 4$ (apsislerin farkı);
- dikey dik kenar: $4 - 1 = 3$ (ordinatların farkı);
- hipotenüs ise aradığımız uzaklıktır.

Pisagor teoremiyle:

$$d^2 = 4^2 + 3^2 = 25 \;\Rightarrow\; d = 5$$

::manim{scene="PythagorasOnGrid"}

## Genel formül

$A(x_1;\,y_1)$ ve $B(x_2;\,y_2)$ için:

$$d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$$

Farkların karesi alındığı için noktaların sırası ve eksi işaretleri sonucu etkilemez.

**Örnek:** $(-2;\,3)$ ve $(4;\,-5)$: $d = \sqrt{6^2 + 8^2} = \sqrt{100} = 10$.

## Doğru parçasının orta noktası

Aynı iki noktanın **orta noktası**, koordinatların aritmetik ortalamasıdır:
$M\left(\frac{x_1 + x_2}{2};\,\frac{y_1 + y_2}{2}\right)$.

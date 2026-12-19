---
title: "Çemberin denklemi"
description: "Sabit uzaklıkta hareket eden nokta bir çember çizer"
tags: [geometri]
order: 28
---

Çember, merkeze **aynı uzaklıktaki** noktalardır. Koordinatlarda bu cümleyi bir denkleme çevirebiliriz.

## Denklem

Merkez $(a;\,b)$, yarıçap $r$ olsun. $(x;\,y)$ noktasının merkeze uzaklığı [uzaklık formülüyle](../distance-formula/)
$\sqrt{(x - a)^2 + (y - b)^2}$'dir. Bu uzaklık $r$'ye eşit olmalıdır:

$$(x - a)^2 + (y - b)^2 = r^2$$

::manim{scene="FixedDistanceTrace"}

Videoda nokta, $(1;\,0)$ merkezinden her zaman $3$ birim uzakta kalarak hareket eder. Her an koordinatları
$(x - 1)^2 + y^2 = 9$ denklemini sağlar ve izi bir çember olur.

## Örnekler

- $x^2 + y^2 = 25$: merkez başlangıç noktasında, yarıçap $5$.
- $(x + 2)^2 + (y - 3)^2 = 4$: merkez $(-2;\,3)$, yarıçap $2$. Dikkat: parantezlerdeki işaretler ters okunur.

## Nokta nerede?

$(x - a)^2 + (y - b)^2$ ifadesini $r^2$ ile karşılaştırın:

- küçükse nokta çemberin **içindedir**;
- eşitse **üstündedir**;
- büyükse **dışındadır**.

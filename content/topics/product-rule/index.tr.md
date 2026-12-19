---
title: "Çarpımın türevi"
description: "Dikdörtgen iki ince şeritle büyür"
tags: [analiz]
order: 6
---

Çarpımın türevi türevlerin çarpımı **değildir**. Doğru kural şudur:

$$(f g)' = f' g + f g'$$

## Dikdörtgenle açıklama

Kenarları $f$ ve $g$ olan bir dikdörtgenin alanı $fg$'dir. $x$ biraz değişince kenarlar $df$ ve $dg$ kadar artar. Alana
iki ince şerit ve küçük bir köşe eklenir:

$$d(fg) = g\,df + f\,dg + df\,dg$$

::manim{scene="RectangleStrips"}

$df\,dg$ köşesi iki küçük sayının çarpımıdır, bu yüzden şeritlerle karşılaştırıldığında yok olacak kadar küçüktür.
$dx$'e bölüp $dx \to 0$ alırsak kural elde edilir.

## Örnekler

- $(x \sin x)' = \sin x + x \cos x$.
- $(x^2 e^x)' = 2x\,e^x + x^2 e^x = e^x(x^2 + 2x)$.

## Bölümün türevi

Çarpım kuralından bölüm için de bir formül çıkar:

$$\left(\frac{f}{g}\right)' = \frac{f' g - f g'}{g^2}$$

**Örnek.** $\left(\frac{x}{x+1}\right)' = \frac{(x + 1) - x}{(x+1)^2} = \frac{1}{(x+1)^2}$.

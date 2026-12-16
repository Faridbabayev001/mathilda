---
title: "Hasilin törəməsi"
description: "Düzbucaqlı iki nazik zolaqla böyüyür"
tags: [analiz]
order: 6
---

Hasilin törəməsi törəmələrin hasili **deyil**. Doğru qayda belədir:

$$(f g)' = f' g + f g'$$

## Düzbucaqlı ilə izah

Tərəfləri $f$ və $g$ olan düzbucaqlının sahəsi $fg$-dir. $x$ azca dəyişəndə tərəflər $df$ və $dg$ qədər artır.
Sahəyə iki nazik zolaq və kiçik bir künc əlavə olunur:

$$d(fg) = g\,df + f\,dg + df\,dg$$

::manim{scene="RectangleStrips"}

Künc $df\,dg$ iki kiçik ədədin hasilidir, ona görə zolaqlarla müqayisədə yox olacaq qədər kiçikdir. $dx$-ə bölsək
və $dx \to 0$ götürsək, qayda alınır.

## Nümunələr

- $(x \sin x)' = \sin x + x \cos x$.
- $(x^2 e^x)' = 2x\,e^x + x^2 e^x = e^x(x^2 + 2x)$.

## Nisbətin törəməsi

Hasil qaydasından nisbət üçün də düstur çıxır:

$$\left(\frac{f}{g}\right)' = \frac{f' g - f g'}{g^2}$$

**Nümunə.** $\left(\frac{x}{x+1}\right)' = \frac{(x + 1) - x}{(x+1)^2} = \frac{1}{(x+1)^2}$.

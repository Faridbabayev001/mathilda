---
title: "Türev kuralları"
description: "Büyüyen kareden (x²)′ = 2x"
tags: [analiz]
order: 5
---

Türevi her seferinde limitle hesaplamak zordur. Birkaç kural bunu kolaylaştırır.

## $(x^2)' = 2x$ neden?

Kenarı $x$ olan karenin alanı $x^2$'dir. Kenarı küçük bir $dx$ kadar artıralım. Alana üç parça eklenir: iki ince
şerit ($x \cdot dx$) ve küçük bir köşe karesi ($dx^2$):

$$d(x^2) = 2x\,dx + dx^2$$

::manim{scene="GrowingSquare"}

$dx$'e bölersek $2x + dx$ elde edilir. $dx \to 0$ iken köşe kaybolur ve $(x^2)' = 2x$ kalır. Küp için aynı fikir üç
ince levha verir: $(x^3)' = 3x^2$.

## Temel formüller

| Fonksiyon | Türev |
|---|---|
| $c$ (sabit) | $0$ |
| $x^n$ | $n\,x^{n-1}$ |
| $\sqrt{x}$ | $\frac{1}{2\sqrt{x}}$ |
| $\sin x$ | $\cos x$ |
| $\cos x$ | $-\sin x$ |
| $e^x$ | $e^x$ |
| $\ln x$ | $\frac{1}{x}$ |

## Hesaplama kuralları

$$(c\,f)' = c\,f', \qquad (f \pm g)' = f' \pm g'$$

**Örnek.** $(3x^4 - 5x^2 + 7)' = 12x^3 - 10x$.

Çarpımın, bölümün ve bileşke fonksiyonun türevi için ayrı kurallar vardır.

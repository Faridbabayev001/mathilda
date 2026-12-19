---
title: "Bükeylik ve ikinci türev"
description: "Teğet sola ya da sağa döner"
tags: [analiz]
order: 10
---

Birinci türev grafiğin yükselip alçaldığını söyler. **İkinci türev** $f''(x) = (f'(x))'$ ise grafiğin nasıl
**büküldüğünü** söyler.

## Teğet nasıl döner?

Grafik boyunca ilerleyip teğeti izleyelim:

- $f''(x) > 0$: teğetin eğimi artar, teğet saat yönünün **tersine** döner. Grafiğin çukurluğu yukarı doğrudur, bir
  "fincan" gibi: $\smile$.
- $f''(x) < 0$: eğim azalır, teğet saat **yönünde** döner. Grafiğin çukurluğu aşağı doğrudur, bir "şapka" gibi:
  $\frown$.

::manim{scene="TangentTurns"}

Videoda $f(x) = \frac13 x^3 - x$ için $f''(x) = 2x$. $x < 0$ iken çukurluk aşağı, $x > 0$ iken yukarı doğrudur.

## Dönüm noktası

Bükeyliğin yönünün değiştiği noktaya **dönüm (büküm) noktası** denir. Orada $f''(x) = 0$ olur ve $f''$ işaret değiştirir.
Videoda bu $x = 0$ noktasıdır.

## Ekstremum için ikinci türev testi

$f'(a) = 0$ ise:

- $f''(a) > 0$: grafik "fincan"dır, $a$ bir **minimum** noktasıdır;
- $f''(a) < 0$: grafik "şapka"dır, $a$ bir **maksimum** noktasıdır.

**Örnek.** $f(x) = \frac13 x^3 - x$: $f'(x) = x^2 - 1 = 0 \Rightarrow x = \pm 1$. $f''(1) = 2 > 0$ (minimum),
$f''(-1) = -2 < 0$ (maksimum).

## Fizikte

Yol $s(t)$'nin birinci türevi hız, ikinci türevi ise **ivmedir**: $a(t) = s''(t)$.

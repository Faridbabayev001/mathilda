---
title: "Türevin sezgisi"
description: "Kesen teğete dönüşür; eğim fonksiyonu"
tags: [analiz]
order: 4
---

Bir arabanın hız göstergesi **anlık hızı** gösterir. Ama hız "yol bölü zaman"dır, bir anda ise ne yol vardır ne de
zaman. Türev bu çelişkiyi çözer.

## Kesenden teğete

$y = f(x)$ grafiğinde iki nokta alalım: $P$ ($x$'te) ve $Q$ ($x + \Delta x$'te). Bunlardan geçen **kesenin** eğimi
ortalama değişim hızıdır:

$$\frac{\Delta y}{\Delta x} = \frac{f(x + \Delta x) - f(x)}{\Delta x}$$

Şimdi $Q$ noktasını $P$'ye yaklaştıralım ($\Delta x \to 0$). Kesen dönerek bir **teğete** dönüşür, eğimi ise
**türeve**:

$$f'(x) = \lim_{\Delta x \to 0} \frac{f(x + \Delta x) - f(x)}{\Delta x}$$

::manim{scene="SecantToTangent"}

Videoda $f(x) = \frac12 x^2$ için $x = 1$ noktasında $\Delta x$ küçüldükçe kesenin eğimi $1$'e yaklaşır: $f'(1) = 1$.
Sonra teğet grafik boyunca kayar ve eğimi aşağıda nokta nokta yazılır. Böyle elde edilen yeni fonksiyon $f'(x) = x$
türevdir.

## Türevin anlamı

- **Geometrik**: teğetin eğimi. $f' > 0$ iken grafik yükselir, $f' < 0$ iken alçalır.
- **Fiziksel**: anlık değişim hızı. Yol $s(t)$ ise hız $v(t) = s'(t)$'dir.

**Örnek.** Bir taş $s(t) = 5t^2$ metre düşüyor. $t = 2$ s anındaki hızı $s'(2) = 10 \cdot 2 = 20$ m/s'dir.

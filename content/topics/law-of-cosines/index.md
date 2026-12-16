---
title: "Kosinuslar teoremi"
description: "Pifaqor teoremi və düzəliş həddi"
tags: [triqonometriya]
order: 10
---

Üçbucağın iki tərəfi $a$, $b$ və onların arasındakı $\gamma$ bucağı məlumdursa, üçüncü tərəf belə tapılır:

$$c^2 = a^2 + b^2 - 2ab\cos\gamma$$

Bu, **Pifaqor teoreminin ümumiləşməsidir**. $\gamma = 90^\circ$ olduqda $\cos\gamma = 0$ və düstur
$c^2 = a^2 + b^2$ olur. $-2ab\cos\gamma$ həddi bucağın düz bucaqdan nə qədər fərqləndiyini nəzərə alan **düzəlişdir**.

::manim{scene="CorrectionTerm"}

Videoda $a = 3$, $b = 4$ tərəfləri $\gamma$ bucağı ətrafında "menteşə" kimi açılıb-yığılır:

- $\gamma = 90^\circ$: $c^2 = 25$, $c = 5$.
- $\gamma < 90^\circ$ (iti bucaq): $\cos\gamma > 0$, düzəliş mənfidir, $c$ qısalır. $\gamma = 60^\circ$ olduqda $c^2 = 13$.
- $\gamma > 90^\circ$ (kor bucaq): $\cos\gamma < 0$, düzəliş müsbətdir, $c$ uzanır. $\gamma = 120^\circ$ olduqda $c^2 = 37$.

## Sübut ideyası

$A$ təpəsindən $a$ tərəfinə hündürlük endirək. Hündürlük $b\sin\gamma$, onun oturacağı isə $C$-dən $b\cos\gamma$
məsafədədir. Kiçik düzbucaqlı üçbucaqda Pifaqor teoremi:

$$c^2 = (b\sin\gamma)^2 + (a - b\cos\gamma)^2 = a^2 + b^2 - 2ab\cos\gamma$$

## Bucağı tapmaq

Üç tərəf məlumdursa, düsturu bucağa görə həll edirik:

$$\cos\gamma = \frac{a^2 + b^2 - c^2}{2ab}$$

**Nümunə.** Tərəfləri $5$, $7$, $8$ olan üçbucaqda $7$ tərəfinin qarşısındakı bucaq:
$\cos\gamma = \frac{25 + 64 - 49}{2 \cdot 5 \cdot 8} = \frac12$, yəni $\gamma = 60^\circ$.

---
title: "Tangens funksiyası"
description: "Radiusun meyli, sonsuzluğa qaçan qollar və asimptotlar"
tags: [triqonometriya]
order: 5
---

$$\operatorname{tg} x = \frac{\sin x}{\cos x}$$

Tangensin də vahid çevrədə öz yeri var. Çevrəyə $(1;\,0)$ nöqtəsində şaquli toxunan, $x = 1$ düz xəttini çəkək.
Radiusu uzatsaq, o, toxunanı $\operatorname{tg} x$ hündürlüyündə kəsir. Bu ədəd həm də radiusun **meylidir**.

::manim{scene="SlopeAndAsymptotes"}

## Qrafik

- $x = 0$-da $\operatorname{tg} x = 0$. Bucaq böyüdükcə kəsişmə nöqtəsi yuxarı qalxır.
- $x \to \frac{\pi}{2}$ olduqda radius toxunana paralel olur və onu heç vaxt kəsmir: tangens sonsuz böyüyür.
  $x = \frac{\pi}{2}$ düz xətti **şaquli asimptotdur**, burada $\cos x = 0$ olduğu üçün tangens təyin olunmayıb.
- Mənfi bucaqlarda hər şey simmetrik təkrarlanır: tangens **təkdir**, $\operatorname{tg}(-x) = -\operatorname{tg} x$.

## Dövr

Radiusu $\pi$ qədər döndərsək, o, əks tərəfə baxır, amma eyni düz xətt üzərində qalır, yəni meyli dəyişmir.
Ona görə tangensin dövrü $2\pi$ yox, $\pi$-dir:

$$\operatorname{tg}(x + \pi) = \operatorname{tg} x$$

## Xassələr

- Təyin oblastı: $x \ne \frac{\pi}{2} + \pi k$; qiymətlər oblastı bütün ədədlərdir.
- Hər $\left(-\frac{\pi}{2} + \pi k;\ \frac{\pi}{2} + \pi k\right)$ intervalında artır.
- $\operatorname{tg}\frac{\pi}{4} = 1$: $45^\circ$-lik radius toxunanı $1$ hündürlüyündə kəsir.

Kotangens $\operatorname{ctg} x = \frac{\cos x}{\sin x}$ eyni qayda ilə qurulur, onun asimptotları $x = \pi k$ düz
xətləridir.

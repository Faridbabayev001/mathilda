---
title: "Ardıcıllığın limiti"
description: "Hədlər ε-zolağının içində toplanır"
tags: [analiz]
order: 1
---

**Ədədi ardıcıllıq** nömrələnmiş ədədlər siyahısıdır: $a_1, a_2, a_3, \ldots$ Məsələn,

$$a_n = 1 + \frac{(-1)^n}{n}: \qquad 0,\ 1{,}5,\ 0{,}67,\ 1{,}25,\ 0{,}8,\ \ldots$$

Hədlər $1$-in gah altında, gah üstündə olur, amma ona getdikcə yaxınlaşır. Deyirik ki, ardıcıllığın **limiti** $1$-dir:

$$\lim_{n\to\infty} a_n = 1$$

## "Yaxınlaşır" nə deməkdir?

İstənilən qədər dar zolaq götürək: $1 - \varepsilon$ ilə $1 + \varepsilon$ arası. Limit $1$-dirsə, **hansısa $N$
nömrəsindən başlayaraq** bütün hədlər bu zolağın içində qalır:

$$|a_n - 1| < \varepsilon \quad \text{bütün } n \ge N \text{ üçün}$$

::manim{scene="TermsPileUp"}

Videoda əvvəlcə $\varepsilon = 0{,}25$ götürülür: $N = 5$-dən sonra bütün nöqtələr zolaqdadır. Zolağı
$\varepsilon = 0{,}08$-ə qədər daraldanda $N$ böyüyür ($N = 13$), amma yenə tapılır. Zolaq nə qədər dar olsa da,
belə $N$ həmişə var: limitin tərifi budur.

## Nümunələr

- $\frac{1}{n} \to 0$, $\frac{n}{n+1} \to 1$, $\left(\frac12\right)^n \to 0$.
- $a_n = (-1)^n$ ardıcıllığının limiti yoxdur: hədlər $-1$ ilə $1$ arasında atılıb-düşür.
- $a_n = n^2$ sonsuzluğa gedir, sonlu limiti yoxdur.

## Qaydalar

Limitlər varsa, onları toplamaq, vurmaq və (məxrəc sıfır deyilsə) bölmək olar:
$\lim (a_n + b_n) = \lim a_n + \lim b_n$ və s. Məsələn,
$\lim \frac{3n + 1}{n} = \lim\left(3 + \frac1n\right) = 3$.

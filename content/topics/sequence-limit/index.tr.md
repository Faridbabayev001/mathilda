---
title: "Dizinin limiti"
description: "Terimler ε-şeridinin içinde toplanır"
tags: [analiz]
order: 1
---

**Sayı dizisi**, numaralandırılmış sayıların listesidir: $a_1, a_2, a_3, \ldots$ Örneğin

$$a_n = 1 + \frac{(-1)^n}{n}: \qquad 0,\ 1{,}5,\ 0{,}67,\ 1{,}25,\ 0{,}8,\ \ldots$$

Terimler bazen $1$'in altında, bazen üstünde olur, ama ona giderek yaklaşır. Dizinin **limitinin** $1$ olduğunu
söyleriz:

$$\lim_{n\to\infty} a_n = 1$$

## "Yaklaşır" ne demektir?

İstediğimiz kadar dar bir şerit alalım: $1 - \varepsilon$ ile $1 + \varepsilon$ arası. Limit $1$ ise **bir $N$
numarasından başlayarak** bütün terimler bu şeridin içinde kalır:

$$|a_n - 1| < \varepsilon \quad \text{her } n \ge N \text{ için}$$

::manim{scene="TermsPileUp"}

Videoda önce $\varepsilon = 0{,}25$ alınır: $N = 5$'ten sonra bütün noktalar şeritin içindedir. Şerit
$\varepsilon = 0{,}08$'e kadar daraltılınca $N$ büyür ($N = 13$), ama yine bulunur. Şerit ne kadar dar olursa olsun
böyle bir $N$ her zaman vardır: limitin tanımı budur.

## Örnekler

- $\frac{1}{n} \to 0$, $\frac{n}{n+1} \to 1$, $\left(\frac12\right)^n \to 0$.
- $a_n = (-1)^n$ dizisinin limiti yoktur: terimler $-1$ ile $1$ arasında gidip gelir.
- $a_n = n^2$ sonsuza gider, sonlu bir limiti yoktur.

## Kurallar

Limitler varsa onları toplayabilir, çarpabilir ve (payda sıfır değilse) bölebiliriz:
$\lim (a_n + b_n) = \lim a_n + \lim b_n$ vb. Örneğin $\lim \frac{3n + 1}{n} = \lim\left(3 + \frac1n\right) = 3$.

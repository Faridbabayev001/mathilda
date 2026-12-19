---
title: "Fonksiyonun limiti"
description: "x yaklaştıkça f(x) de yaklaşır"
tags: [analiz]
order: 2
---

$$f(x) = \frac{x^2 - 1}{x - 1}$$

fonksiyonu $x = 1$'de tanımsızdır: $\frac{0}{0}$ elde edilir. Ama $x$ $1$'e yaklaştıkça $f(x)$ neye yaklaşır?

::manim{scene="ApproachFromBothSides"}

Videoda $x$, $1$'e soldan ($0{,}9$; $0{,}99$; $0{,}999$) ve sağdan ($1{,}1$; $1{,}01$; $1{,}001$) yaklaşır. İki durumda
da $f(x)$ $2$'ye yaklaşır. Grafik $y = x + 1$ doğrusudur, yalnızca $(1;\,2)$ noktasında bir "delik" vardır. Demek ki:

$$\lim_{x \to 1} \frac{x^2 - 1}{x - 1} = 2$$

## Tanım

$x$, $a$'ya yeterince yakın olduğunda ($x \ne a$) $f(x)$ $L$'ye istediğimiz kadar yakın oluyorsa, $L$ sayısı $f$'nin
$a$ noktasındaki limitidir: $\lim_{x\to a} f(x) = L$.

Önemli nokta: limit $f(a)$'ya bağlı değildir. Fonksiyon $a$'da tanımsız olabilir, limit yine de var olabilir.

## Tek taraflı limitler

Soldan ve sağdan limitler ayrı yazılır: $\lim_{x\to a^-} f(x)$ ve $\lim_{x\to a^+} f(x)$. Limit yalnızca bunlar
**eşit** olduğunda vardır. Örneğin $\frac{|x|}{x}$ fonksiyonunun $0$'da soldan limiti $-1$, sağdan limiti $1$'dir,
yani limiti yoktur.

## Hesaplama yöntemleri

- Sadeleştirme: $\frac{x^2 - 1}{x - 1} = \frac{(x-1)(x+1)}{x-1} = x + 1 \to 2$.
- Ünlü limit: $\displaystyle\lim_{x\to 0} \frac{\sin x}{x} = 1$ (açı radyanla).

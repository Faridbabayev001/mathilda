---
title: "Funksiyanın limiti"
description: "x yaxınlaşdıqca f(x) də yaxınlaşır"
tags: [analiz]
order: 2
---

$$f(x) = \frac{x^2 - 1}{x - 1}$$

funksiyası $x = 1$-də təyin olunmayıb: $\frac{0}{0}$ alınır. Amma $x$ $1$-ə yaxınlaşdıqca $f(x)$ nəyə yaxınlaşır?

::manim{scene="ApproachFromBothSides"}

Videoda $x$ $1$-ə soldan ($0{,}9$; $0{,}99$; $0{,}999$) və sağdan ($1{,}1$; $1{,}01$; $1{,}001$) yaxınlaşır. Hər iki
halda $f(x)$ $2$-yə yaxınlaşır. Qrafik $y = x + 1$ düz xəttidir, sadəcə $(1;\,2)$ nöqtəsində "deşik" var. Deməli:

$$\lim_{x \to 1} \frac{x^2 - 1}{x - 1} = 2$$

## Tərif

$x$ $a$-ya kifayət qədər yaxın olduqda ($x \ne a$) $f(x)$ $L$-ə istənilən qədər yaxın olursa, $L$ ədədi $f$-in $a$
nöqtəsindəki limitidir: $\lim_{x\to a} f(x) = L$.

Vacib məqam: limit $f(a)$-dan asılı deyil. Funksiya $a$-da təyin olunmaya da bilər, limit yenə də ola bilər.

## Birtərəfli limitlər

Soldan və sağdan limitlər ayrıca yazılır: $\lim_{x\to a^-} f(x)$ və $\lim_{x\to a^+} f(x)$. Limit yalnız onlar
**bərabər** olduqda var. Məsələn, $\frac{|x|}{x}$ funksiyasının $0$-da soldan limiti $-1$, sağdan limiti $1$-dir,
yəni limiti yoxdur.

## Hesablama üsulları

- Sadələşdirmə: $\frac{x^2 - 1}{x - 1} = \frac{(x-1)(x+1)}{x-1} = x + 1 \to 2$.
- Məşhur limit: $\displaystyle\lim_{x\to 0} \frac{\sin x}{x} = 1$ (bucaq radianla).

---
title: "Dik üçgende sin, cos, tan"
description: "Üçgen büyür, kenarların oranı ise değişmez"
tags: [trigonometri]
order: 1
---

Dik üçgende bir dar açı $\alpha$ alalım. Kenarların adları bu açıya göre verilir:

- **hipotenüs** dik açının karşısındaki en uzun kenardır;
- **karşı dik kenar** $\alpha$ açısının karşısındaki dik kenardır;
- **komşu dik kenar** $\alpha$ açısına komşu olan dik kenardır.

## Üç oran

$$\sin\alpha = \frac{\text{karşı dik kenar}}{\text{hipotenüs}}, \qquad \cos\alpha = \frac{\text{komşu dik kenar}}{\text{hipotenüs}}, \qquad \tan\alpha = \frac{\text{karşı dik kenar}}{\text{komşu dik kenar}}$$

Buradan $\tan\alpha = \dfrac{\sin\alpha}{\cos\alpha}$ elde edilir. Ters oran $\cot\alpha = \dfrac{1}{\tan\alpha}$'ya
**kotanjant** denir.

## Bu oranlar neden yalnızca açıya bağlıdır?

Açısı aynı olan bütün dik üçgenler **benzerdir**: biri diğerinin büyütülmüş kopyasıdır. Büyütünce her kenar aynı
sayıyla çarpılır, oranlar ise değişmez.

::manim{scene="RatiosStayFixed"}

Videoda kenarları $3$, $4$, $5$ olan üçgen iki ve üç katına büyür. Kesirler $\frac{3}{5}$, $\frac{6}{10}$,
$\frac{9}{15}$ olur, ama hepsi aynı sayıdır: $\sin\alpha = 0{,}6$, $\cos\alpha = 0{,}8$, $\tan\alpha = 0{,}75$.

## Akılda tutmaya değer değerler

| $\alpha$ | $30^\circ$ | $45^\circ$ | $60^\circ$ |
|---|---|---|---|
| $\sin\alpha$ | $\frac12$ | $\frac{\sqrt2}{2}$ | $\frac{\sqrt3}{2}$ |
| $\cos\alpha$ | $\frac{\sqrt3}{2}$ | $\frac{\sqrt2}{2}$ | $\frac12$ |
| $\tan\alpha$ | $\frac{\sqrt3}{3}$ | $1$ | $\sqrt3$ |

## Örnek

Uzunluğu $5$ m olan bir merdiven duvara dayanmış ve yerle $60^\circ$'lik açı yapıyor. Alt ucu duvardan
$5 \cdot \cos 60^\circ = 2{,}5$ m, üst ucu ise yerden $5 \cdot \sin 60^\circ \approx 4{,}33$ m uzaklıktadır.

---
title: "Harmonik salınımlar"
description: "Genlik, periyot ve faz dalganın biçimini değiştirir"
tags: [trigonometri]
order: 13
---

Salıncak, telin titreşimi, alternatif akım: bunların hepsi **harmonik salınımdır** ve aynı formülle tanımlanır:

$$y = A\sin(kx + \varphi)$$

Her parametre dalgayı kendi yoluyla değiştirir.

::manim{scene="AmplitudePeriodPhase"}

## Genlik $A$

Dalgayı dikey yönde gerer ya da sıkıştırır. Değerler $-A$ ile $A$ arasında değişir. $A = 2$ iken dalga iki kat yüksek,
$A = 0{,}5$ iken iki kat alçak olur.

## Açısal frekans $k$

Dalgayı yatay yönde sıkıştırır. Periyot şöyle olur:

$$T = \frac{2\pi}{k}$$

$k = 2$ iken dalga iki kat hızlı tekrar eder ($T = \pi$), $k = 0{,}5$ iken iki kat yavaş ($T = 4\pi$).

## Başlangıç fazı $\varphi$

Dalgayı yatay olarak kaydırır. $kx + \varphi = k\left(x + \frac{\varphi}{k}\right)$ olduğu için kayma $\frac{\varphi}{k}$'ya
eşittir: $\varphi > 0$ iken sola, $\varphi < 0$ iken sağa.

## Örnek

$y = 3\sin\left(2x - \frac{\pi}{3}\right)$: genlik $3$, periyot $\pi$, grafik $y = 3\sin 2x$ grafiğine göre
$\frac{\pi}{6}$ kadar sağa kaymıştır.

## Fizikte

Zamana bağlı salınım $x(t) = A\sin(\omega t + \varphi)$ biçiminde yazılır. Burada $\omega$ açısal frekanstır,
$T = \frac{2\pi}{\omega}$ bir tam salınımın süresi, $\nu = \frac{1}{T}$ ise saniyedeki salınım sayısıdır.

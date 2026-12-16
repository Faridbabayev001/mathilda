---
title: "Diferensial tənlik nədir"
description: "İstiqamətlər sahəsi və ona tabe olan əyrilər"
tags: [diferensial tənliklər]
order: 1
---

Adi tənlikdə naməlum **ədəddir**: $x^2 = 4$. **Diferensial tənlikdə** isə naməlum **funksiyadır**, tənlik də bu
funksiyanı onun törəməsi ilə əlaqələndirir:

$$y' = x - y$$

Bu tənlik deyir: qrafikin $(x, y)$ nöqtəsindən keçdiyi yerdə toxunanın meyli $x - y$-ə bərabər olmalıdır.

## İstiqamətlər sahəsi

Tənliyi həll etmədən də çox şey görmək olar. Müstəvinin hər nöqtəsində meyli $x - y$ olan qısa xətt çəkək.
Məsələn, $(2, 0)$ nöqtəsində meyl $2$, $(1, 1)$ nöqtəsində $0$, $(0, 2)$ nöqtəsində $-2$-dir. Bu xətlər
**istiqamətlər sahəsini** əmələ gətirir. Həll elə əyridir ki, hər nöqtədə həmin xətt boyunca gedir, sanki axına düşmüş
yarpaq.

::manim{scene="SlopeField"}

## Həllər ailəsi

Bu tənliyin bütün həlləri:

$$y = x - 1 + Ce^{-x}$$

Yoxlayaq: $y' = 1 - Ce^{-x}$, $x - y = x - (x - 1 + Ce^{-x}) = 1 - Ce^{-x}$. Bərabərdir.

$C$ istənilən ədəd ola bilər, ona görə həll bir əyri yox, **əyrilər ailəsidir**. $C = 0$ olanda düz xətt
$y = x - 1$ alınır, digər əyrilər zaman keçdikcə ona yaxınlaşır.

## Başlanğıc şərti

Ailədən bir əyri seçmək üçün onun keçdiyi bir nöqtəni vermək kifayətdir. Məsələn, $y(0) = 1$ olarsa,
$0 - 1 + C = 1$, deməli $C = 2$. Həll yeganədir: $y = x - 1 + 2e^{-x}$.

## Eyler üsulu

Əksər diferensial tənliklərin düsturla həlli yoxdur. Onda kiçik addımlarla gedirik: nöqtədə meyli hesablayır,
$h$ qədər irəli addım atırıq:

$$y_{n+1} = y_n + h \cdot f(x_n, y_n)$$

$y' = x - y$, $y(0) = 1$ və $h = 0{,}5$ üçün: $y(0{,}5) \approx 1 + 0{,}5 \cdot (0 - 1) = 0{,}5$. Dəqiq qiymət
$\approx 0{,}71$-dir; addım kiçildikcə xəta azalır. Kompüterlər hava proqnozunu və raketlərin trayektoriyasını belə
hesablayır.

## Harada rast gəlinir?

Təbiət qanunları çox vaxt dəyişmə sürəti haqqındadır: Nyutonun ikinci qanunu (təcil qüvvədən asılıdır), soyuma,
radioaktiv parçalanma, əhalinin artımı, epidemiyaların yayılması. Bunların hamısı diferensial tənliklərlə yazılır.

---
title: "Vahidin kökləri"
description: "Çevrədə düzgün çoxbucaqlı"
tags: [kompleks ədədlər]
order: 7
---

$z^n = 1$ tənliyinin həqiqi ədədlər arasında ən çox iki kökü var ($1$ və $-1$). Kompleks ədədlər arasında isə
düz $n$ kökü var. Onlar **vahidin $n$-ci dərəcədən kökləri** adlanır.

## Köklər harada yerləşir?

$|z^n| = |z|^n = 1$ olduğundan bütün köklər vahid çevrə üzərindədir. Qüvvətə yüksəltdikdə bucaq $n$ dəfə artır,
ona görə bucaq $n$-ə vurulanda tam dövrə ($360^\circ$-nin misli) alınmalıdır:

$$z_k = \cos\frac{360^\circ \cdot k}{n} + i\sin\frac{360^\circ \cdot k}{n}, \qquad k = 0, 1, \dots, n - 1$$

Köklər çevrəni $n$ bərabər hissəyə bölür, yəni **düzgün $n$-bucaqlının** təpələridir. Təpələrdən biri həmişə $1$-dir.

::manim{scene="RegularPolygons"}

## Misallar

- $n = 2$: $1$ və $-1$.
- $n = 3$: $1$ və $-\dfrac{1}{2} \pm \dfrac{\sqrt{3}}{2}i$ (bərabərtərəfli üçbucaq).
- $n = 4$: $1$, $i$, $-1$, $-i$ (kvadrat).

## Bir kök hamısını verir

$\omega = \cos\dfrac{360^\circ}{n} + i\sin\dfrac{360^\circ}{n}$ götürək. Ona vurmaq müstəvini $\dfrac{360^\circ}{n}$
döndərir, ona görə qalan köklər onun qüvvətləridir: $1, \omega, \omega^2, \dots, \omega^{n-1}$. Videoda $n = 6$ üçün
ox hər addımda $60^\circ$ dönür və altı addımdan sonra $\omega^6 = 1$ olur.

## Köklərin cəmi sıfırdır

$n \ge 2$ olduqda:

$$1 + \omega + \omega^2 + \dots + \omega^{n-1} = 0$$

Səbəb simmetriyadır: bütün təpələri $\omega$-ya vursaq, çoxbucaqlı özünə keçir, cəm isə $\omega$-ya vurulur. $\omega \ne 1$
olduğundan cəm yalnız sıfır ola bilər.

## İstənilən ədəddən kök

Eyni qayda ilə $z^n = w$ tənliyinin də $n$ kökü var: onlar radiusu $\sqrt[n]{|w|}$ olan çevrə üzərində düzgün
çoxbucaqlı əmələ gətirir. Məsələn, $z^3 = 8$ tənliyinin kökləri $2$ və $-1 \pm i\sqrt{3}$-dür.

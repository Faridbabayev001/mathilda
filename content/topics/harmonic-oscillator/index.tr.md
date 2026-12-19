---
title: "Harmonik osilatör"
description: "Yay ve onun sinüs dalgası"
tags: [diferansiyel denklemler]
order: 3
---

Bir yaya bağlı yükü denge konumundan çekip bırakırsak yukarı aşağı salınır. Bu hareketi iki yasa belirler:

- **Hooke yasası:** yay yükü dengeye doğru çeker, kuvvet yer değiştirmeyle orantılıdır: $F = -kx$;
- **Newton'un ikinci yasası:** $F = ma$, ivme ise yer değiştirmenin ikinci türevidir: $a = x''$.

Birlikte:

$$m x'' = -kx \qquad \text{ya da} \qquad x'' = -\omega^2 x, \quad \omega = \sqrt{\frac{k}{m}}$$

Burada $x$ yükün dengeden yer değiştirmesi, $k$ yayın sertliği (yay sabiti), $m$ yükün kütlesidir.

## Çözüm

İkinci türevi kendisinin eksi işaretlisi olan fonksiyonlar sinüs ve kosinüstür. Yük en üst noktadan bırakılırsa:

$$x = A\cos\omega t$$

$A$ **genliktir** (en büyük yer değiştirme). Kontrol: $x'' = -\omega^2 A\cos\omega t = -\omega^2 x$.

::manim{scene="SpringAndWave"}

Videoda yük salındıkça yüksekliği zamana göre kaydedilir ve bir kosinüs eğrisi elde edilir. Pembe ok kuvvettir: yük
dengeden ne kadar uzaktaysa onu geri çeken kuvvet de o kadar büyüktür, denge noktasında ise sıfırdır.

## Salınım periyodu

Bir tam salınımın süresi:

$$T = \frac{2\pi}{\omega} = 2\pi\sqrt{\frac{m}{k}}$$

İlginçtir ki periyot **genliğe bağlı değildir**: yükü az da çeksek çok da çeksek bir salınım aynı süreyi alır. Kütleyi
$4$ katına çıkarırsak periyot $2$ katına çıkar. Örneğin $m = 0{,}5$ kg ve $k = 50$ N/m iken $\omega = 10$ ve
$T \approx 0{,}63$ s.

## Enerji

Salınım sırasında enerji bir biçimden diğerine geçer: en uç noktalarda yük durur ve bütün enerji yayın gerilmesindedir,
dengeden geçerken ise yük en hızlıdır ve enerji hareket enerjisine dönüşmüştür.

## Nerede karşımıza çıkar?

Küçük açılarla salınan basit sarkaç da aynı denkleme uyar: $T = 2\pi\sqrt{\dfrac{l}{g}}$, uzunluğu $1$ m olan sarkaç için
$T \approx 2$ s. Saat mekanizmaları, ses dalgaları, elektrik devrelerindeki salınımlar ve moleküllerin titreşimi de
harmonik osilatörle tanımlanır.

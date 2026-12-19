---
title: "Sinüs ve kosinüsün grafiği"
description: "Birim çember açılıp dalgaya dönüşür"
tags: [trigonometri]
order: 4
---

Birim çember üzerinde dönen noktanın yüksekliği $\sin x$'tir. Açıyı $x$ ekseni boyunca, yüksekliği $y$ ekseni boyunca
işaretlersek $y = \sin x$ fonksiyonunun grafiği elde edilir.

::manim{scene="CircleUnrollsToWave"}

Nokta bir tam tur attığında ($x$ $0$'dan $2\pi$'ye kadar) grafik bir tam dalga çizer: $0$'dan yükselir,
$x = \frac{\pi}{2}$'de $1$'e ulaşır, $\pi$'de yeniden $0$ olur, $\frac{3\pi}{2}$'de $-1$'e iner ve $2\pi$'de başlangıca
döner. Sonra her şey tekrarlanır.

## Sinüsün özellikleri

- Tanım kümesi bütün sayılardır, görüntü kümesi $[-1;\,1]$.
- **Periyodik bir fonksiyondur**: $\sin(x + 2\pi) = \sin x$, en küçük periyot $2\pi$'dir.
- **Tektir**: $\sin(-x) = -\sin x$, grafik başlangıç noktasına göre simetriktir.
- Sıfırları: $x = \pi k$, $k \in \mathbb{Z}$.

## Kosinüs

$y = \cos x$ grafiği aynı dalgadır, yalnızca $\frac{\pi}{2}$ kadar sola kaydırılmıştır:

$$\cos x = \sin\left(x + \frac{\pi}{2}\right)$$

Kosinüs **çifttir**: $\cos(-x) = \cos x$, grafiği $y$ eksenine göre simetriktir. Maksimumu $x = 0$'da, sıfırları ise
$x = \frac{\pi}{2} + \pi k$ noktalarındadır.

## Hayatta

Sinüs dalgası doğada her yerdedir: salıncağın hareketi, ses dalgaları, alternatif akım ve gün uzunluğunun yıl boyunca
değişimi.

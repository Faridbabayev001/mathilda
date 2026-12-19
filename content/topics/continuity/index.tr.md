---
title: "Süreklilik"
description: "Kalemi kaldırmadan çizilen grafik; sıçramalar ve delikler"
tags: [analiz]
order: 3
---

Basitçe söylersek: bir fonksiyonun grafiği **kalemi kâğıttan kaldırmadan** çizilebiliyorsa fonksiyon süreklidir.

## Tanım

$f$ fonksiyonu $a$ noktasında **süreklidir**, eğer

$$\lim_{x \to a} f(x) = f(a)$$

Bu eşitlik üç koşulu birleştirir: $f(a)$ tanımlıdır, limit vardır ve ikisi eşittir.

::manim{scene="PenAndJumps"}

## Süreksizlik türleri

Videoda üç grafik var:

1. **Sürekli** grafik: kalem tek seferde geçer.
2. **Sıçrama**: soldan ve sağdan limitler farklıdır, kalem yukarı "zıplamak" zorundadır. Örneğin taksi ücreti her
   kilometrede birden artar.
3. **Kaldırılabilir süreksizlik (delik)**: limit vardır, ama $f(a)$ ya yoktur ya da başka bir yerdedir.
   $\frac{x^2 - 1}{x - 1}$ fonksiyonu $x = 1$'de böyledir.

Bunun dışında fonksiyon sonsuza da kaçabilir: $\frac{1}{x}$ fonksiyonu $x = 0$'da süreksizdir.

## Sürekli fonksiyonlar

Polinomlar, $\sin x$, $\cos x$, $a^x$ her yerde süreklidir. Sürekli fonksiyonların toplamı, çarpımı ve bileşkesi de
süreklidir; bölümü ise paydanın sıfır olmadığı yerlerde süreklidir.

## Ara değer teoremi

$f$, $[a;\,b]$ aralığında sürekliyse ve $f(a) < 0 < f(b)$ ise arada $f(c) = 0$ olacak bir $c$ vardır. Kalem aşağıdan
yukarı çıkıyorsa $x$ eksenini mutlaka keser. Denklemlerin köklerini yaklaşık bulmak için bu fikir kullanılır.

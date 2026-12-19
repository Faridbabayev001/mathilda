---
title: "Normal dağılım"
description: "Galton tahtası çan eğrisini doldurur"
tags: [olasılık]
order: 9
---

Boy, sınav puanları, ölçüm hataları: pek çok niceliğin histogramı aynı biçimdedir: ortada yüksek, kenarlara doğru
simetrik olarak alçalan bir **çan**. Bu, **normal dağılımdır**.

## Galton tahtası

Bir bilye çiviler arasından düşer ve her çivide rastgele sola ya da sağa gider. $10$ sıradan sonra sağa gittiği adım
sayısına karşılık gelen kutuya düşer.

::manim{scene="GaltonBoard"}

Kenardaki kutulara ulaşmak için bilyenin her seferinde aynı tarafa gitmesi gerekir: bu pek olası değildir. Ortadaki
kutulara ise çok sayıda yol çıkar. Videoda $600$ bilye kutulara şöyle dağılır:
$0,\ 8,\ 24,\ 70,\ 115,\ 138,\ 133,\ 81,\ 26,\ 5,\ 0$. Histogram çan eğrisine çok yakındır.

## Neden her yerde?

**Merkezî limit teoremi**: çok sayıda küçük, bağımsız etkinin toplamı yaklaşık olarak normal dağılır. Boy da pek çok gen
ve koşulun toplamıdır, ölçüm hatası da pek çok küçük hatanın toplamıdır.

## Eğri

$$f(x) = \frac{1}{\sigma\sqrt{2\pi}}\, e^{-\frac{(x - \mu)^2}{2\sigma^2}}$$

İki parametre yeterlidir: $\mu$ (ortalama, çanın merkezi) ve $\sigma$ (standart sapma, çanın genişliği). Eğrinin altındaki
toplam alan $1$'dir.

## 68–95–99,7 kuralı

- değerlerin yaklaşık $\%68$'i $\mu \pm \sigma$ aralığındadır;
- $\%95$'i $\mu \pm 2\sigma$ aralığındadır;
- $\%99{,}7$'si $\mu \pm 3\sigma$ aralığındadır.

**Örnek.** Boy $\mu = 170$ cm, $\sigma = 7$ cm ile dağılıyorsa insanların yaklaşık $\%95$'inin boyu $156$ ile $184$ cm
arasındadır.

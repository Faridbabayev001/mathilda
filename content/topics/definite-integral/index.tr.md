---
title: "Belirli integral"
description: "Riemann dikdörtgenleri giderek incelir"
tags: [analiz]
order: 14
---

Bir eğrinin altındaki alanı nasıl hesaplarız? Dikdörtgenin alanını biliyoruz, bu yüzden alanı **ince dikdörtgenlere**
bölelim.

## Riemann toplamı

$[a;\,b]$ aralığını genişliği $\Delta x = \frac{b - a}{n}$ olan $n$ parçaya bölelim. Her parçada yüksekliği $f(x_i)$ olan
bir dikdörtgen kuralım ve alanları toplayalım:

$$S_n = \sum_{i=1}^{n} f(x_i)\,\Delta x$$

::manim{scene="RiemannRectangles"}

Videoda $f(x) = \frac14 x^2 + \frac12$ için $[0;\,3]$ aralığında dikdörtgenler incelir: $n = 3$'te toplam $2{,}75$,
$n = 150$'de $3{,}728$ olur ve $3{,}75$'e yaklaşır. Bu limit **belirli integraldir**:

$$\int_a^b f(x)\,dx = \lim_{n\to\infty} \sum_{i=1}^{n} f(x_i)\,\Delta x$$

$\int$ işareti uzatılmış bir $S$ harfidir (Lat. *summa*), $dx$ ise sonsuz ince dikdörtgenin genişliğidir.

## Özellikler

- $\int_a^b \big(f + g\big)\,dx = \int_a^b f\,dx + \int_a^b g\,dx$, $\int_a^b c\,f\,dx = c\int_a^b f\,dx$.
- $\int_a^b f\,dx + \int_b^c f\,dx = \int_a^c f\,dx$.
- $x$ ekseninin altında kalan kısım eksi işaretle sayılır.

## Anlamı

Alanın yanı sıra integral, "küçük parçaların toplamı" olan her şeyi hesaplar: hızdan alınan yolu, güçten yapılan işi,
yoğunluktan kütleyi. Pratik hesap için Newton–Leibniz formülü vardır.

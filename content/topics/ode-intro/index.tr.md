---
title: "Diferansiyel denklem nedir"
description: "Doğrultu alanı ve onu izleyen eğriler"
tags: [diferansiyel denklemler]
order: 1
---

Sıradan bir denklemde bilinmeyen bir **sayıdır**: $x^2 = 4$. **Diferansiyel denklemde** ise bilinmeyen bir
**fonksiyondur** ve denklem bu fonksiyonu türeviyle ilişkilendirir:

$$y' = x - y$$

Bu denklem şunu söyler: grafiğin $(x, y)$ noktasından geçtiği yerde teğetin eğimi $x - y$'ye eşit olmalıdır.

## Doğrultu alanı

Denklemi çözmeden de çok şey görebiliriz. Düzlemin her noktasında eğimi $x - y$ olan kısa bir çizgi çizelim. Örneğin
$(2, 0)$ noktasında eğim $2$, $(1, 1)$ noktasında $0$, $(0, 2)$ noktasında $-2$'dir. Bu çizgiler **doğrultu alanını**
oluşturur. Çözüm, her noktada bu çizgiler boyunca giden bir eğridir; akıntıya kapılmış bir yaprak gibi.

::manim{scene="SlopeField"}

## Çözüm ailesi

Bu denklemin bütün çözümleri:

$$y = x - 1 + Ce^{-x}$$

Kontrol edelim: $y' = 1 - Ce^{-x}$, $x - y = x - (x - 1 + Ce^{-x}) = 1 - Ce^{-x}$. Eşittir.

$C$ herhangi bir sayı olabilir, bu yüzden çözüm tek bir eğri değil, bir **eğri ailesidir**. $C = 0$ iken $y = x - 1$
doğrusu elde edilir, diğer eğriler $x$ büyüdükçe ona yaklaşır.

## Başlangıç koşulu

Aileden bir eğri seçmek için geçtiği bir noktayı vermek yeterlidir. Örneğin $y(0) = 1$ ise $0 - 1 + C = 1$, demek ki
$C = 2$. Çözüm tektir: $y = x - 1 + 2e^{-x}$.

## Euler yöntemi

Diferansiyel denklemlerin çoğunun formülle çözümü yoktur. O zaman küçük adımlarla ilerleriz: noktadaki eğimi hesaplar,
$h$ kadar ileri adım atarız:

$$y_{n+1} = y_n + h \cdot f(x_n, y_n)$$

$y' = x - y$, $y(0) = 1$ ve $h = 0{,}5$ için: $y(0{,}5) \approx 1 + 0{,}5 \cdot (0 - 1) = 0{,}5$. Gerçek değer
$\approx 0{,}71$'dir; adım küçüldükçe hata azalır. Bilgisayarlar hava tahminini ve roketlerin yörüngesini böyle hesaplar.

## Nerede karşımıza çıkar?

Doğa yasaları çoğu zaman değişim hızıyla ilgilidir: Newton'un ikinci yasası (ivme kuvvete bağlıdır), soğuma,
radyoaktif bozunma, nüfus artışı, salgınların yayılması. Bunların hepsi diferansiyel denklemlerle yazılır.

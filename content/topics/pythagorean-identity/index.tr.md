---
title: "Temel trigonometrik özdeşlik"
description: "Birim çemberde Pisagor teoremi: sin² + cos² = 1"
tags: [trigonometri]
order: 6
---

Birim çember üzerindeki $P = (\cos\theta;\ \sin\theta)$ noktasından $x$ eksenine bir dikme indirelim. Dik kenarları
$|\cos\theta|$ ve $|\sin\theta|$, hipotenüsü ise yarıçap, yani $1$ olan bir dik üçgen oluşur. Pisagor teoremine göre:

$$\sin^2\theta + \cos^2\theta = 1$$

Bu eşitlik **her** açı için doğrudur, bu yüzden bir **özdeşlik** olarak adlandırılır.

::manim{scene="SinCosSquares"}

Videoda nokta çember boyunca hareket eder. Sinüs ve kosinüs değişir, işaretlerini de değiştirir, ama karelerinin
toplamı her zaman $1$'dir.

## Ne işe yarar?

Bir fonksiyonu bilip diğerini bulmak için:

$$\cos\theta = \pm\sqrt{1 - \sin^2\theta}$$

İşaret açının hangi bölgede olduğuna bağlıdır.

**Örnek.** $\sin\theta = \frac35$ ve $\theta$ II. bölgede olsun. O zaman
$\cos\theta = -\sqrt{1 - \frac{9}{25}} = -\frac45$ ve $\tan\theta = \frac{\sin\theta}{\cos\theta} = -\frac34$.

## Diğer biçimleri

Özdeşliği $\cos^2\theta$'ya ya da $\sin^2\theta$'ya bölersek:

$$1 + \tan^2\theta = \frac{1}{\cos^2\theta}, \qquad 1 + \cot^2\theta = \frac{1}{\sin^2\theta}$$

---
title: "Toplam formülleri"
description: "İki ardışık dönmeyle geometrik ispat"
tags: [trigonometri]
order: 7
---

$\sin(\alpha + \beta)$ hiç de $\sin\alpha + \sin\beta$ değildir. Örneğin $\sin(30^\circ + 60^\circ) = 1$, ama
$\sin 30^\circ + \sin 60^\circ \approx 1{,}37$. Doğru formül şudur:

$$\sin(\alpha + \beta) = \sin\alpha\cos\beta + \cos\alpha\sin\beta$$

## Geometrik ispat

Uzunluğu $1$ olan bir parçayı önce $\alpha$, sonra bir $\beta$ daha döndürelim. Ucunun yüksekliği
$\sin(\alpha + \beta)$'dır.

1. Hipotenüsü $1$, açısı $\beta$ olan bir dik üçgen kuralım. Dik kenarları $\cos\beta$ ve $\sin\beta$'dır;
   $\cos\beta$ kenarı $\alpha$ açısıyla eğik durur.
2. $\cos\beta$ kenarının ucunun yüksekliği $\sin\alpha \cdot \cos\beta$'dır.
3. $\sin\beta$ kenarı düşeyle $\alpha$ açısı yapar, bu yüzden düşey bileşeni $\cos\alpha \cdot \sin\beta$'dır.
4. İki yüksekliğin toplamı ucun tam yüksekliğidir.

::manim{scene="SineOfSum"}

## Bütün formüller

$$\sin(\alpha \pm \beta) = \sin\alpha\cos\beta \pm \cos\alpha\sin\beta$$

$$\cos(\alpha \pm \beta) = \cos\alpha\cos\beta \mp \sin\alpha\sin\beta$$

$$\tan(\alpha \pm \beta) = \frac{\tan\alpha \pm \tan\beta}{1 \mp \tan\alpha\tan\beta}$$

Fark formülleri, toplam formüllerinde $\beta$ yerine $-\beta$ yazılarak elde edilir.

## Örnek

$$\sin 75^\circ = \sin(45^\circ + 30^\circ) = \frac{\sqrt2}{2}\cdot\frac{\sqrt3}{2} + \frac{\sqrt2}{2}\cdot\frac12 = \frac{\sqrt6 + \sqrt2}{4}$$

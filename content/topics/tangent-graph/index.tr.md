---
title: "Tanjant fonksiyonu"
description: "Yarıçapın eğimi, sonsuza kaçan kollar ve asimptotlar"
tags: [trigonometri]
order: 5
---

$$\tan x = \frac{\sin x}{\cos x}$$

Tanjantın da birim çemberde kendi yeri vardır. Çembere $(1;\,0)$ noktasında dikey bir teğet, $x = 1$ doğrusunu
çizelim. Yarıçapı uzatırsak teğeti $\tan x$ yüksekliğinde keser. Bu sayı aynı zamanda yarıçapın **eğimidir**.

::manim{scene="SlopeAndAsymptotes"}

## Grafik

- $x = 0$'da $\tan x = 0$. Açı büyüdükçe kesişim noktası yukarı çıkar.
- $x \to \frac{\pi}{2}$ iken yarıçap teğete paralel olur ve onu hiç kesmez: tanjant sınırsız büyür.
  $x = \frac{\pi}{2}$ doğrusu bir **düşey asimptottur**; burada $\cos x = 0$ olduğu için tanjant tanımsızdır.
- Negatif açılarda her şey simetrik olarak tekrarlanır: tanjant **tektir**, $\tan(-x) = -\tan x$.

## Periyot

Yarıçapı $\pi$ kadar döndürürsek ters yöne bakar, ama aynı doğru üzerinde kalır, yani eğimi değişmez. Bu yüzden
tanjantın periyodu $2\pi$ değil, $\pi$'dir:

$$\tan(x + \pi) = \tan x$$

## Özellikler

- Tanım kümesi: $x \ne \frac{\pi}{2} + \pi k$; görüntü kümesi bütün sayılardır.
- Her $\left(-\frac{\pi}{2} + \pi k;\ \frac{\pi}{2} + \pi k\right)$ aralığında artandır.
- $\tan\frac{\pi}{4} = 1$: $45^\circ$'lik yarıçap teğeti $1$ yüksekliğinde keser.

Kotanjant $\cot x = \frac{\cos x}{\sin x}$ aynı şekilde kurulur, asimptotları $x = \pi k$ doğrularıdır.

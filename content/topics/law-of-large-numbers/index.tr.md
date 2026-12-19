---
title: "Büyük sayılar yasası"
description: "Kümülatif ortalama sabitlenir"
tags: [olasılık]
order: 8
---

Zar atıp gelen sayıları yazalım ve her adımda o ana kadarki **ortalamayı** hesaplayalım. Başta çok değişir. Ama atışlar
arttıkça ortalama sakinleşir ve bir sayıya yaklaşır.

::manim{scene="RunningAverage"}

Bu sayı **beklenen değerdir**, yani sonuçların olasılıklarla ağırlıklandırılmış ortalaması:

$$E = 1 \cdot \tfrac16 + 2 \cdot \tfrac16 + \ldots + 6 \cdot \tfrac16 = \frac{1 + 2 + 3 + 4 + 5 + 6}{6} = 3{,}5$$

Videoda $10$ atıştan sonra ortalama $2{,}8$, $100$ atıştan sonra $3{,}65$, $600$ atıştan sonra ise $3{,}47$ olur. Üç
deney daha farklı yollardan ama aynı yere varır.

## Yasa

Bir deney bağımsız olarak çok kez tekrarlandığında sonuçların ortalaması beklenen değere yaklaşır. Aynı kural göreli
sıklık için de geçerlidir: parada turanın payı $\frac12$'ye yaklaşır.

## Ne söylemez?

Yasa "telafi" vaat etmez. Çok $6$ geldiyse zar bundan sonra az $6$ vermeye "çalışmaz". Ortalama, yeni atışlar eski
sapmaları **seyrelttiği** için yaklaşır, onları düzelttiği için değil. Bu yanlış düşünceye "kumarbaz yanılgısı" denir.

## Nerede işe yarar?

Sigorta şirketleri bir kişinin başına ne geleceğini bilmez, ama binlerce müşteri için ortalama zararı kesin olarak
öngörür. Bir kumarhane tek bir oyunda kaybedebilir, ama milyonlarca oyunda kazancı neredeyse garantidir.

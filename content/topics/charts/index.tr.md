---
title: "Grafikler"
description: "Aynı veri: sütunlar, daire ve çizgi"
tags: [olasılık]
order: 2
---

Sayılar tabloda kesindir, ama göz onları bir resimde daha hızlı kavrar. Aynı veriyi farklı grafiklerle gösterebiliriz
ve her birinin kendi gücü vardır.

Örnek: bir sınıfta dört spor dalını seçen öğrenci sayısı $5$, $3$, $8$, $4$ (toplam $20$).

::manim{scene="SameDataThreeWays"}

## Sütun grafiği

Her değer, yüksekliği ona eşit olan bir sütundur. **Karşılaştırma** için en iyisidir: en büyük ve en küçük hemen
görünür. Sütunlar sıfırdan başlamalıdır, yoksa farklar abartılı görünür.

## Daire grafiği

Her değer dairenin bir dilimidir ve açısı **payla** orantılıdır:

$$\text{açı} = \frac{\text{değer}}{\text{toplam}} \cdot 360^\circ, \qquad \frac{8}{20} \cdot 360^\circ = 144^\circ = \%40$$

"Bütünün ne kadarı?" sorusuna cevap verir. Dilim sayısı çok olunca okunması zorlaşır.

## Çizgi grafiği

Noktalar doğru parçalarıyla birleştirilir. **Zaman içindeki değişimi** göstermek için kullanılır: sıcaklık, fiyatlar,
nüfus. Videoda yalnızca aynı sayıların başka bir biçimi olarak gösterilmiştir; kategoriler için sütunlar daha uygundur.

## Histogram

Sürekli ölçümler (boy, kilo) için değerler aralıklara bölünür ve her aralıktaki sayı bir sütunla gösterilir. Normal
dağılım konusundaki çan biçimli resim bir histogramdır.

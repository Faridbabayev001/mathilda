---
title: "Graflar"
description: "Königsberg köprüleri"
tags: [ayrık matematik]
order: 8
---

**Graf**, noktalardan (**düğümler**) ve onları birleştiren çizgilerden (**kenarlar**) oluşur. Çizgilerin biçimi ve
uzunluğu önemli değildir, yalnızca neyin neyle bağlı olduğu önemlidir. Metro haritası, arkadaşlık ağı, yollar: hepsi
birer graftır.

## Königsberg köprüleri

XVIII. yüzyılda Königsberg şehrinde (bugünkü Kaliningrad) bir nehir şehri dört parçaya bölüyordu ve bunları $7$ köprü
birleştiriyordu. Soru: her köprüden **tam bir kez** geçen bir yürüyüş var mıdır?

$1736$'da Leonhard Euler haritayı bir grafla değiştirdi: her kara parçası bir düğüm, her köprü bir kenar oldu.

::manim{scene="KonigsbergBridges"}

## Derece

Bir düğümden çıkan kenarların sayısı onun **derecesidir**. Königsberg'de dereceler $5$, $3$, $3$, $3$'tür.

Yürüyüş bir düğümden geçerken bir kenarla gelir, başka bir kenarla çıkar, yani kenarları ikişer ikişer kullanır. Bu
yüzden yolun başlangıcı ve sonu dışındaki bütün düğümlerin derecesi **çift** olmalıdır. Her kenardan bir kez geçen yol
(Euler yolu) yalnızca tek dereceli düğümlerin sayısı $0$ ya da $2$ olduğunda vardır. Königsberg'de ise dördü de tektir:
böyle bir yürüyüş **imkânsızdır**.

## El sıkışma lemması

Her kenar iki düğüme aittir, bu yüzden derecelerin toplamı kenar sayısının iki katıdır:

$$\sum \deg v = 2|E|, \qquad 5 + 3 + 3 + 3 = 14 = 2 \cdot 7$$

Buradan tek dereceli düğümlerin sayısının her zaman çift olduğu çıkar.

## Nerede kullanılır?

Navigasyon uygulamalarında en kısa yol, internet ağları, sosyal ağlardaki "tanıyor olabileceğin kişiler" önerileri,
moleküllerin yapısı: hepsi graflar üzerine kuruludur.

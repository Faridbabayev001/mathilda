---
title: "Üstel büyüme ve sönüm"
description: "Değişim hızı miktarla orantılıdır"
tags: [diferansiyel denklemler]
order: 2
---

Pek çok süreçte bir şey ne kadar çoksa o kadar hızlı değişir. Bakteri çoğaldıkça her dakika daha fazla bakteri oluşur;
radyoaktif atom çoğaldıkça her saniye daha fazlası bozunur. Bu, en basit diferansiyel denklemdir:

$$y' = ky$$

Burada $k$ sabit bir sayıdır: $k > 0$ iken büyüme, $k < 0$ iken sönüm (azalma) olur.

## Çözüm

Türevi kendisiyle orantılı olan fonksiyon üstel fonksiyondur:

$$y = y_0\, e^{kt}$$

Burada $y_0 = y(0)$ başlangıç miktarıdır. Kontrol: $y' = k \cdot y_0 e^{kt} = ky$.

::manim{scene="RateProportional"}

Videoda $k \approx 0{,}35$. Nokta eğri boyunca hareket ettikçe hem yükseklik hem de teğetin eğimi değişir, ama oranları
$\dfrac{y'}{y}$ her zaman $0{,}35$ kalır. Sonuç olarak $y$ her $2$ birim zamanda iki katına çıkar: $1 \to 2 \to 4 \to 8$.
$k$'nın işaretini değiştirirsek eğri ayna görüntüsü gibi alçalır ve her $2$ birimde yarıya iner.

## İkiye katlanma süresi ve yarı ömür

$e^{kT} = 2$ koşulundan ikiye katlanma süresi elde edilir:

$$T = \frac{\ln 2}{k} \approx \frac{0{,}69}{k}$$

Sönümde aynı süreye **yarı ömür** denir: miktar her seferinde yarıya iner.

## Örnekler

- **Bakteriler.** Sayıları her $20$ dakikada ikiye katlanıyorsa $2$ saatte $2^6 = 64$ katına çıkar.
- **Radyokarbon yöntemi.** Karbon-$14$'ün yarı ömrü yaklaşık $5730$ yıldır. Bir kalıntıda onun yalnızca $\dfrac{1}{4}$'ü
  kalmışsa yaklaşık $2 \cdot 5730 = 11\,460$ yıl geçmiştir.
- **Faiz.** Yıllık $\%5$ sürekli büyümede $y' = 0{,}05y$ ve para $\dfrac{0{,}69}{0{,}05} \approx 14$ yılda ikiye katlanır.
- **Soğuma.** Çayın sıcaklığı ile oda sıcaklığı arasındaki fark üstel olarak azalır.

Gerçek hayatta büyüme sonsuza kadar sürmez: kaynaklar tükenir ve büyüme yavaşlar. Bunu daha karmaşık (lojistik)
denklemler tanımlar.

---
title: "Logaritmanın özellikleri"
description: "Çarpım toplama dönüşür; logaritmik cetvel"
tags: [cebir]
order: 24
---

Logaritmanın en güçlü özelliği **çarpmayı toplamaya çevirmesidir**:

$$\log(ab) = \log a + \log b$$

Nedeni üs kuralıdır: $10^m \cdot 10^n = 10^{m+n}$. Üsler toplanır, logaritma da tam olarak üstür.

## Logaritmik cetvel (sürgülü hesap cetveli)

Hesap makinesinden önce mühendisler tam da bu özellikle hesap yapıyordu. Cetvelde her sayı $\log n$ uzaklığında
işaretlenir. Böyle iki cetveli birbirinin üzerinde kaydırmak **uzunlukları toplamak**, yani **sayıları çarpmak**
demektir.

Videoda alttaki cetvelin başlangıcı üstteki $2$'nin altına getirilir. Alttaki $4$'ün üstünde $8$ okunur:
$2 \cdot 4 = 8$.

::manim{scene="SlideRule"}

## Bütün temel özellikler

$$\log_a(bc) = \log_a b + \log_a c$$

$$\log_a \frac{b}{c} = \log_a b - \log_a c$$

$$\log_a b^k = k \log_a b$$

$$\log_a b = \frac{\log_c b}{\log_c a} \quad \text{(taban değiştirme)}$$

## Örnek

$$\log_2 40 - \log_2 5 = \log_2 \frac{40}{5} = \log_2 8 = 3$$

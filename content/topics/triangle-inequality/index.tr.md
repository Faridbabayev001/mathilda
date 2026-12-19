---
title: "Üçgen eşitsizliği"
description: "Kısa kenarlar birleşemez"
tags: [geometri]
order: 9
---

Herhangi üç parçadan bir üçgen kurulabilir mi? Hayır. Taban $6$, diğer iki çubuk $3$ ve $4$ ise çubukları kaldırınca
uçlar buluşur ve bir üçgen oluşur. Çubuklar $2$ ve $3$ ise ne kadar açılırlarsa açılsınlar birbirlerine ulaşamazlar:
toplamları $6$'dan kısadır.

::manim{scene="TooShortToClose"}

## Kural

Bir üçgenin herhangi bir kenarı diğer iki kenarın toplamından **küçüktür**:

$$a + b > c, \qquad a + c > b, \qquad b + c > a$$

Anlamı basittir: iki nokta arasındaki en kısa yol doğrudur. Üçüncü köşeden dolaşarak gitmek her zaman daha uzundur.

## Kontrol için

En uzun kenarı diğer ikisinin toplamıyla karşılaştırmak yeterlidir.

- $5, 7, 10$: $5 + 7 = 12 > 10$, üçgen vardır.
- $2, 3, 6$: $2 + 3 = 5 < 6$, üçgen yoktur.
- $3, 4, 7$: $3 + 4 = 7$, kenarlar bir doğru üzerine yatar, üçgen "düzleşir".

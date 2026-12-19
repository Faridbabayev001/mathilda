---
title: "Toplamın küpü"
description: "(a+b)³ küpü sekiz bloğa ayrılır"
tags: [cebir]
order: 5
---

Toplamın karesi kareyi dört parçaya bölüyordu. Toplamın küpü ise ayrıtı $a + b$ olan bir **küpü** sekiz bloğa ayırır.
Her ayrıtı $a$ ve $b$ parçalarına bölüp keselim:

- ayrıtları $a, a, a$ olan **bir** küp: $a^3$;
- ayrıtları $a, a, b$ olan **üç** blok: $3a^2b$;
- ayrıtları $a, b, b$ olan **üç** blok: $3ab^2$;
- ayrıtları $b, b, b$ olan **bir** küp: $b^3$.

::manim{scene="CubeSplits"}

$$(a+b)^3 = a^3 + 3a^2b + 3ab^2 + b^3$$

## Katsayılar

Formüldeki $1, 3, 3, 1$ katsayıları her türden kaç blok olduğunu gösterir. Bu sayılar Pascal üçgeninin bir satırıdır;
$(a+b)^4$ için katsayılar $1, 4, 6, 4, 1$ olur.

## Kontrol

$a = 2$, $b = 1$ için:

$$(2+1)^3 = 27 \qquad 8 + 12 + 6 + 1 = 27$$

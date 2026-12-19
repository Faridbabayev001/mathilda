---
title: "Dönme olarak çarpma"
description: "i ile çarpmak düzlemi 90° döndürür"
tags: [karmaşık sayılar]
order: 4
---

Karmaşık sayıları olağan parantez açma ile çarpar, sonra $i^2 = -1$ yazarız:

$$(a + bi)(c + di) = ac + adi + bci + bd\,i^2 = (ac - bd) + (ad + bc)i$$

Örneğin $(1 + 2i)(3 + i) = 3 + i + 6i + 2i^2 = 1 + 7i$.

## $i$ ile çarpmak

$$i(a + bi) = ai + bi^2 = -b + ai$$

$(a, b)$ noktası $(-b, a)$ noktasına gider: bu, başlangıç noktası etrafında saat yönünün tersine $90^\circ$'lik bir
dönmedir. Okun uzunluğu değişmez.

::manim{scene="TurnByI"}

Videoda $2 + i$ sayısı dört kez $i$ ile çarpılır ve her seferinde $90^\circ$ döner: $-1 + 2i$, $-2 - i$, $1 - 2i$ ve
yeniden $2 + i$. Sonra bütün düzlem bir şekille birlikte döner: $i$ ile çarpma tek bir noktayı değil, bütün düzlemi aynı
açı kadar döndürür. İki kez $i$ ile çarpmak $180^\circ$'lik dönme, yani $-1$ ile çarpmadır.

## Herhangi bir sayıyla çarpmak

Genel olarak bir $w$ sayısıyla çarpmak düzlemi **döndürür ve büyütür**:

- düzlem $w$'nin modülü kadar büyür;
- $w$'nin oku ile gerçel eksen arasındaki açı kadar döner.

Örneğin $1 + i$'nin modülü $\sqrt{2}$, açısı $45^\circ$'dir. $1 + i$ ile çarpmak her oku $45^\circ$ döndürür ve
$\sqrt{2}$ katına uzatır: $(1 + i) \cdot 1 = 1 + i$, $(1 + i)^2 = 2i$. Bu fikir trigonometrik biçimde daha açık görünür.

## Bölme

Bölmek için kesrin payını ve paydasını paydanın eşleniğiyle çarparız, payda gerçel olur:

$$\frac{3 + 4i}{1 + 2i} = \frac{(3 + 4i)(1 - 2i)}{(1 + 2i)(1 - 2i)} = \frac{11 - 2i}{5} = 2{,}2 - 0{,}4i$$

Bölme çarpmanın tersidir: düzlemi ters yönde döndürür ve küçültür.

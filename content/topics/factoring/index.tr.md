---
title: "Çarpanlara ayırma"
description: "Bir polinomu çarpım şeklinde yazmak; dikdörtgen modeli"
tags: [cebir]
order: 6
---

Parantez açarken çarpımı toplama çeviririz: $(x+2)(x+3) = x^2 + 5x + 6$. **Çarpanlara ayırma** bunun tersidir:
toplamı yeniden çarpım şeklinde yazmak.

## Karolarla

$x^2 + 5x + 6$ ifadesini karolar gibi düşünelim:

- bir büyük kare: $x \cdot x = x^2$;
- beş uzun şerit: her biri $x \cdot 1 = x$;
- altı küçük kare: her biri $1 \cdot 1 = 1$.

Bu karoların hepsini tek bir dikdörtgende toplayabiliriz. Genişliği $x + 3$, yüksekliği $x + 2$ çıkar. Dikdörtgenin
alanı genişlik ile yüksekliğin çarpımıdır, demek ki:

$$x^2 + 5x + 6 = (x+2)(x+3)$$

::manim{scene="AreaTiles"}

## Sayıları nasıl buluruz?

$x^2 + px + q$ biçimindeki bir ifade için öyle iki sayı ararız ki:

- **toplamları** $p$'ye eşit olsun: $2 + 3 = 5$;
- **çarpımları** $q$'ya eşit olsun: $2 \cdot 3 = 6$.

Başka bir örnek: $x^2 + 7x + 10 = (x+2)(x+5)$, çünkü $2 + 5 = 7$ ve $2 \cdot 5 = 10$.

Ortak çarpanı paranteze almak da çarpanlara ayırmadır: $6x + 9 = 3(2x + 3)$.

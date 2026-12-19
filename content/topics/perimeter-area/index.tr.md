---
title: "Çevre ve alan"
description: "Kenar çizgisi açılır, içi birim karelerle dolar"
tags: [geometri]
order: 14
---

Bir şeklin iki farklı ölçüsü vardır ve bunları karıştırmak kolaydır.

## Çevre: kenarın uzunluğu

**Çevre**, şeklin bütün kenarlarının uzunlukları toplamıdır. Kenar çizgisini bir ip gibi açıp düz bir çizgiye
çekersek uzunluğu çevredir. $5 \times 3$'lük dikdörtgen için:

$$P = 5 + 3 + 5 + 3 = 2(a + b) = 16$$

Çevre **uzunluk** birimiyle ölçülür: cm, m.

## Alan: içinin ölçüsü

**Alan**, şeklin içine kaç **birim kare** sığdığını gösterir. $5 \times 3$'lük dikdörtgene her sırada $5$, toplam $3$
sıra kare sığar:

$$S = a \cdot b = 15$$

Alan **kare** birimlerle ölçülür: cm², m².

::manim{scene="OutlineAndInside"}

## Aynı çevre, farklı alan

Çevresi $16$ olan dikdörtgenler: $7 \times 1$ (alan $7$), $6 \times 2$ ($12$), $5 \times 3$ ($15$), $4 \times 4$
($16$). Aynı çevrede en büyük alanı **kare** verir.

| Şekil | Çevre | Alan |
|---|---|---|
| Kare, kenarı $a$ | $4a$ | $a^2$ |
| Dikdörtgen $a \times b$ | $2(a + b)$ | $ab$ |

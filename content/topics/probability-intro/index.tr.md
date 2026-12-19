---
title: "Olasılık nedir"
description: "Yazı tura atışları 1/2'ye yaklaşır"
tags: [olasılık]
order: 4
---

Bir para attığımızda tura geleceğini önceden bilemeyiz. Ama çok kez atarsak bir düzen görünür: yaklaşık yarısı tura
gelir. **Olasılık**, bir olayın ne ölçüde mümkün olduğunu $0$ ile $1$ arasında bir sayıyla ifade eder.

- $P = 0$: olay imkânsızdır (zarda $7$ gelmesi);
- $P = 1$: olay kesindir (zarda $7$'den küçük bir sayı gelmesi);
- $P = \frac12$: olması da olmaması da eşit derecede mümkündür (parada tura).

## Göreli sıklık

Deneyi $n$ kez tekrarlayalım ve olayın $k$ kez gerçekleştiğini sayalım. $\frac{k}{n}$ oranı **göreli sıklıktır**.

::manim{scene="CoinFlips"}

Videoda para $400$ kez atılır. İlk $10$ atışta $7$ kez tura gelir: oran $0{,}7$'dir, $\frac12$'den epey uzaktır. Atışlar
arttıkça eğri sakinleşir ve $\frac12$ civarında kalır. Olasılık bu sabitlenen değerdir.

## Tümleyen olay

Olayın gerçekleşmeme olasılığı:

$$P(\bar A) = 1 - P(A)$$

Örneğin hava tahmininde yağmur olasılığı $\%30$ ise yağmur yağmama olasılığı $\%70$'tir.

## Olasılık ve tahmin

Olasılık tek bir deneyin sonucunu söylemez: $\frac12$ olasılığı bir sonraki atışta tura geleceğini vaat etmez. Çok
sayıda tekrarda ne olacağını söyler. Paranın "hafızası" yoktur: art arda $7$ turadan sonra da bir sonraki atışta tura
olasılığı $\frac12$'dir.

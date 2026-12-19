---
title: "Aritmetik dizi"
description: "Gauss'un merdiveni dikdörtgene dönüşür"
tags: [cebir]
order: 25
---

**Aritmetik dizide** her terim bir öncekinden aynı sayı kadar farklıdır. Bu sayıya **ortak fark** denir ve $d$ ile
gösterilir.

$$3,\; 7,\; 11,\; 15,\; 19,\; \dots \qquad (d = 4)$$

## n. terim

Birinci terimden başlayıp $n - 1$ kez $d$ ekleriz:

$$a_n = a_1 + (n - 1)\,d$$

Örneğin yukarıdaki dizinin $10$. terimi: $a_{10} = 3 + 9 \cdot 4 = 39$.

## Toplam: Gauss yöntemi

Anlatılana göre küçük Gauss $1$'den $100$'e kadar olan sayıları birkaç saniyede toplamış. Fikri bir şekilde
görebiliriz:

- $1 + 2 + \dots + 8$ toplamı merdiven biçiminde hücrelerdir.
- Aynı merdivenin ters çevrilmiş kopyası onu tam bir $8 \times 9$ dikdörtgene tamamlar.
- Demek ki iki toplam $8 \cdot 9 = 72$, bir toplam ise $36$'dır.

::manim{scene="GaussStaircase"}

Genel formül:

$$S_n = \frac{(a_1 + a_n)\,n}{2}$$

Gauss'un problemi: $1 + 2 + \dots + 100 = \frac{(1 + 100) \cdot 100}{2} = 5050$.

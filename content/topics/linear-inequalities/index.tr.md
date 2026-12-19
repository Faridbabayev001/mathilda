---
title: "Birinci dereceden eşitsizlikler"
description: "Çözüm tek bir sayı değil, sayı doğrusunda bir ışındır"
tags: [cebir]
order: 11
---

Bir denklemin cevabı genellikle bir sayıdır. **Eşitsizliğin** cevabı ise sayıların bütün bir **kümesidir**. Örneğin
$x > 3$ eşitsizliğini $3$'ten büyük bütün sayılar sağlar: $3{,}1$, $5$, $100$ vb.

## Nasıl çözülür?

Denklemde olduğu gibi: iki tarafa aynı sayıyı ekleriz ya da iki tarafı aynı pozitif sayıya böleriz.

$$2x - 1 > 5 \;\Rightarrow\; 2x > 6 \;\Rightarrow\; x > 3$$

Cevabı sayı doğrusunda bir ışın olarak gösteririz. $3$'ün kendisi cevaba dahil değildir, bu yüzden orada **boş daire**
çizilir. $x \ge 3$ olsaydı daire dolu olurdu.

::manim{scene="ShadedRay"}

Kontrol: $x = 5$ için $2 \cdot 5 - 1 = 9 > 5$, doğru. $x = 1$ için $1 > 5$, yanlış.

## Negatif sayıya bölme

En önemli kural: eşitsizliği **negatif** bir sayıyla çarpar ya da bölersek işaret **yön değiştirir**.

$$-2x < 6 \;\Rightarrow\; x > -3$$

Nedeni basittir: $2 < 3$, ama $-2 > -3$. Negatif sayıyla çarpmak sayı doğrusunu ayna gibi çevirir ve sıra tersine döner.

## Aralık gösterimi

| Eşitsizlik | Aralık |
|---|---|
| $x > 3$ | $(3;\,+\infty)$ |
| $x \ge 3$ | $[3;\,+\infty)$ |
| $x < -1$ | $(-\infty;\,-1)$ |

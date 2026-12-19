---
title: "Bağımsız olaylar"
description: "Ağaç diyagramı; olasılıklar çarpılır"
tags: [olasılık]
order: 6
---

Olaylardan birinin gerçekleşmesi diğerinin olasılığını değiştirmiyorsa bunlar **bağımsızdır**. Örneğin paranın sonucu
zarın sonucunu etkilemez.

## Çarpma kuralı

Bağımsız olayların ikisinin birden gerçekleşme olasılığı, olasılıkların çarpımıdır:

$$P(A \cap B) = P(A) \cdot P(B)$$

## Ağaç diyagramı

Önce para atılır ($A$: tura, $P = \frac12$), sonra zar ($B$: $6$ gelmesi, $P = \frac16$). Ağacın her dalına olasılık
yazılır. Bir yolun sonundaki olasılık, yol boyunca olasılıkların **çarpımıdır**.

::manim{scene="TreeDiagram"}

- Tura ve $6$: $\frac12 \cdot \frac16 = \frac{1}{12}$.
- Tura ve $6$ değil: $\frac12 \cdot \frac56 = \frac{5}{12}$.

Bütün yolların olasılıkları toplamı $1$'dir: bir şey mutlaka gerçekleşir.

## "En az bir kez"

Bu tür sorularda tümleyen olayı kullanmak kolaydır. Zar $4$ kez atılıyor, en az bir kez $6$ gelme olasılığı:

$$1 - \left(\frac56\right)^4 \approx 1 - 0{,}48 = 0{,}52$$

## Bağımlı olaylar

Torbadan bilyeleri **geri koymadan** çekersek ikinci çekiliş birinciye bağlıdır. O zaman ikinci daldaki olasılıklar
değişir ve koşullu olasılık gerekir.

---
title: "Doğrusal denklem sistemleri"
description: "İki denklem, iki doğru; çözüm onların kesişim noktasıdır"
tags: [cebir]
order: 10
---

İki bilinmeyenli iki denklem birlikte bir **sistem** oluşturur:

$$\begin{cases} x + y = 5 \\ y = x + 1 \end{cases}$$

Sistemi çözmek, iki denklemi **aynı anda** sağlayan $x$ ve $y$ çiftini bulmak demektir.

## Grafik yöntemi

Her doğrusal denklemin grafiği bir doğrudur. İki denklemi de sağlayan nokta iki doğrunun da üzerindedir, yani onların
**kesişim noktasıdır**. Burada doğrular $(2;\,3)$ noktasında kesişir: $x = 2$, $y = 3$.

## Yerine koyma yöntemi

İkinci denklemden $y = x + 1$. Bunu birinci denklemde yerine yazalım:

$$x + (x + 1) = 5 \;\Rightarrow\; 2x = 4 \;\Rightarrow\; x = 2, \quad y = 3$$

::manim{scene="TwoLinesMeet"}

## Çözüm her zaman tek midir?

- Doğrular **kesişiyorsa**: bir çözüm.
- Doğrular **paralelse** (örneğin $y = x + 1$ ve $y = x - 2$): hiç karşılaşmazlar, çözüm yoktur ($\varnothing$).
- Doğrular **çakışıyorsa**: sonsuz sayıda çözüm vardır.

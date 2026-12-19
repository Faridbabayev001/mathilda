---
title: "Çarpma ilkesi"
description: "Seçimler ağacı dallanır"
tags: [ayrık matematik]
order: 2
---

Bir seçim birkaç adımdan oluşuyorsa ve birinci adımda $n_1$, ikincide $n_2$ seçenek varsa bütün seçeneklerin sayısı
**çarpımdır**:

$$n_1 \cdot n_2 \cdot \ldots \cdot n_k$$

## Ağaç

Önce $3$ renkten birini, sonra $2$ şekilden (kare ya da üçgen) birini seçiyoruz. Her renkten $2$ dal çıkar:

::manim{scene="ChoiceTree"}

$$3 \cdot 2 = 6$$

Ağacın her yaprağı bir sonuçtur. Dallar her zaman aynı sayıda olduğu için yaprakları tek tek saymaya gerek yoktur:
çarpmak yeterlidir.

## Örnekler

- $3$ gömlek, $2$ pantolon ve $4$ çift ayakkabı: $3 \cdot 2 \cdot 4 = 24$ kıyafet seçeneği.
- $4$ haneli PIN kodu: her hanede $10$ rakam, $10^4 = 10\,000$ seçenek.
- "$12$-$AB$-$345$" biçimindeki plaka: $10^2 \cdot 26^2 \cdot 10^3$ seçenek (Latin alfabesinde $26$ harf varsa).

## Toplama ilkesi

Seçim **ya** birinci gruptan **ya** ikinciden yapılıyorsa (aynı anda değil) seçenekler **toplanır**. Kafede $5$ çorba
**veya** $3$ salata seçilebilir: $5 + 3 = 8$ seçenek. "Ve" çarpma, "veya" toplama demektir.

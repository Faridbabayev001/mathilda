---
title: "Rasyonel üsler"
description: "Kökleri kesirli kuvvet olarak yazmak"
tags: [cebir]
order: 21
---

$8^1 = 8$ ve $8^0 = 1$ olduğunu biliyoruz. Peki $8^{1/3}$ nedir? Üs kurallarının çalışmaya devam etmesini istiyorsak
cevap yalnızca tek olabilir.

## Fikir

$8^{1/3}$'ü üç kez çarparsak üsler toplanır:

$$8^{1/3} \cdot 8^{1/3} \cdot 8^{1/3} = 8^{1/3 + 1/3 + 1/3} = 8^1 = 8$$

Demek ki $8^{1/3}$, küpü $8$ olan sayıdır: $8^{1/3} = \sqrt[3]{8} = 2$.

Videoda $0$'dan $1$'e kadar üs üç eşit adıma bölünür. Her adım değeri aynı sayıyla, $2$ ile çarpar: $1 \to 2 \to 4 \to 8$.

::manim{scene="HalfwayPower"}

## Kural

$$a^{\frac{1}{n}} = \sqrt[n]{a}, \qquad a^{\frac{m}{n}} = \sqrt[n]{a^m} = \left(\sqrt[n]{a}\right)^m$$

## Örnekler

- $9^{1/2} = \sqrt{9} = 3$
- $27^{2/3} = \left(\sqrt[3]{27}\right)^2 = 3^2 = 9$
- $16^{-1/2} = \dfrac{1}{\sqrt{16}} = \dfrac{1}{4}$

Bu yazılışın üstünlüğü, köklerle de olağan üs kurallarıyla çalışabilmemizdir:
$\sqrt{a} \cdot \sqrt[3]{a} = a^{1/2 + 1/3} = a^{5/6}$.

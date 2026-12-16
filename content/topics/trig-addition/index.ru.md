---
title: "Формулы сложения"
description: "Геометрическое доказательство двумя поворотами подряд"
tags: [тригонометрия]
order: 7
---

$\sin(\alpha + \beta)$ вовсе не равен $\sin\alpha + \sin\beta$. Например, $\sin(30^\circ + 60^\circ) = 1$, а
$\sin 30^\circ + \sin 60^\circ \approx 1{,}37$. Верная формула такая:

$$\sin(\alpha + \beta) = \sin\alpha\cos\beta + \cos\alpha\sin\beta$$

## Геометрическое доказательство

Повернём отрезок длины $1$ сначала на $\alpha$, а потом ещё на $\beta$. Высота его конца равна $\sin(\alpha + \beta)$.

1. Построим прямоугольный треугольник с гипотенузой $1$ и углом $\beta$. Его катеты равны $\cos\beta$ и $\sin\beta$;
   катет $\cos\beta$ наклонён под углом $\alpha$.
2. Конец катета $\cos\beta$ находится на высоте $\sin\alpha \cdot \cos\beta$.
3. Катет $\sin\beta$ образует с вертикалью угол $\alpha$, поэтому его вертикальная часть равна $\cos\alpha \cdot \sin\beta$.
4. Сумма двух высот — полная высота конца отрезка.

::manim{scene="SineOfSum"}

## Все формулы

$$\sin(\alpha \pm \beta) = \sin\alpha\cos\beta \pm \cos\alpha\sin\beta$$

$$\cos(\alpha \pm \beta) = \cos\alpha\cos\beta \mp \sin\alpha\sin\beta$$

$$\operatorname{tg}(\alpha \pm \beta) = \frac{\operatorname{tg}\alpha \pm \operatorname{tg}\beta}{1 \mp \operatorname{tg}\alpha\operatorname{tg}\beta}$$

Формулы вычитания получаются из формул сложения заменой $\beta$ на $-\beta$.

## Пример

$$\sin 75^\circ = \sin(45^\circ + 30^\circ) = \frac{\sqrt2}{2}\cdot\frac{\sqrt3}{2} + \frac{\sqrt2}{2}\cdot\frac12 = \frac{\sqrt6 + \sqrt2}{4}$$

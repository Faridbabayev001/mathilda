---
title: "Diskriminant"
description: "D işarəsi kvadrat tənliyin neçə kökü olduğunu deyir"
tags: [cəbr]
order: 15
---

$ax^2 + bx + c = 0$ kvadrat tənliyinin kökləri $y = ax^2 + bx + c$ parabolasının $x$ oxunu **kəsdiyi
nöqtələrdir**. Parabola oxu iki nöqtədə kəsə, ona bir nöqtədə toxuna və ya ondan tamamilə yuxarıda (aşağıda)
qala bilər.

## Diskriminant

Hansı halın baş verdiyini bir ədəd deyir:

$$D = b^2 - 4ac$$

| $D$ | Köklərin sayı | Parabola |
|---|---|---|
| $D > 0$ | $2$ | oxu iki nöqtədə kəsir |
| $D = 0$ | $1$ | oxa toxunur |
| $D < 0$ | $0$ | oxa çatmır |

::manim{scene="ThreeCases"}

Videoda $y = x^2 - 2x + c$ parabolası $c$ dəyişdikcə yuxarı qalxır:

- $c = -3$: $D = 4 + 12 = 16 > 0$, kökləri $-1$ və $3$.
- $c = 1$: $D = 4 - 4 = 0$, tək kök $x = 1$.
- $c = 3$: $D = 4 - 12 = -8 < 0$, həqiqi kök yoxdur.

## Köklər düsturu

$D \ge 0$ olduqda:

$$x = \frac{-b \pm \sqrt{D}}{2a}$$

$\pm$ işarəsi iki kökü verir; $D = 0$ olduqda hər ikisi üst-üstə düşür. $D < 0$ olduqda mənfi ədəddən kvadrat
kök alınmır, buna görə həqiqi kök yoxdur.

---
title: "Kəsilməzlik"
description: "Qələmi qaldırmadan çəkilən qrafik; sıçrayışlar və deşiklər"
tags: [analiz]
order: 3
---

Sadə dillə: funksiyanın qrafikini **qələmi kağızdan qaldırmadan** çəkmək mümkündürsə, funksiya kəsilməzdir.

## Tərif

$f$ funksiyası $a$ nöqtəsində **kəsilməzdir**, əgər

$$\lim_{x \to a} f(x) = f(a)$$

Bu bərabərlik üç şərti birləşdirir: $f(a)$ təyin olunub, limit var və onlar bərabərdir.

::manim{scene="PenAndJumps"}

## Kəsilmə növləri

Videoda üç qrafik var:

1. **Kəsilməz** qrafik: qələm bir dəfəyə keçir.
2. **Sıçrayış**: soldan və sağdan limitlər fərqlidir, qələm yuxarı "tullanmalıdır". Məsələn, taksi qiyməti hər
   kilometrdə birdən artır.
3. **Aradan qaldırıla bilən kəsilmə (deşik)**: limit var, amma $f(a)$ ya yoxdur, ya da başqa yerdədir.
   $\frac{x^2 - 1}{x - 1}$ funksiyası $x = 1$-də belədir.

Bundan başqa funksiya sonsuzluğa da qaça bilər: $\frac{1}{x}$ funksiyası $x = 0$-da kəsilir.

## Kəsilməz funksiyalar

Çoxhədlilər, $\sin x$, $\cos x$, $a^x$ hər yerdə kəsilməzdir. Kəsilməz funksiyaların cəmi, hasili və tərkibi də
kəsilməzdir; nisbəti isə məxrəcin sıfır olmadığı yerlərdə kəsilməzdir.

## Aralıq qiymət teoremi

$f$ $[a;\,b]$ parçasında kəsilməzdirsə və $f(a) < 0 < f(b)$ olarsa, arada elə $c$ var ki, $f(c) = 0$. Qələm aşağıdan
yuxarı qalxırsa, $x$ oxunu mütləq kəsəcək. Tənliklərin köklərini təqribi tapmaq üçün bu fikirdən istifadə olunur.

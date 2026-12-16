---
title: "Ən böyük və ən kiçik qiymət"
description: "Vərəqdən qatlanan qutu və onun həcm əyrisi"
tags: [analiz]
order: 11
---

Törəmənin ən faydalı tətbiqlərindən biri **optimallaşdırmadır**: ən çox, ən az, ən ucuz, ən sərfəli olanı tapmaq.

## Məsələ

Tərəfi $6$ olan kvadrat kartondan qapaqsız qutu düzəldirik: künclərdən tərəfi $x$ olan kvadratlar kəsilir, kənarlar
yuxarı qatlanır. $x$ nə olmalıdır ki, qutunun həcmi ən böyük olsun?

Qutunun oturacağı $6 - 2x$ tərəfli kvadrat, hündürlüyü $x$-dir:

$$V(x) = x\,(6 - 2x)^2, \qquad 0 < x < 3$$

::manim{scene="FoldedBox"}

Videoda $x$ dəyişir və həcm əyrisi çəkilir. Kiçik $x$-də qutu çox alçaq, böyük $x$-də oturacaq çox kiçikdir. Arada
ən yaxşı qiymət var.

## Həll

$$V'(x) = (6 - 2x)^2 - 4x(6 - 2x) = (6 - 2x)(6 - 6x) = 0$$

Kökləri $x = 3$ (qutu yoxdur) və $x = 1$. $x = 1$-də $V'$ işarəsini $+$-dan $-$-ya dəyişir, deməli bu
**maksimumdur**: $V(1) = 1 \cdot 4^2 = 16$.

## Parçada ən böyük və ən kiçik qiymət

Kəsilməz funksiya $[a;\,b]$ parçasında ən böyük və ən kiçik qiymətini ya **kritik nöqtələrdə** ($f' = 0$), ya da
**parçanın uclarında** alır. Ona görə:

1. Parçanın içindəki kritik nöqtələri tapın.
2. Funksiyanın bu nöqtələrdə və uclarda qiymətlərini hesablayın.
3. Onların ən böyüyünü və ən kiçiyini seçin.

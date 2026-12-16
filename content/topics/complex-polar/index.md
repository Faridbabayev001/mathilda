---
title: "Triqonometrik şəkil"
description: "Uzunluq və bucaq; vurduqda bucaqlar toplanır"
tags: [kompleks ədədlər]
order: 5
---

Müstəvidə nöqtəni iki cür vermək olar: $a$ və $b$ koordinatları ilə, ya da başlanğıcdan **məsafə** və həqiqi oxla
**bucaq** ilə. Məsafə modul $r = |z|$, bucaq isə **arqument** $\varphi = \arg z$ adlanır.

$a = r\cos\varphi$ və $b = r\sin\varphi$ olduğundan:

$$z = r(\cos\varphi + i\sin\varphi)$$

Bu, kompleks ədədin **triqonometrik şəklidir**. Geri keçid: $r = \sqrt{a^2 + b^2}$, $\operatorname{tg}\varphi = \dfrac{b}{a}$
(rübü nəzərə almaqla).

Misallar:

$$1 + i = \sqrt{2}\,(\cos 45^\circ + i\sin 45^\circ), \qquad \sqrt{3} + i = 2(\cos 30^\circ + i\sin 30^\circ)$$

## Vurma: modullar vurulur, bucaqlar toplanır

$$r_1(\cos\varphi_1 + i\sin\varphi_1) \cdot r_2(\cos\varphi_2 + i\sin\varphi_2) = r_1 r_2\big(\cos(\varphi_1 + \varphi_2) + i\sin(\varphi_1 + \varphi_2)\big)$$

Bunu yoxlamaq üçün mötərizələri açıb sinus və kosinusun cəm düsturlarını tətbiq etmək kifayətdir.

::manim{scene="AnglesAdd"}

Videoda $z_1$-in uzunluğu $2$, bucağı $30^\circ$, $z_2$-nin uzunluğu $1{,}5$, bucağı $45^\circ$-dir. $z_1$-i $z_2$-yə
vurmaq onu əvvəlcə $45^\circ$ döndərir, sonra $1{,}5$ dəfə uzadır: hasilin uzunluğu $3$, bucağı $75^\circ$ olur.

Bölmədə isə modullar bölünür, bucaqlar çıxılır.

## Muavr düsturu

Ədədi $n$ dəfə özünə vursaq, bucaq $n$ dəfə toplanır:

$$\big(r(\cos\varphi + i\sin\varphi)\big)^n = r^n(\cos n\varphi + i\sin n\varphi)$$

Məsələn, $(1 + i)^8 = (\sqrt{2})^8(\cos 360^\circ + i\sin 360^\circ) = 16$. Mötərizəni səkkiz dəfə açmağa ehtiyac yoxdur.

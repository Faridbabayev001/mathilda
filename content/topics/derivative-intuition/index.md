---
title: "Törəmə intuisiyası"
description: "Kəsən toxunana çevrilir; meyl funksiyası"
tags: [analiz]
order: 4
---

Maşının spidometri **ani sürəti** göstərir. Amma sürət "yol bölünsün zamana"dır, bir anda isə nə yol var, nə zaman.
Törəmə bu ziddiyyəti həll edir.

## Kəsəndən toxunana

$y = f(x)$ qrafikində iki nöqtə götürək: $P$ ($x$-də) və $Q$ ($x + \Delta x$-də). Onlardan keçən **kəsənin** meyli
orta dəyişmə sürətidir:

$$\frac{\Delta y}{\Delta x} = \frac{f(x + \Delta x) - f(x)}{\Delta x}$$

İndi $Q$ nöqtəsini $P$-yə yaxınlaşdıraq ($\Delta x \to 0$). Kəsən fırlanıb **toxunana** çevrilir, onun meyli isə
**törəməyə**:

$$f'(x) = \lim_{\Delta x \to 0} \frac{f(x + \Delta x) - f(x)}{\Delta x}$$

::manim{scene="SecantToTangent"}

Videoda $f(x) = \frac12 x^2$ üçün $x = 1$ nöqtəsində $\Delta x$ kiçildikcə kəsənin meyli $1$-ə yaxınlaşır:
$f'(1) = 1$. Sonra toxunan qrafik boyunca sürüşür və onun meyli aşağıda nöqtə-nöqtə yazılır. Belə alınan yeni
funksiya $f'(x) = x$ törəmədir.

## Törəmənin mənası

- **Həndəsi**: toxunanın meyli. $f' > 0$ olduqda qrafik qalxır, $f' < 0$ olduqda enir.
- **Fiziki**: ani dəyişmə sürəti. Yol $s(t)$-dirsə, sürət $v(t) = s'(t)$-dir.

**Nümunə.** Daş $s(t) = 5t^2$ metr düşür. $t = 2$ s anında sürəti $s'(2) = 10 \cdot 2 = 20$ m/s-dir.

---
title: "Qalıqlar arifmetikası"
description: "Ədədlər saat əqrəbi kimi dövrə vurur"
tags: [ədədlər nəzəriyyəsi]
order: 9
---

Saat $9$-dur. $5$ saatdan sonra saat neçə olacaq? $14$ yox, $2$. Saatda ədədlər $12$-dən sonra yenidən başlayır. Belə
hesab **qalıqlar arifmetikası** (modul üzrə hesab) adlanır.

## Müqayisə

İki ədədin $m$-ə bölünəndə qalıqları eynidirsə, onlar **$m$ moduluna görə müqayisə olunandır**:

$$a \equiv b \pmod m \quad\Longleftrightarrow\quad m \mid a - b$$

::manim{scene="ClockWrap"}

Videoda saatda $12$ mövqe var ($0$-dan $11$-ə qədər):

- $17$ addım bir tam dövr və daha $5$ addımdır: $17 = 1 \cdot 12 + 5$, yəni $17 \equiv 5 \pmod{12}$.
- $9 + 5 = 14 \equiv 2$.
- $5 \cdot 7 = 35 = 2 \cdot 12 + 11 \equiv 11$.

## Qaydalar

Toplama, çıxma və vurmada ədədləri əvvəlcədən qalıqları ilə əvəz etmək olar:

$$a \equiv a',\ b \equiv b' \;\Rightarrow\; a + b \equiv a' + b',\quad a \cdot b \equiv a' \cdot b'$$

**Nümunə.** $7^{100}$-ün son rəqəmi: $7^4 = 2401 \equiv 1 \pmod{10}$, deməli $7^{100} = (7^4)^{25} \equiv 1$. Son rəqəm $1$-dir.

## Həyatda

- Həftənin günləri: mod $7$. Bu gün çərşənbədirsə, $100$ gün sonra ($100 = 14 \cdot 7 + 2$) cümə olacaq.
- Bölünmə əlamətləri: $10 \equiv 1 \pmod 9$ olduğu üçün ədəd rəqəmlər cəminə mod $9$ müqayisə olunandır.
- Bank kartlarının nəzarət rəqəmi və internet şifrələməsi (RSA) qalıqlar üzərində qurulub.

---
title: "Loqarifm"
description: "Neçə dəfə ikiqat artırmaq lazımdır? Üstlü funksiyanın güzgüsü"
tags: [cəbr]
order: 23
---

**Loqarifm** bir sual verir: *əsası neçənci qüvvətə yüksəltməliyik ki, verilən ədəd alınsın?*

$$\log_2 8 = 3, \quad \text{çünki} \quad 2^3 = 8$$

Başqa sözlə, $\log_2 8$ "$1$-dən başlayıb **neçə dəfə ikiqat artırsaq** $8$ alınar" sualının cavabıdır:
$1 \to 2 \to 4 \to 8$, yəni üç dəfə.

## Tərif

$$\log_a b = c \quad\Longleftrightarrow\quad a^c = b \qquad (a > 0,\; a \ne 1,\; b > 0)$$

Nümunələr: $\log_{10} 1000 = 3$, $\log_3 9 = 2$, $\log_2 1 = 0$, $\log_2 \tfrac12 = -1$.

::manim{scene="CountTheDoublings"}

## Qrafik: üstlü funksiyanın güzgüsü

Loqarifm üstlü funksiyanın **tərsidir**. Buna görə $y = \log_2 x$ qrafiki $y = 2^x$ qrafikinin $y = x$ xəttinə
görə əksidir: $(2;\,4)$ nöqtəsi $(4;\,2)$ olur.

- Yalnız $x > 0$ üçün təyin olunub.
- $(1;\,0)$ nöqtəsindən keçir.
- Çox yavaş artır: $\log_2 1024 = 10$.

## Xüsusi loqarifmlər

$\lg x = \log_{10} x$ (onluq loqarifm) və $\ln x = \log_e x$ (natural loqarifm, $e \approx 2{,}718$).

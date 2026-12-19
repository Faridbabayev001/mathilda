---
title: "Logaritma"
description: "Kaç kez ikiye katlamak gerekir? Üstel fonksiyonun aynası"
tags: [cebir]
order: 23
---

**Logaritma** bir soru sorar: *verilen sayıyı elde etmek için tabanı kaçıncı kuvvete yükseltmeliyiz?*

$$\log_2 8 = 3, \quad \text{çünkü} \quad 2^3 = 8$$

Başka bir deyişle $\log_2 8$, "$1$'den başlayıp **kaç kez ikiye katlarsak** $8$ elde ederiz" sorusunun cevabıdır:
$1 \to 2 \to 4 \to 8$, yani üç kez.

## Tanım

$$\log_a b = c \quad\Longleftrightarrow\quad a^c = b \qquad (a > 0,\; a \ne 1,\; b > 0)$$

Örnekler: $\log_{10} 1000 = 3$, $\log_3 9 = 2$, $\log_2 1 = 0$, $\log_2 \tfrac12 = -1$.

::manim{scene="CountTheDoublings"}

## Grafik: üstel fonksiyonun aynası

Logaritma, üstel fonksiyonun **tersidir**. Bu yüzden $y = \log_2 x$ grafiği, $y = 2^x$ grafiğinin $y = x$ doğrusuna
göre yansımasıdır: $(2;\,4)$ noktası $(4;\,2)$ olur.

- Yalnızca $x > 0$ için tanımlıdır.
- $(1;\,0)$ noktasından geçer.
- Çok yavaş artar: $\log_2 1024 = 10$.

## Özel logaritmalar

$\log x = \log_{10} x$ (onluk logaritma) ve $\ln x = \log_e x$ (doğal logaritma, $e \approx 2{,}718$).

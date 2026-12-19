---
title: "Ters fonksiyon"
description: "y = x doğrusuna göre ayna görüntüsü"
tags: [cebir]
order: 19
---

Fonksiyon $x$'ten $y$'ye gider. **Ters fonksiyon** $f^{-1}$ yolu geri döner: $y$'den yeniden $x$'e.

$$f(1) = 3 \quad\Longleftrightarrow\quad f^{-1}(3) = 1$$

## Nasıl bulunur?

$y = 2x + 1$ için $x$'i $y$ cinsinden yazarız:

$$y = 2x + 1 \;\Rightarrow\; x = \frac{y - 1}{2}$$

Sonra harfleri olağan yerlerine geri koyarız: $f^{-1}(x) = \dfrac{x - 1}{2}$.

Kontrol: $f(1) = 3$, $f^{-1}(3) = \frac{3 - 1}{2} = 1$. Birbirlerini "geri alırlar".

## Grafik: ayna

$f$'nin grafiğindeki her $(a;\,b)$ noktası $f^{-1}$'in grafiğinde $(b;\,a)$ olur, koordinatlar yer değiştirir.
Geometrik olarak bu, **$y = x$ doğrusuna göre yansımadır**.

::manim{scene="MirrorInDiagonal"}

## Her fonksiyonun tersi var mıdır?

Hayır. $y = x^2$ fonksiyonu hem $2$'yi hem $-2$'yi $4$'e götürür, bu yüzden $4$'ten geri dönerken hangisini
seçeceğimiz belli değildir. Ters fonksiyon yalnızca her $y$'ye **bir** $x$ karşılık geldiğinde vardır. Örneğin
$x \ge 0$ için $y = x^2$'nin tersi $y = \sqrt{x}$'tir.

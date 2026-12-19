---
title: "Trigonometrik biçim"
description: "Uzunluk ve açı; çarpınca açılar toplanır"
tags: [karmaşık sayılar]
order: 5
---

Düzlemde bir noktayı iki şekilde verebiliriz: $a$ ve $b$ koordinatlarıyla ya da başlangıç noktasına **uzaklık** ve
gerçel eksenle yaptığı **açı** ile. Uzaklık modül $r = |z|$, açı ise **argüman** $\varphi = \arg z$ olarak adlandırılır.

$a = r\cos\varphi$ ve $b = r\sin\varphi$ olduğundan:

$$z = r(\cos\varphi + i\sin\varphi)$$

Bu, karmaşık sayının **trigonometrik (kutupsal) biçimidir**. Geri dönüş: $r = \sqrt{a^2 + b^2}$,
$\tan\varphi = \dfrac{b}{a}$ (bölgeyi hesaba katarak).

Örnekler:

$$1 + i = \sqrt{2}\,(\cos 45^\circ + i\sin 45^\circ), \qquad \sqrt{3} + i = 2(\cos 30^\circ + i\sin 30^\circ)$$

## Çarpma: modüller çarpılır, açılar toplanır

$$r_1(\cos\varphi_1 + i\sin\varphi_1) \cdot r_2(\cos\varphi_2 + i\sin\varphi_2) = r_1 r_2\big(\cos(\varphi_1 + \varphi_2) + i\sin(\varphi_1 + \varphi_2)\big)$$

Bunu kontrol etmek için parantezleri açıp sinüs ve kosinüsün toplam formüllerini uygulamak yeterlidir.

::manim{scene="AnglesAdd"}

Videoda $z_1$'in uzunluğu $2$, açısı $30^\circ$; $z_2$'nin uzunluğu $1{,}5$, açısı $45^\circ$'dir. $z_1$'i $z_2$ ile
çarpmak onu önce $45^\circ$ döndürür, sonra $1{,}5$ katına uzatır: çarpımın uzunluğu $3$, açısı $75^\circ$ olur.

Bölmede ise modüller bölünür, açılar çıkarılır.

## De Moivre formülü

Bir sayıyı kendisiyle $n$ kez çarparsak açı $n$ kez toplanır:

$$\big(r(\cos\varphi + i\sin\varphi)\big)^n = r^n(\cos n\varphi + i\sin n\varphi)$$

Örneğin $(1 + i)^8 = (\sqrt{2})^8(\cos 360^\circ + i\sin 360^\circ) = 16$. Parantezi sekiz kez açmaya gerek yoktur.

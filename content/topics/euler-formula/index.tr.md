---
title: "Euler formülü"
description: "e^{iθ} birim çember üzerinde hareket eder"
tags: [karmaşık sayılar]
order: 6
---

Modülü $1$ olan karmaşık sayılar, merkezi başlangıç noktasında olan **birim çember** üzerindedir:
$\cos\theta + i\sin\theta$. Euler bu ifadeyi üstel fonksiyonla ilişkilendirdi:

$$e^{i\theta} = \cos\theta + i\sin\theta$$

Burada $\theta$ radyanla ölçülür.

::manim{scene="WalkAroundCircle"}

$\theta$ arttıkça $e^{i\theta}$ noktası çember üzerinde saat yönünün tersine hareket eder ve aldığı yayın uzunluğu tam
olarak $\theta$ olur. Noktanın gerçel eksen üzerindeki gölgesi $\cos\theta$, sanal eksen üzerindeki gölgesi ise
$\sin\theta$'dır.

## Özel değerler

$$e^{i\pi/2} = i, \qquad e^{i\pi} = -1, \qquad e^{2\pi i} = 1$$

İkinci eşitliği başka türlü yazarsak ünlü **Euler özdeşliği** elde edilir:

$$e^{i\pi} + 1 = 0$$

Burada matematiğin beş temel sayısı bir araya gelmiştir: $0$, $1$, $\pi$, $e$ ve $i$.

## Neden üstel fonksiyon?

Trigonometrik biçimde çarparken açılar **toplanır**. Üstel fonksiyonda da çarparken üsler toplanır:

$$e^{i\alpha} \cdot e^{i\beta} = e^{i(\alpha + \beta)}$$

Bu eşitliğin iki tarafını açarsak $\cos(\alpha + \beta)$ ve $\sin(\alpha + \beta)$ için toplam formülleri elde edilir.

Daha kesin bir açıklama serilerden gelir. $e^x = 1 + x + \dfrac{x^2}{2!} + \dfrac{x^3}{3!} + \dots$ serisine $x = i\theta$
yazıp $i^2 = -1$ kullanırsak gerçel terimler $\cos\theta$ serisini, sanal terimler ise $\sin\theta$ serisini verir.

## Kısa gösterim

Artık her karmaşık sayı kısaca $z = re^{i\varphi}$ diye yazılabilir. Örneğin $1 + i = \sqrt{2}\,e^{i\pi/4}$. İlginç bir
sonuç: $i = e^{i\pi/2}$ olduğu için $i^i = e^{-\pi/2} \approx 0{,}208$, yani gerçel bir sayıdır.

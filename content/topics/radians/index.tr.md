---
title: "Radyan"
description: "Yarıçap çemberin üzerine bükülür: açının doğal ölçüsü"
tags: [trigonometri]
order: 3
---

Derece tarihsel bir seçimdir: daireyi $360$ parçaya bölmek Babillilerden kalmadır. Matematikte açıları daha doğal bir
birimle, **radyanla** ölçmek kolaydır.

## Tanım

Çemberin yarıçapını alıp çemberin üzerine bükelim. Uzunluğu yarıçapa eşit olan yayı gören merkez açı **1 radyandır**.

::manim{scene="RadiusWrapped"}

Çemberin uzunluğu $2\pi r$ olduğu için üzerine $2\pi \approx 6{,}28$ yarıçap sığar: altı tam yarıçap ve biraz fazlası.
Videoda tam olarak bu görünür. Demek ki:

$$360^\circ = 2\pi, \qquad 180^\circ = \pi, \qquad 1 \text{ rad} = \frac{180^\circ}{\pi} \approx 57{,}3^\circ$$

## Dönüştürme

- Dereceden radyana: $\pi$ ile çarpıp $180$'e bölmek. $60^\circ = \frac{60\pi}{180} = \frac{\pi}{3}$.
- Radyandan dereceye: $180$ ile çarpıp $\pi$'ye bölmek. $\frac{3\pi}{4} = \frac{3 \cdot 180^\circ}{4} = 135^\circ$.

| Derece | $30^\circ$ | $45^\circ$ | $60^\circ$ | $90^\circ$ | $180^\circ$ | $270^\circ$ |
|---|---|---|---|---|---|---|
| Radyan | $\frac{\pi}{6}$ | $\frac{\pi}{4}$ | $\frac{\pi}{3}$ | $\frac{\pi}{2}$ | $\pi$ | $\frac{3\pi}{2}$ |

## Neden radyan?

Radyanla yayın uzunluğu yalnızca $l = r\theta$, daire diliminin alanı ise $S = \frac12 r^2\theta$ olur. Küçük açılar
için $\sin x \approx x$ eşitliği ve türev formülleri de yalnızca radyanla bu kadar sade görünür. Bu yüzden grafiklerde
$x$ ekseni radyanla ölçülür.

---
title: "Sinüs teoremi"
description: "Çevrel çember: kenar, karşı açının sinüsüyle orantılıdır"
tags: [trigonometri]
order: 9
---

Her üçgende kenarlar, karşılarındaki açıların sinüsleriyle orantılıdır:

$$\frac{a}{\sin\alpha} = \frac{b}{\sin\beta} = \frac{c}{\sin\gamma} = 2R$$

Burada $a$, $b$, $c$ kenarlar, $\alpha$, $\beta$, $\gamma$ onların karşısındaki açılar, $R$ ise üçgenin çevrel
çemberinin yarıçapıdır.

## İspat

Üçgenin çevrel çemberini çizelim. $\alpha$ açısı $BC$ yayını gören bir çevre açıdır. Çevre açı, köşesi çember boyunca
hareket ettiğinde değişmez. Bu yüzden $A$ köşesini $BA$ bir **çap** olacak biçimde kaydıralım.

::manim{scene="CircumscribedCircle"}

Çapı gören çevre açı diktir, yani yeni üçgen bir dik üçgendir: hipotenüsü $2R$, $\alpha$ açısının karşısındaki dik
kenar ise $a$'dır. Demek ki:

$$\sin\alpha = \frac{a}{2R} \quad\Longrightarrow\quad \frac{a}{\sin\alpha} = 2R$$

Diğer kenarlar için de aynı akıl yürütme geçerlidir.

## Ne zaman kullanılır?

İki açı ve bir kenar bilindiğinde kalan kenarları bulmak için.

**Örnek.** $a = 10$, $\alpha = 30^\circ$, $\beta = 45^\circ$. O zaman
$b = \frac{a \sin\beta}{\sin\alpha} = \frac{10 \cdot \frac{\sqrt2}{2}}{\frac12} = 10\sqrt2 \approx 14{,}1$, çevrel
çemberin yarıçapı ise $R = \frac{a}{2\sin\alpha} = 10$.

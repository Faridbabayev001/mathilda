---
title: "Koşullu olasılık"
description: "Alan modeli verilen kısma kadar daralır"
tags: [olasılık]
order: 7
---

Bazen ek bilgi olasılığı değiştirir. "$B$ gerçekleşti" bilindiğinde $A$'nın olasılığına **koşullu olasılık** denir ve
$P(A \mid B)$ diye yazılır.

$$P(A \mid B) = \frac{P(A \cap B)}{P(B)}$$

## Alan modeli

Alanı $1$ olan bir kareyi olasılıklara bölelim:

- sol sütun $A$ olayıdır: $P(A) = 0{,}4$;
- $A$'nın içinde $B$'nin payı yarıdır: $0{,}4 \cdot 0{,}5 = 0{,}2$;
- $A$ olmadığında $B$'nin payı dörtte birdir: $0{,}6 \cdot 0{,}25 = 0{,}15$.

::manim{scene="AreaModel"}

$B$'nin gerçekleştiğini biliyoruz. Demek ki $B$'nin dışındaki her şey artık mümkün değil: "dünyamız" $B$ şeridine kadar
daralır. Alanı $0{,}2 + 0{,}15 = 0{,}35$'tir. Bu şeridin $A$'ya düşen kısmı:

$$P(A \mid B) = \frac{0{,}2}{0{,}35} = \frac47 \approx 0{,}57$$

Bilgiden önce $P(A) = 0{,}4$'tü; $B$'yi öğrendikten sonra $A$ daha olası hâle geldi.

## Örnek: test

Bir hastalık insanların $\%1$'inde var. Test hastaların $\%99$'unda pozitif çıkıyor, sağlıklıların da $\%5$'inde yanlışlıkla
pozitif çıkıyor. Test pozitifse kişinin hasta olma olasılığı:

$$\frac{0{,}01 \cdot 0{,}99}{0{,}01 \cdot 0{,}99 + 0{,}99 \cdot 0{,}05} \approx 0{,}17$$

Yalnızca $\%17$! Sağlıklı insanlar çok olduğu için onların yanlış sonuçları hastaların doğru sonuçlarını geride bırakır.
Bu hesaba **Bayes formülü** denir.

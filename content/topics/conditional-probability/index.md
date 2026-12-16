---
title: "Şərti ehtimal"
description: "Sahə modeli verilən hissəyə qədər daralır"
tags: [ehtimal]
order: 7
---

Bəzən əlavə məlumat ehtimalı dəyişir. "$B$ baş verdi" bilinəndə $A$-nın ehtimalı **şərti ehtimal** adlanır və
$P(A \mid B)$ kimi yazılır.

$$P(A \mid B) = \frac{P(A \cap B)}{P(B)}$$

## Sahə modeli

Sahəsi $1$ olan kvadratı ehtimallara bölək:

- sol sütun $A$ hadisəsidir: $P(A) = 0{,}4$;
- $A$ daxilində $B$-nin payı yarıdır: $0{,}4 \cdot 0{,}5 = 0{,}2$;
- $A$ olmayanda $B$-nin payı dörddə birdir: $0{,}6 \cdot 0{,}25 = 0{,}15$.

::manim{scene="AreaModel"}

$B$-nin baş verdiyini bilirik. Deməli, $B$-dən kənar hər şey artıq mümkün deyil: "dünyamız" $B$ zolağına qədər daralır.
Onun sahəsi $0{,}2 + 0{,}15 = 0{,}35$-dir. Bu zolağın $A$-ya düşən hissəsi:

$$P(A \mid B) = \frac{0{,}2}{0{,}35} = \frac47 \approx 0{,}57$$

Məlumatdan əvvəl $P(A) = 0{,}4$ idi; $B$-ni bildikdən sonra $A$ daha ehtimallı oldu.

## Nümunə: test

Xəstəlik insanların $1\%$-ində var. Test xəstələrin $99\%$-ində müsbət çıxır, sağlamların isə $5\%$-ində də səhvən
müsbət çıxır. Test müsbətdirsə, insanın xəstə olması ehtimalı:

$$\frac{0{,}01 \cdot 0{,}99}{0{,}01 \cdot 0{,}99 + 0{,}99 \cdot 0{,}05} \approx 0{,}17$$

Cəmi $17\%$! Sağlam insanlar çox olduğu üçün onların səhv nəticələri xəstələrin düzgün nəticələrini üstələyir. Bu
hesablama **Bayes düsturu** adlanır.

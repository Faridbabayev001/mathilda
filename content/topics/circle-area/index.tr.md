---
title: "Dairenin alanı"
description: "Dilimler dikdörtgene dönüşür"
tags: [geometri]
order: 21
---

Dairenin alanını bulmak için onu tanıdık bir şekle — bir **dikdörtgene** — çevirelim.

## Pizza yöntemi

1. Daireyi çok sayıda eş **daire dilimine** (pizza dilimine) bölelim.
2. Dilimleri bir sıraya dizelim: biri ucu yukarı, sonraki ucu aşağı.
3. Ortaya çıkan şekil yaklaşık olarak bir **dikdörtgendir**:
   - yüksekliği yarıçaptır: $r$;
   - genişliği çember uzunluğunun yarısıdır: $\frac{2\pi r}{2} = \pi r$ (yayların yarısı altta, yarısı üstte).

Dilim sayısı arttıkça şekil dikdörtgene daha çok benzer. Demek ki:

$$S = \pi r \cdot r = \pi r^2$$

::manim{scene="SectorsToRectangle"}

## Örnekler

- $r = 3$: $S = 9\pi \approx 28{,}3$.
- Çapı $10$ cm olan pizza: $r = 5$, $S = 25\pi \approx 78{,}5$ cm².

## Dikkat

Yarıçap $2$ katına çıkınca alan $4$ katına çıkar. Çapı $30$ cm olan pizza, çapı $20$ cm olandan $1{,}5$ kat değil
$2{,}25$ kat büyüktür.

**Daire diliminin** alanı açısıyla orantılıdır: $S = \pi r^2 \cdot \frac{\alpha}{360^\circ}$.

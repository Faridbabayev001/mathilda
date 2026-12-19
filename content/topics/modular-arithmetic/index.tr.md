---
title: "Modüler aritmetik"
description: "Sayılar saat ibresi gibi döner"
tags: [sayılar teorisi]
order: 9
---

Saat $9$. $5$ saat sonra saat kaç olur? $14$ değil, $2$. Saatte sayılar $12$'den sonra yeniden başlar. Bu tür hesaba
**modüler aritmetik** (mod alma) denir.

## Denklik

İki sayının $m$'ye bölündüğünde kalanları aynıysa bunlar **$m$ modülüne göre denktir**:

$$a \equiv b \pmod m \quad\Longleftrightarrow\quad m \mid a - b$$

::manim{scene="ClockWrap"}

Videoda saatte $12$ konum vardır ($0$'dan $11$'e kadar):

- $17$ adım bir tam tur ve $5$ adım daha demektir: $17 = 1 \cdot 12 + 5$, yani $17 \equiv 5 \pmod{12}$.
- $9 + 5 = 14 \equiv 2$.
- $5 \cdot 7 = 35 = 2 \cdot 12 + 11 \equiv 11$.

## Kurallar

Toplama, çıkarma ve çarpmada sayıları önceden kalanlarıyla değiştirebiliriz:

$$a \equiv a',\ b \equiv b' \;\Rightarrow\; a + b \equiv a' + b',\quad a \cdot b \equiv a' \cdot b'$$

**Örnek.** $7^{100}$'ün son rakamı: $7^4 = 2401 \equiv 1 \pmod{10}$, demek ki $7^{100} = (7^4)^{25} \equiv 1$. Son
rakam $1$'dir.

## Hayatta

- Haftanın günleri: mod $7$. Bugün çarşamba ise $100$ gün sonra ($100 = 14 \cdot 7 + 2$) cuma olur.
- Bölünebilme kuralları: $10 \equiv 1 \pmod 9$ olduğu için bir sayı, rakamları toplamına mod $9$ denktir.
- Banka kartlarının kontrol basamağı ve internet şifrelemesi (RSA) kalanlar üzerine kuruludur.

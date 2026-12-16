---
title: "Ehtimal nədir"
description: "Pul atışları 1/2-yə yaxınlaşır"
tags: [ehtimal]
order: 4
---

Pulu atanda gerb düşəcəyini əvvəlcədən bilmirik. Amma çox atsaq, bir qanunauyğunluq görünür: təxminən yarısı gerb
olur. **Ehtimal** hadisənin nə dərəcədə mümkün olduğunu $0$ ilə $1$ arasında ədədlə ifadə edir.

- $P = 0$: hadisə mümkün deyil (zərdə $7$ düşməsi);
- $P = 1$: hadisə mütləqdir (zərdə $7$-dən kiçik ədəd düşməsi);
- $P = \frac12$: eyni dərəcədə mümkün də, mümkün olmayan da (pulda gerb).

## Nisbi tezlik

Təcrübəni $n$ dəfə təkrarlayaq və hadisənin $k$ dəfə baş verdiyini sayaq. $\frac{k}{n}$ nisbəti **nisbi tezlikdir**.

::manim{scene="CoinFlips"}

Videoda pul $400$ dəfə atılır. İlk $10$ atışda gerb $7$ dəfə düşür: nisbət $0{,}7$-dir, $\frac12$-dən xeyli uzaqdır.
Atışlar artdıqca əyri sakitləşir və $\frac12$ ətrafında qalır. Ehtimal bu stabilləşən qiymətdir.

## Əks hadisə

Hadisənin baş verməməsi ehtimalı:

$$P(\bar A) = 1 - P(A)$$

Məsələn, hava proqnozunda yağış ehtimalı $30\%$-dirsə, yağış olmaması ehtimalı $70\%$-dir.

## Ehtimal və proqnoz

Ehtimal ayrıca bir təcrübənin nəticəsini demir: $\frac12$ ehtimalı növbəti atışda gerb düşəcəyini vəd etmir. O, çox
sayda təkrarda nə baş verəcəyini deyir. Pul "yaddaşa" malik deyil: ardıcıl $7$ gerbdən sonra da növbəti atışda gerb
ehtimalı $\frac12$-dir.

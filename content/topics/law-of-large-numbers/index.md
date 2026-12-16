---
title: "Böyük ədədlər qanunu"
description: "Cari orta qiymət sabitləşir"
tags: [ehtimal]
order: 8
---

Zər atıb xalları yazaq və hər addımda indiyə qədərki **orta qiyməti** hesablayaq. Əvvəlcə o, çox dəyişir. Amma atışlar
artdıqca orta qiymət sakitləşir və bir ədədə yaxınlaşır.

::manim{scene="RunningAverage"}

Bu ədəd **riyazi gözləmədir**, yəni nəticələrin ehtimallarla çəkili ortasıdır:

$$E = 1 \cdot \tfrac16 + 2 \cdot \tfrac16 + \ldots + 6 \cdot \tfrac16 = \frac{1 + 2 + 3 + 4 + 5 + 6}{6} = 3{,}5$$

Videoda $10$ atışdan sonra orta qiymət $2{,}8$, $100$ atışdan sonra $3{,}65$, $600$ atışdan sonra isə $3{,}47$ olur.
Daha üç təcrübə də başqa yollarla, amma eyni yerə gəlir.

## Qanun

Təcrübə çox dəfə asılı olmadan təkrarlananda nəticələrin orta qiyməti riyazi gözləməyə yaxınlaşır. Eyni qayda nisbi
tezliyə də aiddir: pulda gerbin payı $\frac12$-yə yaxınlaşır.

## Nə demir?

Qanun "kompensasiya" vəd etmir. Çox $6$ düşübsə, zər bundan sonra az $6$ verməyə "çalışmır". Orta qiymət ona görə
yaxınlaşır ki, yeni atışlar köhnə kənarlaşmaları **sulandırır**, onları düzəltmir. Bu səhv fikir "oyunçunun yanılması"
adlanır.

## Harada işləyir?

Sığorta şirkətləri bir insanın başına nə gələcəyini bilmir, amma minlərlə müştəri üçün orta zərəri dəqiq proqnozlaşdırır.
Kazinonun bir oyunda uduzması mümkündür, amma milyonlarla oyunda qazancı demək olar ki, zəmanətlidir.

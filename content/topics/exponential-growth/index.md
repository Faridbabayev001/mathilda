---
title: "Eksponensial artım və sönmə"
description: "Dəyişmə sürəti miqdarla mütənasibdir"
tags: [diferensial tənliklər]
order: 2
---

Bir çox prosesdə miqdar nə qədər çoxdursa, o qədər sürətlə dəyişir. Bakteriya çox olduqca hər dəqiqə daha çox
bakteriya yaranır; radioaktiv atom çox olduqca hər saniyə daha çoxu parçalanır. Bu, ən sadə diferensial tənlikdir:

$$y' = ky$$

Burada $k$ sabit ədəddir: $k > 0$ olanda artım, $k < 0$ olanda sönmə (azalma) baş verir.

## Həll

Törəməsi özünə mütənasib olan funksiya üstlü funksiyadır:

$$y = y_0\, e^{kt}$$

Burada $y_0 = y(0)$ başlanğıc miqdardır. Yoxlama: $y' = k \cdot y_0 e^{kt} = ky$.

::manim{scene="RateProportional"}

Videoda $k \approx 0{,}35$. Nöqtə əyri boyunca hərəkət etdikcə hündürlük də, toxunanın meyli də dəyişir, amma
onların nisbəti $\dfrac{y'}{y}$ həmişə $0{,}35$ qalır. Nəticədə $y$ hər $2$ vahid zamanda ikiqat artır:
$1 \to 2 \to 4 \to 8$. $k$-nın işarəsini dəyişsək, əyri güzgü əksi kimi enir və hər $2$ vahiddə yarıya düşür.

## İkiqat artma və yarımparçalanma müddəti

$e^{kT} = 2$ şərtindən ikiqat artma müddəti alınır:

$$T = \frac{\ln 2}{k} \approx \frac{0{,}69}{k}$$

Sönmədə eyni müddət **yarımparçalanma dövrü** adlanır: miqdar hər dəfə yarıya düşür.

## Misallar

- **Bakteriyalar.** Sayı hər $20$ dəqiqədə ikiqat artırsa, $2$ saatda $2^6 = 64$ dəfə artır.
- **Radiokarbon üsulu.** Karbon-$14$-ün yarımparçalanma dövrü təxminən $5730$ ildir. Qalıqda onun yalnız $\dfrac{1}{4}$-ü
  qalıbsa, təxminən $2 \cdot 5730 = 11\,460$ il keçib.
- **Faiz.** İllik $5\%$ fasiləsiz artımda $y' = 0{,}05y$, pul $\dfrac{0{,}69}{0{,}05} \approx 14$ ildə ikiqat artır.
- **Soyuma.** Çayın temperaturu ilə otaq temperaturu arasındakı fərq eksponensial olaraq azalır.

Real həyatda artım sonsuz davam etmir: resurslar tükənir və artım yavaşıyır. Bunu daha mürəkkəb (logistik) tənliklər
təsvir edir.

---
title: "Harmonik ossilyator"
description: "Yay və onun sinusoidası"
tags: [diferensial tənliklər]
order: 3
---

Yaya bağlanmış yükü tarazlıq vəziyyətindən çəkib buraxsaq, o, yuxarı-aşağı rəqs edəcək. Bu hərəkəti iki qanun
müəyyən edir:

- **Huk qanunu:** yay yükü tarazlığa doğru dartır, qüvvə yerdəyişmə ilə mütənasibdir: $F = -kx$;
- **Nyutonun ikinci qanunu:** $F = ma$, təcil isə yerdəyişmənin ikinci törəməsidir: $a = x''$.

Birlikdə:

$$m x'' = -kx \qquad \text{və ya} \qquad x'' = -\omega^2 x, \quad \omega = \sqrt{\frac{k}{m}}$$

Burada $x$ yükün tarazlıqdan yerdəyişməsi, $k$ yayın sərtliyi, $m$ yükün kütləsidir.

## Həll

İkinci törəməsi özünün əks işarəlisi olan funksiyalar sinus və kosinusdur. Yük ən yuxarı nöqtədən buraxılırsa:

$$x = A\cos\omega t$$

$A$ **amplituddur** (ən böyük yerdəyişmə). Yoxlama: $x'' = -\omega^2 A\cos\omega t = -\omega^2 x$.

::manim{scene="SpringAndWave"}

Videoda yük rəqs etdikcə onun hündürlüyü zamana görə qeyd olunur və kosinusoida alınır. Çəhrayı ox qüvvədir: yük
tarazlıqdan nə qədər uzaqdırsa, onu geri dartan qüvvə də o qədər böyükdür, tarazlıq nöqtəsində isə sıfırdır.

## Rəqs dövrü

Bir tam rəqsin müddəti:

$$T = \frac{2\pi}{\omega} = 2\pi\sqrt{\frac{m}{k}}$$

Maraqlıdır ki, dövr **amplituddan asılı deyil**: yükü az da çəksək, çox da çəksək, rəqs eyni vaxt aparır.
Kütləni $4$ dəfə artırsaq, dövr $2$ dəfə uzanır. Məsələn, $m = 0{,}5$ kq və $k = 50$ N/m olduqda $\omega = 10$ və
$T \approx 0{,}63$ s.

## Enerji

Rəqs zamanı enerji bir formadan digərinə keçir: ən kənar nöqtələrdə yük dayanır və bütün enerji yayın gərilməsindədir,
tarazlıqdan keçəndə isə yük ən sürətlidir və enerji hərəkət enerjisinə çevrilir.

## Harada rast gəlinir?

Kiçik bucaqlarla yellənən riyazi rəqqas da eyni tənliyə tabedir: $T = 2\pi\sqrt{\dfrac{l}{g}}$, uzunluğu $1$ m olan
rəqqas üçün $T \approx 2$ s. Saat mexanizmləri, səs dalğaları, elektrik dövrələrindəki rəqslər və molekulların
titrəyişi də harmonik ossilyatorla təsvir olunur.

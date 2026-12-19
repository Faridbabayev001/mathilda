---
title: "Mantık"
description: "Doğruluk tabloları"
tags: [ayrık matematik]
order: 7
---

Matematiksel mantıkta **önerme**, ya doğru ($1$) ya da yanlış ($0$) olan bir cümledir. "$7$ asal sayıdır" doğrudur,
"$2 > 5$" yanlıştır. Önermeler bağlaçlarla birleştirilir ve bileşik önermenin doğruluğu bir **doğruluk tablosuyla**
belirlenir.

::manim{scene="TruthTables"}

## Temel işlemler

- **Değil** $\lnot A$ ("$A$ değil"): $A$ doğruysa yanlış, yanlışsa doğrudur.
- **Ve** $A \land B$ ("$A$ ve $B$"): yalnızca ikisi de doğru olduğunda doğrudur.
- **Veya** $A \lor B$ ("$A$ veya $B$"): en az biri doğru olduğunda doğrudur.
- **İse** $A \Rightarrow B$ ("$A$ ise $B$"): yalnızca $A$ doğru, $B$ yanlış olduğunda yanlıştır.

"İse" bağlacının son iki satırı şaşırtıcı görünebilir: $A$ yanlışsa $A \Rightarrow B$ doğru sayılır. "Yağmur yağarsa
şemsiye alacağım" sözü yağmur yağmayan bir günde bozulmaz.

## De Morgan kuralları

$$\lnot(A \land B) \equiv \lnot A \lor \lnot B, \qquad \lnot(A \lor B) \equiv \lnot A \land \lnot B$$

"Hem sıcak hem güneşli değil" = "ya sıcak değil ya güneşli değil". Bunu tabloda satır satır kontrol edebiliriz.

## Nerede gerekir?

- İspatlarda: $A \Rightarrow B$ ile $\lnot B \Rightarrow \lnot A$ denktir (olmayana ergi yöntemi buna dayanır).
- Bilgisayarlarda: işlemci milyarlarca "ve", "veya", "değil" kapısından oluşur.
- Programlamada: `if` koşulları tam olarak bu tür ifadelerdir.

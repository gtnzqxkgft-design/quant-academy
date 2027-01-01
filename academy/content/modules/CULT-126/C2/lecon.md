## Des facteurs et des machines {#S1}

:::presentation
Tu as quatre heures pour apprendre. Un seul dimanche, ou huit petites séances ? Ce chapitre répond avec des facteurs qui tapent à la machine, des mots étrangers gardés pendant neuf ans, et 787 élèves à qui l'on a mélangé les exercices. À la fin, tu sauras poser des dates sur un calendrier, et quoi faire le jour où tu en rates une.
:::

:::objectifs
- Couper un temps de travail en séances.
- Choisir un écart selon la date du test.
- Mélanger des exercices, et accepter les erreurs du premier soir.
- Écrire un calendrier de révision que l'on peut tenir.
:::

## Une heure, pas quatre {#S2}

:::definition id=def-etaler titre="Étaler"
Faire **le même temps de travail**, coupé en **plusieurs jours**. Le total ne change pas. Ce qui change, c'est le résultat, et la date à laquelle on finit.
:::

:::methode titre="Couper un temps en séances"
1. Écris le temps total, en minutes.
2. Choisis une durée que tu tiens sans regarder l'heure : 15, 20 ou 30 minutes.
3. Partage le total par cette durée.
4. Mets une seule séance par jour pour la même matière.
:::

:::exemple titre="La salle des facteurs"
Quatre groupes apprennent à taper : une ou deux séances par jour, d'une ou de deux heures. Le groupe à une heure par jour apprend le mieux par heure passée. Le groupe à deux fois deux heures, le moins bien. Faut-il choisir une heure par jour dans tous les cas ?

--- solution ---

Pas si la machine doit servir lundi. Le groupe d'une heure finit plus tard. Mais si l'on a le temps, chaque heure rapporte davantage. Un compte rendu ajoute que ces facteurs-là étaient les moins contents. C'est un récit de seconde main, et il est utile : une méthode efficace peut donner l'impression de ne pas avancer.
:::

:::attention
Étaler ne veut pas dire travailler plus. Si ton plan ajoute des heures, c'est un autre plan.
:::

:::point id=P1 type=nombre unite="séances" reponse="9"
Tu as 6 heures pour apprendre un chapitre. Tu fais des séances de 40 minutes. Combien de séances ?
:::

## Combien de jours entre deux ? {#S3}

:::definition id=def-ecart titre="L'écart"
Le **nombre de jours entre deux révisions** de la même chose. Il se choisit d'après la **date du test** : plus le test est loin, plus l'écart est long.
:::

:::exemple titre="Neuf ans avec des fiches"
Quatre personnes apprennent 300 paires de mots étrangers et les révisent pendant des années. Vingt-six séances tous les 14 jours donnent à peu près le même résultat que treize séances tous les 56 jours. Que peut-on en conclure ?

--- solution ---

$26 \times 14 = 364$ jours, et $13 \times 56 = 728$ jours. On travaille deux fois moins, sur deux fois plus de temps. Quatre personnes, c'est très peu. Mais une analyse qui réunit 839 mesures va dans le même sens : espacer aide. La direction est solide. Le réglage exact, lui, dépend de ce que l'on apprend.
:::

:::python
```python
reste = 30
part = 20
ecart = reste * part // 100
print(ecart)
print(list(range(0, reste, ecart)))
```
```sortie
6
[0, 6, 12, 18, 24]
```
:::

:::attention
Une étude donne un repère : 20 à 40 % du délai pour un test dans une semaine, 5 à 10 % pour un test dans un an. C'est un point de départ. Si tu as tout oublié, raccourcis. Si tout revient sans effort, allonge.
:::

:::point id=P2 type=nombre unite="jours" reponse="8"
Ton test est dans 40 jours. Tu choisis un écart de 20 % de ce délai. Combien de jours entre deux séances ?
:::

## Mélanger les exercices {#S4}

:::definition id=def-melanger titre="Mélanger"
**Alterner plusieurs types** d'exercices **déjà appris**, au lieu de finir un type avant de passer au suivant. Il faut alors **choisir la méthode** à chaque fois.
:::

:::exemple titre="787 élèves, 54 classes"
Toutes les classes font les mêmes exercices de maths. Pour les unes, ils sont rangés par type ; pour les autres, mélangés. Au test surprise, les premières réussissent 38 % des exercices, les secondes 61 %. Pourquoi un tel écart ?

--- solution ---

$61 - 38 = 23$ points. Quand les exercices sont rangés, le titre de la page donne la méthode, et l'on répète un geste. Quand ils sont mélangés, il faut d'abord reconnaître le problème. C'est exactement ce que le test demande. L'étude porte sur un seul district et sur les maths : ailleurs, l'écart peut être différent.
:::

:::attention
On mélange après avoir appris, pas à la place. Et le premier soir mélangé donne souvent plus d'erreurs. C'est le travail qui se fait.
:::

:::point id=P3 type=nombre unite="exercices" reponse="12"
Tu as 3 chapitres, et 16 exercices pour chacun. Tu mélanges tout en 4 séances égales. Combien d'exercices par séance ?
:::

## Poser les dates {#S5}

:::definition id=def-calendrier titre="Un calendrier de révision"
Une **liste de dates**, avec pour chacune **une action que l'on peut finir** : « mardi, dix questions sur le chapitre 2 ». Il prévoit aussi quoi faire quand une séance saute.
:::

:::propriete id=prop-jours titre="Un jour sur combien ?"
Avec $a$ jours devant soi et $n$ séances espacées régulièrement, la première ce soir, on travaille tous les $a \div n$ jours, et la dernière séance tombe avant le test.
:::

:::demonstration de=prop-jours
Note $k = a \div n$ l'écart. Les séances tombent aux jours $0$, $k$, $2k$, et ainsi de suite. La séance numéro $n$ tombe au jour $(n - 1) \times k$. Or $(n - 1) \times k = n \times k - k = a - k$. C'est $k$ jours avant le test. Il reste donc un écart entier entre la dernière séance et le test, et toutes les autres tombent plus tôt.
:::

:::exemple titre="Trois heures pour dans dix-huit jours"
Un élève fictif a un contrôle dans 18 jours. Il dispose de 3 heures, en séances de 20 minutes. Il rate la quatrième. Que devient son plan ?

--- solution ---

$3 \times 60 \div 20 = 9$ séances, et $18 \div 9 = 2$ jours. Les dates sont les jours 0, 2, 4, 6, 8, 10, 12, 14 et 16. La quatrième tombe au jour 6. Il la fait au jour 7, et il garde le reste. Huit séances à l'heure et une en retard, c'est un très bon plan. Un plan neuf et vide n'en est pas un.
:::

:::attention
Ne rattrape pas quatre séances en une soirée. Tu referais le groupe des quatre heures, avec moins de facteurs autour de toi.
:::

:::point id=P4 type=nombre unite="jours" reponse="5"
Un test dans 30 jours. Tu as 2 heures, en séances de 20 minutes. Une séance tous les combien de jours ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Un mot par jour, sur un bol"
Mon père partait à cinq heures du matin. Il avait cinquante-deux ans, et il ne savait pas lire. Un soir, il m'a demandé un mot. Un seul. J'avais neuf ans. J'ai écrit « pain » sur un papier, et je l'ai posé sur son bol. Le lendemain, il y avait « pain » recopié au-dessous, avec des lettres qui tenaient mal debout. J'ai écrit « clé ». Puis « mercredi ». Cela prenait deux minutes, et il ne fallait pas que mes frères le sachent. Combien de mots cela fait-il, en un an ?

--- solution ---

Un peu moins de trois cents. Il faut retirer les dimanches, et les matins où il dessinait à la place, parce que le mot était parti dans la nuit. Ceux-là, je les redonnais trois jours plus tard, sans rien dire. Nous avons continué jusqu'au lycée. Le jour de mon mariage, il s'est levé, avec une feuille. Il lisait avec le doigt, et il s'arrêtait à chaque ligne. Les gens pensaient qu'il était ému. Je connaissais tous les mots. J'entendais le bol, et la porte que l'on ferme doucement à cinq heures. À la fin, il y en avait un que je ne lui avais pas donné. Il l'avait appris tout seul.
:::

## Récapitulatif {#S7}

:::resume
Le même temps de travail rapporte plus quand on le coupe en plusieurs jours. L'écart entre deux séances se choisit d'après la date du test, ni trop court ni trop long. Mélange les types d'exercices déjà appris : tu t'entraînes à choisir. Pose la première séance ce soir, et décale celles que tu rates.
:::

:::references
- [baddeley-longman-1978] couvre : les facteurs qui apprennent à taper.
- [bahrick-1993] couvre : les 300 paires de mots et les deux rythmes.
- [cepeda-2006-espacement] couvre : 839 mesures de l'effet d'espacer.
- [cepeda-2008] couvre : l'écart selon la date du test.
- [rohrer-2020] couvre : les exercices de maths mélangés.
:::

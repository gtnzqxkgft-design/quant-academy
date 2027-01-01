## Le match, et les deux lecteurs {#S1}

:::presentation
Tu as lu la page, et tu ne peux rien en dire. Ce chapitre propose trois gestes : préparer un peu le sujet, lire puis redire à voix haute, et revenir là où tu as calé. On y verra de mauvais lecteurs battre des bons, un savant de 1377 qui conseille trois passages, et pourquoi les promesses de lecture rapide ne tiennent pas.
:::

:::objectifs
- Préparer un texte en cherchant quelques mots du sujet.
- Lire, redire et relire, et en prévoir le temps.
- Calculer une durée de lecture, et juger une promesse de vitesse.
- Redire un texte avec ses mots, et repérer ce que l'on a inventé.
:::

## Ce que tu sais déjà {#S2}

:::definition id=def-appui titre="Les connaissances d'appui"
**Ce que tu sais déjà du sujet** avant de lire : des mots, des règles, une image. Le texte s'y accroche. Sans elles, tu lis les phrases et tu perds l'histoire.
:::

:::methode titre="Cinq minutes avant un texte difficile"
1. Lis le titre et les intertitres.
2. Choisis les trois mots qui te bloquent.
3. Cherche leur sens, et un schéma.
4. Écris ce que tu t'attends à trouver.
5. Commence à lire.
:::

:::exemple titre="Le récit du baseball"
64 élèves lisent le récit d'un match, noté sur 40. De faibles lecteurs qui connaissent ce sport obtiennent 27 en moyenne. De bons lecteurs qui ne le connaissent pas obtiennent 19. Que faut-il en retenir ?

--- solution ---

$27 \div 40 = 67{,}5$ % contre $19 \div 40 = 47{,}5$ %. Connaître le sujet a compté davantage que bien lire. L'étude est petite, et elle ne porte que sur un sport. Elle est racontée ici par une fondation qui défend cette idée. L'idée elle-même se vérifie facilement : ouvre la notice d'un métier que tu ne connais pas.
:::

:::attention
Ne pas comprendre un texte ne dit rien de ton intelligence. Cela dit souvent qu'il te manque une demi-page que l'auteur croyait connue de tous.
:::

:::point id=P1 type=nombre unite="%" reponse="25"
Un texte fictif est noté sur 40. Ceux qui connaissent le sujet ont 28. Les autres ont 18. Quel est l'écart, en pour cent du total ?
:::

## Lire, redire, relire {#S3}

:::definition id=def-redire titre="Lire, redire, relire"
On **lit** la page une fois. On la **ferme**, et on **dit à voix haute** tout ce dont on se souvient. Puis on la **relit**, en s'arrêtant là où l'on a calé.
:::

:::exemple titre="Trois façons de préparer un texte"
Une étude de 2009 compare trois groupes : ceux qui relisent, ceux qui prennent des notes, ceux qui lisent, redisent et relisent. Le troisième groupe se souvient de plus d'idées, tout de suite et une semaine après. Est-ce la meilleure méthode pour tout ?

--- solution ---

Pas pour tout. Pour les questions où il fallait déduire une chose que le texte ne dit pas, elle faisait aussi bien que les notes, et pas mieux. On l'utilise donc pour retenir. Pour raisonner, on ajoute des questions : pourquoi, et que se passerait-il si ?
:::

:::attention
« Trois passages » n'est pas un nombre magique. Ibn Khaldoun le conseillait en 1377, du général au détail. Nous n'avons pas trouvé d'étude qui prouve que trois vaut mieux que deux. Ce qui est mesuré, c'est l'intérêt de redire.
:::

:::point id=P2 type=nombre unite="min" reponse="7"
Une page de 500 mots. Tu lis 250 mots par minute. Tu la lis, tu la redis pendant 3 minutes, et tu la relis. Combien de minutes en tout ?
:::

## À quelle vitesse ? {#S4}

:::definition id=def-vitesse titre="La vitesse de lecture"
Le **nombre de mots lus par minute, en comprenant**. La moyenne mesurée chez l'adulte est de 238 mots par minute pour un texte d'information en anglais, et de 260 pour un roman.
:::

:::propriete id=prop-yeux titre="Ce que les yeux peuvent faire gagner"
Si les mouvements des yeux prennent une part $p$ du temps, les supprimer tout à fait multiplierait la vitesse par $\frac{1}{1 - p}$, et pas davantage.
:::

:::demonstration de=prop-yeux
Note $t$ le temps de lecture d'un texte. Les mouvements prennent $p \times t$. Le reste prend $(1 - p) \times t$. Si les mouvements ne prenaient plus aucun temps, il resterait $(1 - p) \times t$. La vitesse serait donc multipliée par $t \div ((1 - p) \times t) = \frac{1}{1 - p}$. Avec $p = 0{,}1$, cela donne $1 \div 0{,}9$, environ $1{,}11$ : un dixième de plus, et non le double.
:::

:::python
```python
mots = 250
yeux = 0.1
sans = mots / (1 - yeux)
print(round(sans))
```
```sortie
278
```
:::

:::exemple titre="La promesse des 750 mots"
Une application fictive promet de passer de 250 à 750 mots par minute en entraînant les yeux, sans rien perdre. Peut-on la croire ?

--- solution ---

Les mouvements des yeux prennent un dixième du temps au plus. Même sans eux, on n'irait qu'à environ 278 mots par minute. Le reste, c'est le temps de comprendre. Des chercheurs qui ont réuni ces travaux jugent improbable de doubler ou de tripler sa vitesse sans perte. On peut parcourir un texte vite, pour y trouver une date. C'est utile, et cela s'appelle chercher.
:::

:::attention
238 est une moyenne, pas une note. Tu liras plus lentement un texte difficile, et c'est une bonne nouvelle : quelque chose se passe.
:::

:::point id=P3 type=nombre unite="jours" reponse="5"
Un livre de 54 000 mots. Tu lis 240 mots par minute, 45 minutes par jour. En combien de jours le finis-tu ?
:::

## Avec tes mots {#S5}

:::definition id=def-mots titre="Redire avec ses mots"
Dire **la même idée** avec d'autres phrases. Une règle simple : ne pas reprendre **trois mots de suite** du texte. C'est une règle de ce cours, pour t'obliger à passer par le sens.
:::

:::exemple titre="Le lac qui n'existait pas"
Un texte fictif contient 50 idées. Un élève le redit : 21 idées justes, et 5 qui n'y étaient pas, dont un lac. Il est très sûr du lac. Que doit-il faire ?

--- solution ---

Rouvrir le texte. $21 \div 50 = 42$ % : c'est une bonne première redite. Le lac, lui, ne vient pas de la page. On complète souvent un récit avec ce que l'on connaît déjà, sans s'en rendre compte. Se sentir sûr n'aide pas à trier. La page, si.
:::

:::attention
Redire sans vérifier, c'est apprendre aussi ses erreurs. La troisième étape n'est pas facultative.
:::

:::point id=P4 type=nombre unite="%" reponse="65"
Un texte contient 20 idées. Tu le redis : 13 idées justes, et 3 qui n'y étaient pas. Quelle part du texte as-tu retrouvée, en pour cent ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le film, et l'éléphant"
Mon frère est resté quatre mois à l'hôpital. Il avait sept ans, et moi dix. Il y avait un film que tous les enfants allaient voir, et il ne pouvait pas sortir. On m'y a envoyé, pour que je le lui raconte. Je suis arrivé dans sa chambre, j'ai commencé, et au bout de trois minutes je ne savais plus. Il attendait. Il avait éteint sa lampe, pour faire comme au cinéma. Que fallait-il faire ?

--- solution ---

Y retourner. J'y suis retourné le lendemain, avec les yeux grands ouverts. Je me répétais chaque scène dans le bus. Je lui ai tout raconté, avec les bruits. Il a redemandé la fin, puis il a redemandé le début. Cela a duré des semaines, et chaque soir il y avait un peu plus de choses dans ce film. Il a guéri. À trente ans, il l'a enfin vu, chez lui, et il m'a appelé. « Il manque l'éléphant », a-t-il dit. Il n'y a pas d'éléphant. Il n'y en a jamais eu. Un soir, il avait eu de la fièvre, et il me fallait quelque chose de grand. « Ils ont dû le couper », ai-je répondu. Il a réfléchi. « Le tien était mieux. »
:::

## Récapitulatif {#S7}

:::resume
On comprend un texte avec ce que l'on sait déjà : apprends quelques mots du sujet avant de lire. Lis, ferme, redis à voix haute, puis relis là où tu as calé. Aller deux fois plus vite sans rien perdre est improbable. Redis avec tes mots, et vérifie : on invente sans le savoir.
:::

:::references
- [recht-leslie-1988] couvre : le récit du match de baseball.
- [mcdaniel-2009] couvre : lire, redire, relire, et sa limite.
- [ibn-khaldoun-education] couvre : les trois passages, du général au détail.
- [brysbaert-2019] couvre : la vitesse moyenne de lecture.
- [rayner-2016] couvre : les mouvements des yeux et la lecture rapide.
:::

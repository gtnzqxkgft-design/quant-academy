## Cinquante robots, vraiment ? {#S1}

:::presentation
Un robot d'entrepôt coûte cher et va vite. Ce chapitre calcule ce qu'il fait vraiment gagner, en combien de temps il se rembourse, ce qui arrive si le volume baisse, et ce qu'il faut prévoir s'il s'arrête. Les données sont fictives, sauf les événements datés.
:::

:::objectifs
- Calculer les heures économisées, et la limite de ce gain.
- Calculer un délai de retour, entretien compris.
- Refaire le calcul avec 30 % de volume en moins.
- Comparer acheter et louer, et prévoir un arrêt.
:::

## Ce que le robot fait gagner {#S2}

:::definition id=def-robot titre="L'article vient à la personne"
Dans un entrepôt ordinaire, le préparateur marche jusqu'à l'article. Avec des robots qui portent les étagères ou les bacs, c'est l'article qui vient. La main et le contrôle restent humains. En 2012, Amazon a acheté pour environ 775 millions de dollars une entreprise qui fabriquait de tels robots.
:::

:::propriete id=prop-limite titre="Ce qui reste fixe la limite"
Si une tâche occupe une part $f$ du temps, la supprimer entièrement rend le travail au plus $\frac{1}{1 - f}$ fois plus rapide.
:::

:::demonstration de=prop-limite
Prenons un travail qui dure 1. La tâche prend $f$, le reste prend $1 - f$. Une machine, si rapide soit-elle, réduit la tâche au mieux à zéro. Le travail dure alors $1 - f$ au moins. Le rapport entre l'ancienne durée et la nouvelle est donc au plus $\frac{1}{1 - f}$.
:::

:::exemple titre="De la préparation à tout l'entrepôt"
La préparation fait 40 % du coût de l'entrepôt. Elle devient trois fois plus rapide. Que devient le coût total ?

--- solution ---

Sur 100 €, la préparation passe de 40 à 13,30 €. Les 60 autres ne bougent pas. Le total est de 73,30 €, soit 27 % de moins. Et même avec une préparation gratuite, on ne descendrait pas sous 60 €.
:::

:::attention
La vitesse annoncée par un vendeur est mesurée dans un autre entrepôt, avec d'autres articles. Mesure d'abord la part du temps passée à marcher chez toi : elle donne le maximum possible.
:::

:::point id=P1 type=nombre unite="h" reponse="3600"
On prépare 600 000 lignes par an. Des robots font passer la vitesse de 100 à 250 lignes par heure. Combien d'heures économise-t-on par an ?
:::

## Le délai de retour {#S3}

:::definition id=def-delai titre="Le délai de retour"
C'est le nombre d'années pour récupérer le prix d'un équipement : $\frac{I}{G - E}$, où $I$ est le prix installé, $G$ l'économie par an et $E$ l'entretien par an.
:::

:::methode titre="Juger un projet d'automatisation"
1. Mesurer les heures économisées, et leur coût.
2. Retirer l'entretien, le logiciel et les contrats.
3. Diviser le prix installé par ce qui reste.
4. Ajouter le temps des travaux et de l'apprentissage.
5. Comparer avec la durée de vie, puis recommencer avec moins de volume.
:::

:::exemple titre="Le même projet, avec les travaux"
Prix : 1 200 000 €. Gain net : 300 000 € par an. La première année, les travaux mangent tout le gain. La deuxième, l'équipe apprend, et l'on gagne 200 000 €. Quel est le délai ?

--- solution ---

Après deux ans, il reste 1 000 000 € à rembourser. À 300 000 € par an, il faut encore 3,3 ans. En tout, un peu plus de cinq ans au lieu de quatre : on est remboursé au cours de la sixième année.
:::

:::attention
Le délai de retour ne dit rien de ce qui se passe après. Un projet remboursé en trois ans et usé en quatre rapporte moins qu'un projet remboursé en cinq ans et qui en dure quinze.
:::

:::point id=P2 type=nombre unite="ans" reponse="4.5"
Un système coûte 900 000 €. Il économise 250 000 € par an, et son entretien coûte 50 000 € par an. Quel est son délai de retour ?
:::

## Et si le volume baisse ? {#S4}

:::definition id=def-scenarios titre="Trois volumes"
On refait le calcul avec le volume d'aujourd'hui, celui du plan et celui d'une mauvaise année. L'économie suit le volume. L'entretien, presque pas.
:::

:::python
```python
prix, gain, entretien = 1200, 400, 100

print('volume net delai')
for v in (1.1, 1.0, 0.85, 0.7, 0.5, 0.25):
    net = gain*v - entretien
    if net > 0:
        print(v, round(net),
              round(prix/net, 1))
    else:
        print(v, round(net), 'jamais')
```
```sortie
volume net delai
1.1 340 3.5
1.0 300 4.0
0.85 240 5.0
0.7 180 6.7
0.5 100 12.0
0.25 0 jamais
```
:::

:::exemple titre="La pente n'est pas la même des deux côtés"
Dans ce programme, 10 % de volume en plus font gagner une demi-année. 15 % en moins font perdre un an, et 50 % en moins en font perdre huit. Pourquoi ?

--- solution ---

Le délai est une division par le gain net. Quand ce gain se rapproche de zéro, la division explose. Une bonne surprise aide un peu, une mauvaise coûte beaucoup. C'est pour cela que l'on regarde d'abord le mauvais cas.
:::

:::attention
Webvan, une épicerie en ligne américaine, avait des entrepôts parmi les plus automatisés du monde. La plupart tournaient à environ un tiers de leur capacité. Elle a fait faillite en juillet 2001. Ses machines marchaient : il manquait les commandes.
:::

:::point id=P3 type=nombre unite="€" reponse="100000"
Des robots devaient économiser 200 000 € par an. L'entretien coûte 40 000 € par an. Le volume baisse de 30 %. Combien reste-t-il par an, entretien payé ?
:::

## Ce qui plie, ce qui casse {#S5}

:::definition id=def-souple titre="La souplesse"
Un système est **souple** s'il s'adapte à peu de frais : plus ou moins de volume, d'autres articles, un autre lieu. Des robots loués et des rayons ordinaires sont souples. Une machine vissée au sol est rapide, mais elle suppose que demain ressemble à aujourd'hui.
:::

:::exemple titre="Acheter ou louer"
Un robot coûte 30 000 €, dure cinq ans, et demande 1 500 € d'entretien par an. Il se loue 1 000 € par mois. Que choisir pour un besoin de quatre mois par an ?

--- solution ---

L'achat revient à $30\,000 \div 5 + 1\,500 = 7\,500$ € par an. Quatre mois de location coûtent 4 000 €. On loue. L'achat devient moins cher au-delà de sept mois et demi par an.
:::

:::attention
En février 2019, dans un entrepôt anglais d'Ocado, un chargeur de batterie a mis le feu au couvercle d'un robot, et l'incendie a duré plusieurs jours. Un système où tout est relié doit avoir des zones séparées, et l'entreprise une façon de livrer sans lui.
:::

:::point id=P4 type=nombre unite="€" reponse="36000"
Tu loues 10 robots pendant 4 mois, à 900 € par robot et par mois. Combien coûte la location ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La machine à tricoter"
Ma grand-mère tricotait un pull par mois. Mon grand-père a économisé deux ans, et lui a offert une machine : un pull en un jour. Elle l'a remercié. Elle l'a couverte d'un drap. Quel était le délai de retour ?

--- solution ---

Elle ne tricotait pas pour avoir des pulls. Elle tricotait parce qu'il lisait le journal à côté, et que cela durait. Il l'a compris en février. Il a rapporté la machine, et il est revenu avec douze pelotes bleues. Il a acheté un plus gros journal.
:::

## Récapitulatif {#S7}

:::resume
Supprimer une tâche accélère au plus d'un facteur 1 divisé par ce qui reste. Le délai de retour divise le prix par l'économie annuelle, entretien retiré. Quand le volume baisse, l'économie baisse et l'entretien reste : le délai s'allonge beaucoup. Essaie petit, loue si tu doutes, et prévois comment travailler sans la machine.
:::

:::references
- [ieee-kiva-2012] couvre : le rachat de 2012, et le principe des robots qui portent les étagères.
- [webvan-wharton] couvre : la faillite de 2001, l'argent dépensé, et la comparaison avec Tesco.
- [webvan-harvard] couvre : l'automatisation des entrepôts et leur taux de remplissage.
- [ocado-incendie-2019] couvre : la cause de l'incendie de 2019, d'après l'entreprise.
:::

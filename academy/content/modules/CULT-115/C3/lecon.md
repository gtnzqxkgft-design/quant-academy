## Ferme un œil, puis l'autre {#S1}

:::presentation
Personne n'est jamais allé jusqu'à une étoile, et l'on connaît pourtant la distance de milliers d'entre elles à mieux que un pour cent. La méthode tient dans un geste : regarder la même chose depuis deux endroits. Tu commences avec ton pouce, tu finis avec une sonde à sept milliards de kilomètres.
:::

:::objectifs
- Expliquer pourquoi ce qui est près saute plus que ce qui est loin.
- Calculer la distance d'une étoile à partir d'un angle.
- Dire ce que change une base plus grande.
- Reconnaître le moment où l'erreur mange la mesure.
:::

## Ce qui est près saute {#S2}

:::propriete id=prop-saut titre="La parallaxe"
Quand tu changes de point de vue, un objet **proche** se déplace devant le fond. Ce déplacement s'appelle la **parallaxe**. Il est **d fois plus petit** quand l'objet est **d fois plus loin**.
:::

:::definition id=def-seconde titre="Seconde d'arc"
Un **degré** se partage en 60 minutes d'arc, et chaque minute en 60 secondes d'arc. Il y a donc **3 600 secondes d'arc** dans un degré. Une pièce de 2 cm vue à 4 km fait à peu près une seconde d'arc. Une **microseconde** d'arc est un million de fois plus petite.
:::

:::exemple titre="Tycho Brahe contre Copernic"
Si la Terre tourne autour du Soleil, les étoiles devraient sauter au fil de l'année. Brahe ne voit rien. A-t-il réfuté Copernic ?

--- solution ---

Non, mais il a posé la bonne question. Deux réponses sont possibles : la Terre est immobile, ou les étoiles sont extrêmement loin. Brahe trouvait la seconde absurde. Elle était vraie. Il a fallu attendre 1838 et de meilleurs instruments pour voir enfin le saut.
:::

:::point id=P1 type=nombre reponse="1" unite="degré"
Un poteau à 10 mètres saute de 4 degrés. De combien saute, à peu près, un poteau à 40 mètres ?
:::

## De l'angle à la distance {#S3}

:::propriete id=prop-distance titre="La règle de 3,26"
Pour une base d'**une unité astronomique**, une étoile qui glisse de **a secondes d'arc** est à **$3{,}26 \div a$ années-lumière**. Petit glissement, grande distance.
:::

:::exemple titre="La première étoile mesurée"
En 1838, Friedrich Bessel trouve 0,314 seconde pour l'étoile 61 du Cygne. À quelle distance la place-t-il ?

--- solution ---

$3{,}26 \div 0{,}314 = 10{,}4$ années-lumière environ. La valeur actuelle, 0,286 seconde, donne 11,4. Il s'est trompé de 9 %. D'autres astronomes travaillaient sur d'autres étoiles au même moment, et l'on discute encore pour savoir qui fut le premier.
:::

:::point id=P2 type=nombre reponse="6.52" unite="al"
Une étoile fictive glisse de 0,5 seconde d'arc. À combien d'années-lumière (al) est-elle ?
:::

## Écarter les deux yeux {#S4}

:::definition id=def-base titre="Base"
La **base** est l'**écart entre les deux points de vue**. Deux fois plus de base, deux fois plus de glissement. La règle de 3,26 est écrite pour une base d'une unité. En six mois, la Terre offre une base de **deux** unités : on partage donc le déplacement total en deux.
:::

:::exemple titre="Avril 2020, une base de 47 unités"
La sonde New Horizons photographie Proxima depuis 47 unités, au moment où des télescopes la photographient depuis la Terre. Que voit-on ?

--- solution ---

On attend $47 \times 0{,}768 = 36{,}1$ secondes. On mesure 32,4. La base n'était pas vue bien de face depuis l'étoile, donc elle comptait pour un peu moins. Pour l'étoile Wolf 359, le glissement est de 15,7 secondes : elle est environ deux fois plus loin.
:::

:::point id=P3 type=nombre reponse="7.68" unite="secondes"
Proxima glisse de 0,768 seconde pour une base d'une unité. De combien pour une base de 10 unités ?
:::

## Là où la règle s'arrête {#S5}

:::definition id=def-erreur titre="Erreur relative"
L'**erreur relative** est l'erreur **divisée par ce que l'on mesure**. On la donne en pour cent. Une mesure sans son erreur ne dit pas si l'on peut s'en servir.
:::

:::exemple titre="Le satellite Gaia"
Gaia a mesuré près de deux milliards d'objets. Sur les étoiles faibles, il se trompe d'environ 24 microsecondes d'arc : un cheveu vu à mille kilomètres. Jusqu'où peut-on lui faire confiance ?

--- solution ---

À 3 260 années-lumière, une étoile glisse de 1 000 microsecondes : l'erreur fait 2,4 %. Dix fois plus loin, le glissement tombe à 100, et l'erreur fait 24 %. Pour les étoiles proches, l'agence spatiale européenne annonce une erreur mille fois plus petite que un pour cent. Vers le centre de la Galaxie, elle annonce environ 20 %.
:::

:::attention
Les distances plus grandes demandent d'autres méthodes. On les règle sur les étoiles proches, celles que la parallaxe mesure bien. Une erreur à cet étage se retrouve donc dans tous les étages au-dessus.
:::

:::point id=P4 type=nombre reponse="4" unite="%"
Tu mesures 150 microsecondes, avec une erreur de 6. Quelle part cela fait-il, en % ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« À quelle distance sont les étoiles, et comment le sait-on ? »"
Lève-toi, et demande à la salle de tendre le bras.

--- solution ---

« Fermez un œil, puis l'autre. Votre pouce saute devant le mur. Plus il est loin, moins il saute. Je fais pareil avec une étoile, en attendant six mois, pour que la Terre passe de l'autre côté du Soleil. Proxima saute de trois quarts de seconde d'arc : trois quarts d'une pièce de deux centimètres, vue à quatre kilomètres. J'en déduis quatre années-lumière. Très loin, le saut est plus petit que mon erreur, et je change de méthode. »
:::

## Récapitulatif {#S7}

:::resume
- Près : grand saut. Loin : petit saut.
- Distance = 3,26 ÷ glissement.
- Six mois : deux unités de base.
- Plus de base, plus de glissement.
- Erreur relative : erreur ÷ mesure.
- Très loin, l'erreur mange la mesure.
:::

:::references
- [lauer-parallaxe-2025] couvre : l'expérience de New Horizons et ses deux glissements.
- [esa-gaia-distances] couvre : la méthode et son erreur selon la distance.
- [esa-gaia-fiche] couvre : la précision de Gaia et le nombre d'objets.
- [reyle-2021-10pc] couvre : le glissement de Proxima.
- [bessel-61-cygne] couvre : la mesure de 1838 et la valeur actuelle.
- [graney-brahe-etoiles] couvre : l'argument de Tycho Brahe contre Copernic.
:::

## Deux fois plus de chercheurs {#S1}

:::presentation
Le progrès a-t-il ralenti ? La réponse dépend de ce que l'on mesure : le résultat total, ou le résultat par chercheur. Ce chapitre compare les deux, expose un désaccord entre économistes, puis passe à une question voisine : que faire d'un risque très rare, énorme, et dont personne ne connaît bien la chance ?
:::

:::objectifs
- Distinguer le progrès total et le progrès par chercheur.
- Exposer la thèse de Gordon et la réponse de Bloom et de ses collègues.
- Calculer une perte moyenne, puis voir si la décision tient quand la chance change.
- Distinguer un avis chiffré et une mesure.
:::

## Le total, ou la part de chacun {#S2}

:::definition id=def-productivite titre="Productivité de la recherche"
Le progrès obtenu, divisé par le nombre de chercheurs. Elle dit ce que coûte le progrès en travail. Elle ne dit pas, à elle seule, combien de progrès on obtient.
:::

:::propriete id=prop-total titre="Total et part de chacun"
Le progrès total est égal au progrès par chercheur multiplié par le nombre de chercheurs. Le premier peut donc tenir, ou monter, pendant que le deuxième baisse.
:::

:::exemple titre="Un total qui monte, une part qui baisse"
Dans un pays inventé, le progrès total est multiplié par 2 et le nombre de chercheurs par 6. Que devient la part de chacun ?

--- solution ---

$6 \div 2 = 3$ : chaque chercheur obtient trois fois moins. Le pays avance pourtant deux fois plus vite qu'avant.
:::

:::attention
Il faut aussi regarder l'unité. Compter des brevets, des tonnes de blé ou des années de vie gagnées peut donner trois réponses différentes.
:::

:::point id=P1 type=nombre reponse="3"
Une équipe inventée de 20 chercheurs obtient 60 améliorations en un an. Combien d'améliorations par chercheur ?
:::

## Ralentir, ou coûter plus cher {#S3}

:::exemple titre="La baisse dans les puces"
Bloom, Jones, Van Reenen et Webb mesurent la productivité de la recherche. Dans les puces, elle baisse d'environ 6,8 % par an. Que reste-t-il après dix ans ?

--- solution ---

Chaque année, il reste 93,2 % de l'année d'avant. Après dix ans : $0{,}932^{10} \approx 0{,}49$. La productivité est à peu près divisée par deux. Les auteurs trouvent une baisse dans tous les cas qu'ils étudient, dont les récoltes, la médecine et les entreprises.
:::

:::propriete id=prop-debat titre="Deux lectures"
Robert Gordon est pessimiste : l'essentiel du « pétrole » de la productivité aurait déjà été extrait. Bloom et ses collègues répondent que les idées ne s'épuisent pas : elles deviennent plus chères à trouver. Dans la première lecture, chercher davantage aide peu. Dans la seconde, on peut maintenir le rythme en y mettant le prix.
:::

:::methode titre="Lire une phrase sur le progrès"
1. Demander ce qui est mesuré : un effort, un total, ou une part par chercheur.
2. Chercher le nombre qui manque pour passer de l'un à l'autre.
3. Comparer ce que coûte la prochaine découverte et ce qu'elle vaut.
4. Dire quel fait donnerait tort à la thèse.
:::

:::point id=P2 type=nombre reponse="16"
Un indice de 64 est divisé par deux à chaque décennie. Que vaut-il après deux décennies ?
:::

## Un risque rare et énorme {#S4}

:::definition id=def-perte titre="Perte moyenne"
La perte, multipliée par sa chance. Une perte de 100 000 avec une chance sur 10 000 donne 10. Ce n'est pas ce que l'on perd chaque année : c'est le total, étalé sur beaucoup d'années.
:::

:::exemple titre="La même menace, deux chances"
Une précaution coûte 4. La perte possible est de 100 000. Faut-il payer si la chance est de 1 sur 10 000 ? Et si elle est de 1 sur 100 000 ? Les nombres sont inventés.

--- solution ---

À 1 sur 10 000, la perte moyenne vaut 10 : la précaution coûte moins. À 1 sur 100 000, elle vaut 1 : la précaution coûte plus. La conclusion s'inverse, alors que ces deux chances paraissent toutes les deux minuscules.
:::

:::methode titre="Tester une décision"
1. Calculer la perte moyenne et la comparer au prix de la précaution.
2. Chercher la chance qui met les deux à égalité : perte divisée par prix.
3. Refaire le calcul avec une chance plus grande, puis plus petite.
4. Dire si la décision tient.
:::

:::attention
La moyenne a deux limites. Une perte définitive ne laisse pas de deuxième essai, et la moyenne ne le montre pas. À l'inverse, déclarer une perte « infinie » justifie n'importe quelle dépense contre n'importe quelle menace.
:::

:::point id=P3 type=nombre reponse="50"
Une perte de 50 000 arrive avec une chance sur 1 000. Quelle est la perte moyenne ?
:::

## Un avis chiffré n'est pas une mesure {#S5}

:::definition id=def-avis titre="Avis chiffré"
Un jugement traduit en nombre. Il peut être réfléchi et utile. Il ne vient pas d'un comptage de cas observés.
:::

:::exemple titre="Le concours de 2022"
On demande la probabilité que l'humanité disparaisse avant 2100. Les spécialistes répondent environ 6 %, de très bons prévisionnistes environ 1 %. Que peut-on en dire ?

--- solution ---

Ce sont des avis, et ils sont éloignés. La discussion ne les a presque pas rapprochés. Une critique porte sur les spécialistes : peu d'entre eux connaissaient bien l'apprentissage automatique. Aucun fait ne départage les groupes aujourd'hui. On peut en revanche chercher les mesures qui se défendent à 1 % comme à 6 %.
:::

:::attention
Interroger plus de monde fait mieux connaître l'avis du groupe, pas forcément le risque. Et une moyenne peut cacher deux camps : si 30 personnes disent 0 % et 10 disent 20 %, la moyenne est de 5 %, et personne ne l'a dit.
:::

:::point id=P4 type=nombre reponse="4" unite="fois"
Un groupe inventé annonce 8 %, un autre 2 %. Combien de fois le premier nombre est-il plus grand que le second ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Faut-il dépenser contre un risque d'extinction ? »"
On donne la nature des chiffres, puis un critère, puis sa position.

--- solution ---

« Les chiffres dont on dispose sont des avis : environ 6 % chez les spécialistes, 1 % chez de très bons prévisionnistes. Je commencerais par les mesures peu chères qui se défendent avec les deux nombres. Pour une dépense très lourde, je demanderais à partir de quelle chance elle se justifie, et ce qu'elle change vraiment. » Une autre position se défend : la perte étant définitive, on peut accepter de payer plus que la moyenne. Il faut alors dire jusqu'où.
:::

## Récapitulatif {#S7}

:::resume
- Progrès total et progrès par chercheur sont deux mesures.
- Dans les puces, la part de chacun est divisée par deux en dix ans.
- Gordon : un gisement presque vide. Bloom : des idées plus chères.
- Une perte moyenne dépend d'une chance souvent mal connue.
- Un avis chiffré se donne avec son auteur.
:::

:::references
- [bloom-cepr] couvre : la baisse de la productivité de la recherche et la réponse à Robert Gordon. En anglais.
- [karger-2025] couvre : le concours de prévision sur les risques d'ici 2100. En anglais.
- [extinction-tournoi] couvre : un compte rendu de ce concours et des écarts entre les deux groupes. En anglais.
:::

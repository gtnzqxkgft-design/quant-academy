## Deux taches sur un mur {#S1}

:::presentation
Sur beaucoup de cartes du monde, le Groenland semble aussi grand que l'Afrique. En vrai, elle est quatorze fois plus grande. Personne n'a fait d'erreur de mesure. La Terre est ronde, la feuille est plate, et il a fallu choisir quoi abîmer. Dans ce chapitre, tu apprends à calculer de combien une carte gonfle un pays, à comprendre pourquoi on l'a dessinée ainsi, et à choisir la bonne carte pour ton usage.
:::

:::objectifs
- Calculer de combien une carte grossit un pays.
- Expliquer pourquoi aucune carte plate n'est exacte.
- Distinguer un cap constant et le chemin le plus court.
- Choisir une projection selon l'usage.
:::

## Aplatir une orange {#S2}

:::exemple titre="Pourquoi pas une carte exacte ?"
On a des satellites, des ordinateurs, des mesures au centimètre. Pourquoi n'a-t-on pas une carte plate exacte du monde ?

--- solution ---

Parce que le problème n'est pas la mesure. Une peau d'orange se déchire quand on l'aplatit. Gauss a démontré en 1827 qu'une sphère ne peut pas s'étaler à plat sans changer des distances. Toute carte plate étire donc quelque chose, quelque part.
:::

:::definition id=def-projection titre="Projection"
Une **projection** est une règle qui envoie chaque point de la Terre sur un point de la feuille. Elle peut garder les **angles**, ou garder les **surfaces**. Elle ne peut pas garder les deux partout.
:::

:::point id=P1 type=nombre reponse="150" unite="cm²"
Une carte rectangulaire de 400 cm² est faite avec une peau de 250 cm². Combien de cm² a-t-il fallu créer en étirant ?
:::

## Ce que la carte gonfle {#S3}

:::propriete id=prop-gonfle titre="Le prix payé par Mercator"
Vers les pôles, les cercles de latitude rétrécissent, mais la carte leur donne à tous la même largeur. Elle étire donc en largeur, puis **autant en hauteur** pour garder la forme des îles. Si les longueurs sont multipliées par $m$, les surfaces le sont par $m \times m$.
:::

:::exemple titre="De l'équateur au pôle"
À 60° de latitude, les longueurs sont multipliées par 2. À 80°, par 5,8 environ. Que deviennent les surfaces ?

--- solution ---

À 60° : $2 \times 2 = 4$. À 80° : $5{,}8 \times 5{,}8$, environ 33. Ces nombres viennent du cosinus de la latitude : $m = 1 \div \cos$. Le Groenland commence à 60° et dépasse 83°. Voilà d'où vient sa taille sur la carte.
:::

:::point id=P2 type=nombre reponse="4" unite="fois"
À 60° de latitude, la carte double les largeurs et les hauteurs. Par combien multiplie-t-elle les surfaces ?
:::

## Garder le cap {#S4}

:::definition id=def-cap titre="Cap constant"
Suivre un **cap constant**, c'est garder le même angle avec le nord. Sur la carte de Mercator, cette route est une **ligne droite**. Ce n'est pas le chemin le plus court, sauf si l'on suit l'équateur ou un méridien.
:::

:::exemple titre="Un quart de tour à 60° nord"
Deux villes sont à 60° nord, séparées par un quart du tour de la Terre. Quelle route choisir ?

--- solution ---

À cap constant, plein est : environ 5 000 km. Par le chemin le plus court, qui monte vers le nord : environ 4 600 km. Le premier se suit avec une boussole. Le second demande de changer de cap sans arrêt : c'est facile pour un avion d'aujourd'hui.
:::

:::point id=P3 type=nombre reponse="400" unite="km"
Une route à cap constant fait 5 000 km. Le chemin le plus court en fait 4 600. Combien gagne-t-on ?
:::

## Une carte pour quoi faire ? {#S5}

:::methode titre="Choisir une carte"
- **Que compares-tu ?** Des surfaces, des directions, des distances ?
- **Que garde la carte ?** Cherche le nom de sa projection.
- **Où se trompe-t-elle ?** Vérifie que son défaut ne touche pas ta réponse.
:::

:::exemple titre="Un vote sur une carte"
Le 4 septembre 2026, l'Assemblée générale de l'ONU adopte un texte qui soutient une carte à surfaces justes, comme « Equal Earth » : 164 voix pour, 1 contre, 6 abstentions. Qu'est-ce que cela change ?

--- solution ---

Le texte n'oblige personne et n'interdit pas la carte de Mercator. Pour ses défenseurs, une image trop petite de l'Afrique pèse sur la façon de la voir. Les États-Unis ont voté contre, et parlent d'un projet idéologique. Le calcul, lui, ne dépend pas du vote : l'Afrique fait quatorze Groenland.
:::

:::point id=P4 type=nombre reponse="28" unite="cm²"
Sur une carte à surfaces justes, le Groenland couvre 2 cm². L'Afrique est 14 fois plus grande. Combien de cm² couvre-t-elle ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« Alors, la carte de Mercator est mauvaise ? »"
Le jury veut un oui ou un non. Que réponds-tu ?

--- solution ---

« Elle est bonne pour tracer un cap, et mauvaise pour comparer des pays. Je la garderais sur un bateau, et je l'accompagnerais d'une carte à surfaces justes dans une classe. » Tu n'as pas dit oui ni non : tu as dit pour quoi faire.
:::

## Récapitulatif {#S7}

:::resume
- Une sphère ne s'aplatit pas sans s'étirer.
- Garder les angles, ou garder les surfaces : il faut choisir.
- Mercator gonfle le nord et le sud, et le facteur compte deux fois.
- Sa ligne droite est un cap constant, pas le chemin court.
- Demande toujours : une carte pour quoi faire ?
:::

:::references
- [worldatlas-groenland] couvre : les surfaces du Groenland et de l'Afrique.
- [oxford-mercator-1569] couvre : la carte de 1569.
- [theorema-egregium] couvre : la démonstration de Gauss.
- [loxodromie] couvre : cap constant et chemin court.
- [savric-equal-earth] couvre : la carte de 2018.
- [onu-carte-2026] couvre : le vote de l'ONU.
- [npr-carte-onu-2026] couvre : les positions des pays.
:::

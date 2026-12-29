## Deux hasards différents {#S1}

:::mission ref=K01 kp=PROB-401.C5:lire retour=S7 figure=deux titre="L'action et le taux"
Les deux courbes ont reçu exactement les mêmes chocs. B est rappelée vers sa ligne.
--- apres ---
Une équation avec du hasard se lit en deux morceaux. Avec deux modèles seulement, l'un libre et l'autre rappelé, on décrit déjà les actions, les taux et les écarts entre cours.
:::

:::carte ref=K04 kp=PROB-401.C5:lire lire=def-eds titre="Deux morceaux, deux rôles"
Une équation se lit de gauche à droite.
:::

:::carte ref=K02/1 kp=PROB-401.C5:lire titre="Ce que l'on attend"
La durée est petite : on garde $S$ fixe pendant le pas.
:::

:::carte ref=K03/1 kp=PROB-401.C5:lire titre="Ce qui surprend"
Trois mois, puis quelques jours : le hasard domine de plus en plus.
:::

:::recap refs=P1,K02/2 kp=PROB-401.C5:lire titre="Dérive et hasard"
:::

## Le brownien géométrique {#S2}

:::predire ref=K05 kp=PROB-401.C5:geometrique titre="Un S de plus"
Pense à deux actions de prix très différents.
--- apres ---
Dérive et hasard sont tous les deux proportionnels au cours. C'est le modèle de Black et Scholes.
:::

:::estompe ref=K06 kp=PROB-401.C5:geometrique montrer=0 titre="Du brownien au cours"
**L'idée** : un exposant, puis une exponentielle.
--- etape but="Sans hasard" ---
$0{,}06 - \frac{0{,}04}{2} = 0{,}04$.
--- etape but="Avec le hasard" ---
$0{,}04 + 0{,}26 = 0{,}3$.
--- etape but="Le cours" ---
$100 \times 1{,}35 = 135$.
:::

:::carte ref=K07/1 kp=PROB-401.C5:geometrique lire=prop-gbm titre="La moyenne du cours"
Une donnée de l'énoncé ne sert à rien. Laquelle ?
:::

:::piege ref=K08 kp=PROB-401.C5:geometrique confiance=oui titre="La forme de la répartition"
Imagine dix mille cours finaux, rangés.
--- apres ---
C'est la loi **log-normale**. La moyenne y dépasse la médiane.
:::

:::carte ref=K09/1 kp=PROB-401.C5:geometrique titre="Doubler, est-ce rare ?"
On passe toujours par le logarithme.
:::

:::recap refs=P2,K07/2 kp=PROB-401.C5:geometrique titre="Moyenne d'un cours"
:::

## Un rappel {#S3}

:::predire ref=K12 kp=PROB-401.C5:rappel titre="Vers où ?"
Imagine un élastique accroché à 3.
--- apres ---
Plus on est loin, plus l'élastique tire. C'est le processus d'Ornstein-Uhlenbeck.
:::

:::carte ref=K11/1 kp=PROB-401.C5:rappel lire=def-ou titre="La force de l'élastique"
Une force $k$, une distance.
:::

:::manipuler modele=fonction famille=affine m=-0.5 p=1 x=10 x_min=0 x_max=10 x_pas=1 y_min=-5 y_max=2.5 niveau=-2 masquer=antecedent sans=formule ref=K13 kp=PROB-401.C5:rappel nom_x="position du taux" nom_y="vitesse" titre="Une vitesse qui change de signe"
Pars de 10 et laisse le taux descendre.
--- apres ---
Loin de 2, le retour est rapide. Près de 2, il ne reste que le hasard.
:::

:::estompe ref=K14 kp=PROB-401.C5:rappel montrer=0 titre="Un écart qui fond"
**L'idée** : on suit l'écart, pas la valeur.
--- etape but="Au départ" ---
$12 - 4 = 8$.
--- etape but="Après un an" ---
$8 \times 0{,}5 = 4$.
--- etape but="Après deux ans" ---
$8 \times 0{,}25 = 2$, donc $4 + 2 = 6$.
:::

:::recap refs=P3,K11/2 kp=PROB-401.C5:rappel titre="Retour"
:::

## À long terme {#S4}

:::carte ref=K15/1 kp=PROB-401.C5:rappel titre="La demi-vie"
Combien de temps pour effacer la moitié de l'écart ?
:::

:::piege ref=K17 kp=PROB-401.C5:rappel confiance=oui titre="Dans cent ans"
Compare les deux courbes de la première page.
--- apres ---
L'un oublie son départ, l'autre jamais. C'est la différence entre stationnaire et non stationnaire.
:::

:::carte ref=K16/1 kp=PROB-401.C5:rappel lire=prop-ou titre="Un équilibre"
Le hasard écarte, le rappel ramène.
:::

:::recap refs=K15/2,K16/2 kp=PROB-401.C5:rappel titre="Demi-vie et équilibre"
:::

## Simuler {#S5}

:::carte ref=K18/1 kp=PROB-401.C5:simuler titre="La taille d'un tirage"
L'ordinateur tire des nombres d'écart-type 1. Il faut les mettre à l'échelle.
:::

:::estompe ref=K19 kp=PROB-401.C5:simuler montrer=0 titre="Un pas à la main"
**L'idée** : la dérive avec la durée, le hasard avec sa racine.
--- etape but="La dérive" ---
$2 \times 4 \times 0{,}01 = 0{,}08$.
--- etape but="Le hasard" ---
$3 \times 0{,}1 \times 0{,}4 = 0{,}12$.
--- etape but="Le nouveau point" ---
$1 + 0{,}08 + 0{,}12 = 1{,}2$.
:::

:::carte ref=K20 kp=PROB-401.C5:simuler lire=met-euler titre="Le même pas, en Python"
Le programme refait ton calcul, autant de fois que l'on veut.
:::

:::estompe ref=K22 kp=PROB-401.C5:simuler montrer=0 titre="Un cours négatif"
**L'idée** : un pas énorme, pour voir où la méthode casse.
--- etape but="Le hasard" ---
$0{,}5 \times 2 \times (-1{,}5) = -1{,}5$.
--- etape but="Euler" ---
$100 \times (-0{,}5) = -50$.
--- etape but="La formule" ---
$-0{,}5 - 1{,}5 = -2$.
:::

:::carte ref=K21 kp=PROB-401.C5:simuler titre="Petits pas, ou formule ?"
Quand une formule existe, autant s'en servir.
:::

:::recap refs=P4,K18/2 kp=PROB-401.C5:simuler titre="Mise à l'échelle"
:::

## Choisir {#S6}

:::classer ref=K24 kp=PROB-401.C5:choisir titre="Quel modèle ?"
Deux questions à te poser : revient-il ? Peut-il être négatif ?
:::

:::piege ref=K25 kp=PROB-401.C5:choisir confiance=oui titre="L'événement impossible"
Le calcul est exact. Et pourtant.
--- apres ---
Une probabilité minuscule qui se réalise accuse d'abord le modèle.
:::

:::carte ref=K26 kp=PROB-401.C5:choisir lire=prop-limites titre="Une hypothèse fragile"
Regarde un graphique de rendements dans ta tête.
:::

:::recap refs=P5,K23/1 kp=PROB-401.C5:choisir titre="Signe et erreur"
:::

## Comme un quant {#S7}

:::carte ref=K10 kp=PROB-401.C5:geometrique titre="La recette de Monte-Carlo"
Quatre gestes, à répéter.
:::

:::exemple ref=K27/1 kp=PROB-401.C5:rappel pourquoi_apres=1 titre="Parier sur un retour"
Un écart vaut 6 €, son écart-type habituel est de 2 €, sa demi-vie de 20 jours.
--- etape but="Est-ce rare ?" ---
$6 \div 2 = 3$ écarts-types.
--- etape but="Le gain moyen" ---
En 20 jours, la moitié de l'écart : 3 €.
--- etape but="Le risque" ---
L'écart peut d'abord s'agrandir. Et si le lien est rompu, il ne reviendra pas.
:::

:::carte ref=K28 kp=PROB-401.C5:geometrique titre="Finir au-dessus du départ"
Commence par le freinage.
:::

:::predire ref=K30 kp=PROB-401.C5:choisir titre="Assez de données ?"
Une demi-vie trouvée, une durée observée.
--- apres ---
Pour croire à un rappel, il faut avoir vu plusieurs retours, pas un seul.
:::

:::carte ref=K29 kp=PROB-401.C5:choisir titre="La question de l'entretien"
Cherche la réponse qui tient en une phrase.
:::

:::recap refs=K09/2,K27/2 kp=PROB-401.C5:rappel titre="Doubler et revenir"
:::

## Une équation sans solution écrite {#S1}

:::mission ref=K01 kp=MATH-301.C2:pente retour=S2 titre="Une équation sans solution écrite"
Impossible d'isoler $y$. Impossible de répondre ?
--- apres ---
On peut connaître la vitesse d'une fonction sans jamais écrire sa formule. Les taux des obligations et la position des planètes se calculent ainsi.
:::

:::predire ref=K02 kp=MATH-301.C2:pente figure=cercle-pente titre="Un pas sur le cercle"
Tu marches sur la courbe, sans en sortir.
--- apres ---
Deux effets, qui doivent s'annuler exactement. Toute la méthode est là.
:::

## Dériver sans isoler {#S2}

:::estompe ref=K03 kp=MATH-301.C2:pente montrer=0 titre="La pente du cercle"
**L'idée** : on dérive la relation, pas la formule que l'on n'a pas.
--- etape but="L'effet de x" ---
$F_x = 2x = 6$.
--- etape but="L'effet de y" ---
$F_y = 2y = 8$.
--- etape but="La pente" ---
$-\frac{6}{8} = -0{,}75$.
:::

:::carte ref=K04/1 kp=MATH-301.C2:pente lire=prop-implicite titre="Moins, puis le rapport"
Deux nombres, une pente.
:::

:::carte ref=K05 kp=MATH-301.C2:pente titre="Des ouvriers ou des machines"
Produire autant, autrement.
:::

:::carte ref=K06 kp=MATH-301.C2:pente titre="La démonstration, en cinq phrases"
Tu as déjà fait chaque étape avec le cercle.
:::

:::recap refs=P1,K04/2 kp=MATH-301.C2:pente titre="La pente d'une relation"
:::

## Quand la formule se bloque {#S3}

:::piege ref=K08 kp=MATH-301.C2:conditions confiance=oui figure=cercle-bord titre="Tout à droite du cercle"
Même cercle, même formule. Un autre point.
--- apres ---
Un mur vertical n'a pas de pente. La formule le dit à sa façon.
:::

:::classer ref=K09 kp=MATH-301.C2:conditions titre="Trois points du cercle"
Calcule $F_x$ et $F_y$, puis décide.
:::

:::carte ref=K10 kp=MATH-301.C2:conditions lire=prop-conditions titre="Tourner la tête"
Une variable refuse. Et l'autre ?
:::

:::piege ref=K11 kp=MATH-301.C2:conditions confiance=oui titre="Une fonction, ou deux ?"
En haut et en bas, le même $x$.
--- apres ---
Le mot important est **près**. Un théorème local ne dit rien du reste de la courbe.
:::

:::recap refs=P2,K28/1 kp=MATH-301.C2:conditions titre="Où la formule échoue"
:::

## Lire une fonction à l'envers {#S4}

:::predire ref=K12 kp=MATH-301.C2:inverse titre="Le bouton du chauffage"
Tu connais l'effet du bouton. Tu veux un effet précis.
--- apres ---
Un lien très sensible dans un sens est très peu sensible dans l'autre.
:::

:::carte ref=K13/1 kp=MATH-301.C2:inverse lire=prop-inverse titre="Un divisé par"
Une seule opération.
:::

:::exemple ref=K14 kp=MATH-301.C2:inverse pourquoi_apres=1 titre="Le bon point"
$f(x) = x^2$ pour $x$ positif. Dérivée de l'inverse au point **9** ?
--- etape but="Quelle entrée donne 9 ?" ---
$f(3) = 9$ : on travaille en 3.
--- etape but="La dérivée de f, en 3" ---
$2 \times 3 = 6$.
--- etape but="On inverse" ---
$1 \div 6$.
:::

:::carte ref=K17/1 kp=MATH-301.C2:inverse titre="D'où vient la dérivée du logarithme ?"
On connaît l'exponentielle. Cela suffit.
:::

:::carte ref=K15 kp=MATH-301.C2:inverse titre="Le robot, à l'envers"
Plusieurs moteurs : une matrice à inverser.
:::

:::piege ref=K16 kp=MATH-301.C2:inverse confiance=oui titre="Le bras tendu"
Un déterminant nul, dans un atelier.
--- apres ---
Un zéro au déterminant se voit, se touche, et peut casser une machine.
:::

:::recap refs=P3,K17/2 kp=MATH-301.C2:inverse titre="Dans l'autre sens"
:::

## Le taux caché dans un prix {#S5}

:::predire ref=K29 kp=MATH-301.C2:taux titre="Un écran, un seul nombre"
Le marché montre un prix. Toi, tu veux un taux.
--- apres ---
C'est une équation à résoudre, et une fonction implicite : à chaque prix, son taux.
:::

:::manipuler modele=fonction famille=trinome a=0.5 b=-10 c=100 x=0 x_min=0 x_max=8 x_pas=1 y_min=0 y_max=120 niveau=68 nom_x="taux, en %" nom_y="prix, en €" sans=formule,racines,delta,sommet masquer=antecedent ref=K07 kp=MATH-301.C2:taux titre="Du prix vers le taux"
Cherche le taux qui donne ce prix.
--- apres ---
Tu viens de faire, à la main, ce que fait un logiciel de marché : essayer un taux, comparer le prix, corriger.
:::

:::estompe ref=K18 kp=MATH-301.C2:taux montrer=0 titre="Un euro de plus, combien de taux en moins ?"
**L'idée** : dériver le prix selon le taux, puis inverser.
--- etape but="Le taux" ---
$100 \times 1{,}1^2 = 121$ : 10 %.
--- etape but="Le prix selon le taux" ---
$-242 \div 1{,}331 \approx -181{,}8$.
--- etape but="Le taux selon le prix" ---
$1 \div (-181{,}8) \approx -0{,}0055$, soit −0,55 point.
:::

:::piege ref=K20 kp=MATH-301.C2:taux confiance=oui titre="Une ruée sur les obligations"
Une phrase de journal, deux grandeurs.
--- apres ---
Prix et taux d'une obligation vont en sens contraires. Le signe moins de la formule le rappelle.
:::

:::carte ref=K19/1 kp=MATH-301.C2:taux titre="Traduire des euros en points"
Le prix a bougé. Et le taux ?
:::

:::recap refs=P4,K27/1 kp=MATH-301.C2:taux titre="Du prix au taux"
:::

## Comme un quant {#S6}

:::carte ref=K21 kp=MATH-301.C2:taux titre="La volatilité implicite"
Quel réglage du modèle redonne le prix affiché ?
:::

:::carte ref=K30 kp=MATH-301.C2:taux titre="Un centime d'arrondi"
Une dérivée presque nulle, lue à l'envers.
:::

:::carte ref=K25 kp=MATH-301.C2:taux titre="« À quoi sert la dérivée ? »"
Une objection de bon sens.
:::

:::carte ref=K22 kp=MATH-301.C2:pente titre="Des clients plus riches"
Un équilibre bouge. De combien ?
:::

:::carte ref=K24 kp=MATH-301.C2:pente titre="L'équation de Kepler"
Quatre siècles, et toujours pas de formule.
:::

:::recap refs=K23/1,K26/1 kp=MATH-301.C2:pente titre="Deux relations"
:::

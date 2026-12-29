## Une inconnue qui bouge {#S1}

:::mission ref=K01 kp=MATH-204.C1:croissance retour=S8 titre="Deux fois plus de bactéries"
Tu ne connais pas la courbe. Tu connais seulement la règle qui la fait avancer.
--- apres ---
Une règle sur la **vitesse** suffit à retrouver toute la courbe. Fusée, virus, café qui refroidit, intérêts : la même idée partout.
:::

:::predire ref=K02 kp=MATH-204.C1:verifier titre="Une fonction et sa dérivée"
Certaines fonctions se ressemblent beaucoup quand on les dérive.
--- apres ---
$y' = 2y$ se lit : « la vitesse vaut deux fois la valeur ». L'inconnue est la fonction $y$ entière.
:::

## Vérifier avant de résoudre {#S2}

:::carte ref=K03 kp=MATH-204.C1:verifier lire=def-solution titre="Dériver, comparer"
Tu n'as pas encore de méthode pour **trouver**. Tu sais déjà **vérifier**.
:::

:::classer ref=K05 kp=MATH-204.C1:verifier titre="Quel genre d'inconnue ?"
Avant de calculer, demande-toi ce que tu dois rendre.
:::

:::carte ref=K04/1 kp=MATH-204.C1:verifier titre="Une lettre à régler"
On devine la forme, puis on ajuste. Beaucoup d'équations se résolvent ainsi.
:::

:::recap refs=P1,K04/2 titre="Vérifier, encore"
:::

## Croître en proportion {#S3}

:::carte ref=K06/1 kp=MATH-204.C1:croissance titre="Taux et vitesse"
Le taux reste fixe. La vitesse change avec la taille.
:::

:::piege ref=K07 kp=MATH-204.C1:croissance confiance=oui titre="Où mettre la constante ?"
Une primitive prend « $+\,C$ ». Et ici ?
--- apres ---
Le « $+\,C$ » casse l'égalité $y' = ky$. Un **facteur**, lui, passe à travers la dérivée.
:::

:::carte ref=K08/1 kp=MATH-204.C1:croissance lire=prop-exponentielle titre="Le temps pour doubler"
$$y' = ky \quad \text{donne} \quad y = Ce^{kt}$$
Partir de $10$ ou de $10\,000$ ne change rien à ce temps.
:::

:::pont ref=K09/1 kp=MATH-204.C1:croissance domaine=physique titre="Un atome n'a pas de mémoire"
Avec $k$ négatif, la même équation décrit une disparition. Chaque période enlève la moitié de ce qui reste.
:::

:::recap refs=P2,K08/2,K06/2 titre="Vitesses et doublements"
:::

## Séparer {#S4}

:::estompe ref=K10 kp=MATH-204.C1:separer montrer=0 titre="Les y d'un côté, les x de l'autre"
**L'idée** : si chaque côté ne contient qu'une lettre, il suffit de prendre deux primitives.
--- etape but="Séparer" ---
$\frac{y'}{y} = 2x$.
--- etape but="Prendre les primitives" ---
$\ln y = x^2 + K$.
--- etape but="Trouver la constante" ---
$\ln 1 = 0 + K$, donc $K = 0$ et $y = e^{x^2}$.
:::

:::carte ref=K11 kp=MATH-204.C1:separer lire=prop-separation titre="La méthode, en cinq gestes"
Tu viens de la faire une fois. Remets les gestes en ordre.
:::

:::exemple ref=K12/1 kp=MATH-204.C1:separer pourquoi_apres=2 titre="Multiplier par y"
Exemple : $y' = \frac{8x}{y}$, $y > 0$, $y(0) = 1$. Combien vaut $y(1)$ ? À toi ensuite.
--- etape but="Séparer" ---
$y\,y' = 8x$.
--- etape but="Prendre les primitives" ---
$\frac{y^2}{2} = 4x^2 + K$, donc $y^2 = 8x^2 + 2K$.
--- etape but="La condition, puis la valeur" ---
En $0$ : $2K = 1$. En $1$ : $y^2 = 9$, donc $y = 3$.
:::

:::piege ref=K13 kp=MATH-204.C1:separer confiance=oui titre="Une somme, pas un produit"
L'équation est toute simple. La séparation, elle, coince.
--- apres ---
Avant de séparer, cherche un **produit**. S'il n'y en a pas, change de méthode.
:::

:::classer ref=K14 kp=MATH-204.C1:separer titre="Séparable ou pas ?"
Factorise, coupe une exponentielle, puis décide.
:::

:::piege ref=K27 kp=MATH-204.C1:separer confiance=oui titre="La solution disparue"
Diviser semble anodin. Pourtant, une solution vient de s'échapper.
--- apres ---
Avant chaque division, demande : et si c'était nul ? Les solutions constantes se cachent là.
:::

:::recap refs=P3,K12/2,K12/3 titre="Séparer, sans modèle"
:::

## Choisir une courbe {#S5}

:::predire ref=K17 kp=MATH-204.C1:condition titre="Combien de réponses ?"
La vitesse est donnée partout. Cela fixe-t-il la courbe ?
--- apres ---
La règle donne une **famille** de courbes. Un point de départ en choisit une.
:::

:::carte ref=K16/1 kp=MATH-204.C1:condition figure=famille lire=def-condition titre="Une courbe par point"
Toutes ces courbes ont la même pente au-dessus du même $x$. Laquelle passe par ton point ?
:::

:::manipuler modele=fonction famille=exponentielle u0=2 u0_min=1 u0_max=10 u0_pas=1 taux=1 x=3 x_min=0 x_max=4 y_min=0 y_max=100 niveau=40 sans=formule masquer=antecedent nom_x="heures" nom_y="population" ref=K21 kp=MATH-204.C1:condition titre="Viser quarante"
Change la valeur de départ. La règle, elle, reste la même : doubler chaque heure.
--- apres ---
Un seul point, même loin du départ, suffit à fixer toute la courbe.
:::

:::carte ref=K29 kp=MATH-204.C1:condition titre="La constante change de place"
Tu as pris une primitive, puis une exponentielle. Suis bien le $K$.
:::

:::carte ref=K15/1 kp=MATH-204.C1:condition titre="Trouver K tout de suite"
Remplace dès que la constante apparaît, avant d'isoler $y$ : le calcul est plus court.
:::

:::recap refs=P4,K16/2,K15/2 titre="Fixer la constante"
:::

## Voir sans résoudre {#S6}

:::carte ref=K20 kp=MATH-204.C1:champ figure=champ lire=def-champ titre="Une forêt de petits traits"
Chaque trait montre la pente que l'équation impose à cet endroit.
:::

:::carte ref=K19/1 kp=MATH-204.C1:champ titre="Calculer un trait"
Pour dessiner le champ, on remplace $x$ et $y$. Aucune primitive, aucune méthode.
:::

:::carte ref=K30 kp=MATH-204.C1:champ lire=prop-cauchy titre="Deux courbes, un croisement ?"
Imagine deux solutions qui se rejoignent. Quelle pente auraient-elles au point commun ?
:::

:::recap refs=P5,K19/2,K19/3 titre="Des pentes, vite"
:::

## Où va-t-on ? {#S7}

:::predire ref=K23 kp=MATH-204.C1:equilibre titre="Attirée par trois"
Ne résous rien. Regarde seulement le signe de la vitesse.
--- apres ---
Sous l'équilibre, on monte ; au-dessus, on descend. Cet équilibre **attire** : il est stable.
:::

:::carte ref=K22/1 kp=MATH-204.C1:equilibre lire=def-equilibre titre="Là où tout s'arrête"
Un équilibre est une solution constante. On le trouve sans aucune primitive.
:::

:::estompe ref=K24 kp=MATH-204.C1:equilibre montrer=0 titre="Quand la place manque"
**L'idée** : le facteur entre parenthèses est un frein. Il vaut presque $1$ au début, puis tombe à $0$.
--- etape but="À mi-chemin" ---
$0{,}2 \times 50 \times (1 - 0{,}5) = 5$.
--- etape but="Presque plein" ---
$0{,}2 \times 90 \times (1 - 0{,}9) = 1{,}8$.
--- etape but="Plein" ---
La parenthèse s'annule en $y = 100$.
:::

:::carte ref=K25 kp=MATH-204.C1:equilibre titre="Trop nombreux"
Même règle, autre départ. Le frein peut-il devenir une marche arrière ?
:::

:::recap refs=P6,K22/2,K22/3 titre="Les points fixes"
:::

## Comme en examen {#S8}

:::carte ref=K31 kp=MATH-204.C1:equilibre titre="Écrire l'équation soi-même"
Une phrase, une équation. Relis ensuite le signe et l'équilibre.
:::

:::carte ref=K26/1 kp=MATH-204.C1:equilibre titre="Le moment où tout s'accélère"
La vitesse part de zéro, monte, puis retombe à zéro. Son sommet se trouve sans dériver.
:::

:::piege ref=K18 kp=MATH-204.C1:condition confiance=oui titre="Une solution qui s'arrête"
Tu as la formule, tu l'as vérifiée. Est-elle valable partout ?
--- apres ---
Une solution vit sur un **intervalle**. Donne-le toujours avec la formule.
:::

:::carte ref=K28/1 kp=MATH-204.C1:croissance titre="Des intérêts à chaque instant"
La même équation que les bactéries. Seule l'unité a changé.
:::

:::recap refs=K28/2,K26/2,K09/2 kp=MATH-204.C1:croissance titre="Trois modèles, trois nombres"
:::

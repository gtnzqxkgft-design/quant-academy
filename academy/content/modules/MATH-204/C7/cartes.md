## D'un coup {#S1}

:::mission ref=K01 kp=MATH-204.C7:seuil retour=S8 titre="Le lac qui s'est vidé en un an"
Dix ans de calme. Puis plus rien.
--- apres ---
Un système peut encaisser, encaisser, puis **céder** d'un coup. Un lac, une banque, un climat. Le point de rupture se calcule, avant d'y être.
:::

:::predire ref=K02 kp=MATH-204.C7:fleche titre="Le crayon sur sa pointe"
Imagine la scène. Tu retires tes doigts.
--- apres ---
Il y a deux sortes d'équilibres : ceux qui **rattrapent**, et ceux qui **lâchent**.
:::

## Là où plus rien ne bouge {#S2}

:::carte ref=K03/1 kp=MATH-204.C7:equilibre lire=def-equilibre titre="Chercher l'arrêt"
On ne sait pas résoudre cette équation de tête. Tant mieux : on n'en a pas besoin.
:::

:::carte ref=K29/1 kp=MATH-204.C7:equilibre titre="Ce qui entre, ce qui sort"
Une perfusion, et un corps qui élimine.
:::

:::predire ref=K05 kp=MATH-204.C7:equilibre titre="Zéro quoi ?"
Le calcul donne zéro. Reste à savoir de quoi on parle.
--- apres ---
$x$ dit **où** tu es. $x'$ dit **à quelle vitesse** tu en pars.
:::

:::recap refs=P1,K04/1,K03/2 kp=MATH-204.C7:equilibre titre="Trois arrêts"
:::

## Suivre la flèche {#S3}

:::manipuler modele=secante f="x*(6-x)" lettre=x a=1 a_min=0 a_max=5 a_pas=0.5 h=0.5 h_crans=0.5,1 x_min=0 x_max=6 y_min=0 y_max=10 sans=formule,derivee masquer=taux nom_x="stock" nom_y="croissance" ref=K07 kp=MATH-204.C7:fleche titre="Le banc de poissons"
Trouve le stock qui grandit le plus vite.
--- apres ---
Peu de poissons, peu de parents. Trop de poissons, plus rien à manger. Le meilleur est au **milieu**.
:::

:::classer ref=K06 kp=MATH-204.C7:fleche titre="Monter, descendre, rester"
Un signe par départ. Rien de plus.
:::

:::carte ref=K08/1 kp=MATH-204.C7:fleche figure=ligne lire=prop-signe titre="Tout le futur sur une ligne"
Au-dessus de l'axe, on va à droite. En dessous, à gauche.
:::

:::recap refs=P2,K08/2,K08/3 kp=MATH-204.C7:fleche titre="Où finit-on ?"
:::

## Le test de la pente {#S4}

:::carte ref=K09/1 kp=MATH-204.C7:pente lire=prop-pente titre="Un seul nombre pour juger"
À l'équilibre, regarde si la courbe monte ou descend.
:::

:::estompe ref=K10 kp=MATH-204.C7:pente montrer=0 titre="Deux équilibres, deux verdicts"
**L'idée** : trouver les arrêts, dériver, lire le signe.
--- etape but="Les arrêts" ---
$-(x - 1)(x - 3) = 0$ : $1$ et $3$.
--- etape but="La pente en 1" ---
$-2x + 4$ donne $2$ : il repousse.
--- etape but="La pente en 3" ---
$-6 + 4 = -2$ : il attire.
:::

:::piege ref=K11 kp=MATH-204.C7:pente confiance=oui titre="Une pente qui monte"
Monter, d'habitude, c'est plutôt bon signe.
--- apres ---
Pente **négative** : à droite on revient, à gauche on revient. C'est elle qui rattrape.
:::

:::carte ref=K12/1 kp=MATH-204.C7:pente titre="Le temps de revenir"
Tout près de l'équilibre, l'équation redevient la plus simple du monde.
:::

:::recap refs=P3,K09/2,K12/2 kp=MATH-204.C7:pente titre="Juger et mesurer"
:::

## Le point de rupture {#S5}

:::carte ref=K13/1 kp=MATH-204.C7:seuil lire=def-seuil titre="La pêche de trop"
Pêcher, c'est descendre toute la courbe d'un cran.
:::

:::classer ref=K14 kp=MATH-204.C7:seuil titre="Deux, un, zéro"
Une ligne horizontale, et une bosse.
:::

:::carte ref=K15/1 kp=MATH-204.C7:seuil titre="Où le stock s'arrête"
Deux équilibres. Un seul est fréquentable.
:::

:::piege ref=K16 kp=MATH-204.C7:seuil confiance=oui titre="Revenir en arrière"
On a compris l'erreur. On remet tout comme avant.
--- apres ---
Certains chemins ne se font que dans un sens. Il faut souvent **bien plus** d'efforts pour réparer que pour casser.
:::

:::recap refs=P4,K13/2,K15/2 kp=MATH-204.C7:seuil titre="Avant de fixer un quota"
:::

## Lièvres et lynx {#S6}

:::predire ref=K21 kp=MATH-204.C7:jacobienne titre="Qui mange qui"
Deux espèces, deux équations, et un produit $xy$ au milieu.
--- apres ---
Le produit $xy$ empêche de résoudre. Mais **tout près** de l'équilibre, une matrice suffit.
:::

:::carte ref=K17/1 kp=MATH-204.C7:jacobienne titre="La paix armée"
Il existe un nombre de lynx pour lequel les lièvres ne bougent plus.
:::

:::exemple ref=K18/1 kp=MATH-204.C7:jacobienne pourquoi_apres=2 titre="Dériver sans se perdre"
Exemple : $x' = x(7 - 3y)$, au point $(4 ; 1)$. À toi ensuite.
--- etape but="Par rapport à x" ---
$y$ est figé : $7 - 3y = 4$.
--- etape but="Par rapport à y" ---
$x$ est figé : $-3x = -12$.
--- etape but="La première ligne" ---
$(4 \quad -12)$. La seconde vient de $y'$.
:::

:::estompe ref=K31 kp=MATH-204.C7:jacobienne montrer=0 titre="La matrice en entier"
**L'idée** : quatre dérivées, puis le chapitre précédent.
--- etape but="Le coin en haut à droite" ---
$-x$ au point $(9 ; 4)$ : $-9$.
--- etape but="Le coin en bas à gauche" ---
$y = 4$.
--- etape but="La rotation" ---
$\sqrt{9 \times 4} = 6$.
:::

:::carte ref=K30/1 kp=MATH-204.C7:jacobienne figure=cycle lire=prop-jacobienne titre="Combien d'années pour un tour ?"
Suis la boucle : les lynx montent toujours **après** les lièvres.
:::

:::classer ref=K20 kp=MATH-204.C7:jacobienne titre="Ce que la matrice ose dire"
La matrice est une copie simplifiée. Parfois, le détail effacé comptait.
:::

:::recap refs=P5,K19/1,K17/2 kp=MATH-204.C7:jacobienne titre="Près de l'équilibre"
:::

## Le pendule, en bas et en haut {#S7}

:::classer ref=K23 kp=MATH-204.C7:pendule titre="Trois pendules"
Demande-toi vers où le poids tire.
:::

:::carte ref=K22/1 kp=MATH-204.C7:pendule lire=prop-petits titre="Oublier le sinus"
Pour un petit angle, $\sin\theta$ et $\theta$ sont presque le même nombre.
:::

:::carte ref=K24/1 kp=MATH-204.C7:pendule titre="Au sommet"
Même pendule, même équation. Un signe a changé.
:::

:::piege ref=K26 kp=MATH-204.C7:pendule confiance=oui titre="Lâché de très haut"
On t'a appris que la durée ne dépend pas de l'angle.
--- apres ---
Linéariser, c'est regarder à la loupe. Loin de l'équilibre, la loupe **ment**.
:::

:::recap refs=P6,K25/1,K22/2 kp=MATH-204.C7:pendule titre="En bas, puis en haut"
:::

## Comme en examen {#S8}

:::carte ref=K28/1 kp=MATH-204.C7:pente titre="Près du seuil"
L'équilibre d'abord. La pente ensuite.
:::

:::carte ref=K27/1 kp=MATH-204.C7:pendule titre="L'air ralentit tout"
Une somme de racines, et une moitié.
:::

:::carte ref=K15/3 kp=MATH-204.C7:seuil titre="Le stock de croisière"
Le plus grand, ou le plus petit ?
:::

:::carte ref=K25/2 kp=MATH-204.C7:pendule titre="La chute du crayon"
Une multiplication énorme, en très peu de temps.
:::

:::recap refs=K09/3,K19/2,K24/2 kp=MATH-204.C7:pente titre="Trois verdicts"
:::

## Un centième de trop {#S1}

:::mission ref=K01 kp=MATH-302.C5:sensible retour=S3 titre="Un centième de trop"
Le calcul est juste. Le capteur, lui, s'est trompé d'un rien.
--- apres ---
Certains systèmes grossissent les petites erreurs. Un seul nombre, le conditionnement, le dit d'avance.
:::

:::predire ref=K02 kp=MATH-302.C5:sensible figure=deux-droites titre="Deux droites au feutre"
Imagine que chaque trait est un peu flou.
--- apres ---
Un système fragile, ce sont deux droites presque parallèles : deux équations qui disent presque la même chose.
:::

## L'erreur qui grossit {#S2}

:::estompe ref=K03 kp=MATH-302.C5:sensible montrer=0 titre="Suivre l'erreur"
**L'idée** : on divise par un petit nombre, donc tout grossit, l'erreur aussi.
--- etape but="Sans erreur" ---
$0{,}01 \div 0{,}01 = 1$.
--- etape but="Avec l'erreur" ---
$0{,}02 \div 0{,}01 = 2$.
--- etape but="Comparer" ---
$1 \div 0{,}01 = 100$ : l'erreur a été multipliée par cent.
:::

:::carte ref=K04/1 kp=MATH-302.C5:sensible titre="Prévoir la casse"
Pas besoin de tout résoudre : soustrais.
:::

:::recap refs=P1,K04/2 kp=MATH-302.C5:sensible titre="Un petit diviseur"
:::

## Un nombre pour le dire {#S3}

:::carte ref=K05/1 kp=MATH-302.C5:nombre lire=def-cond titre="Le conditionnement"
Tu connais déjà les étirements : ce sont les valeurs singulières.
:::

:::exemple ref=K06 kp=MATH-302.C5:nombre pourquoi_apres=1 titre="Deux cases égales"
Voici $\begin{pmatrix} 8 & 6 \\ 6 & 8 \end{pmatrix}$.
--- etape but="Le plus grand étirement" ---
Direction $(1 \,; 1)$ : $8 + 6 = 14$.
--- etape but="Le plus petit" ---
Direction $(1 \,; -1)$ : $8 - 6 = 2$.
--- etape but="Le rapport" ---
$14 \div 2 = 7$.
:::

:::carte ref=K07/1 kp=MATH-302.C5:nombre lire=prop-erreur titre="Ce que ce nombre annonce"
Il parle d'erreurs **relatives**, en pour cent.
:::

:::classer ref=K08 kp=MATH-302.C5:nombre titre="Solide ou fragile ?"
Compare le plus grand et le plus petit étirement.
:::

:::piege ref=K09 kp=MATH-302.C5:nombre confiance=oui titre="Presque zéro"
Un déterminant minuscule fait peur.
--- apres ---
Le déterminant mesure une taille. Le conditionnement mesure une forme : l'ellipse est-elle ronde, ou écrasée ?
:::

:::piege ref=K10 kp=MATH-302.C5:nombre confiance=oui titre="Trop beau"
Plus petit, donc plus solide ?
--- apres ---
La valeur 1 est la meilleure possible. En dessous, c'est la division qui est à l'envers.
:::

:::recap refs=P2,K06/2 kp=MATH-302.C5:nombre titre="Calculer le conditionnement"
:::

## Compter les chiffres justes {#S4}

:::predire ref=K11 kp=MATH-302.C5:chiffres titre="Une addition toute simple"
Écris-la d'abord dans ta tête.
--- apres ---
L'ordinateur compte en base 2, avec un nombre limité de chiffres. L'erreur est minuscule, mais elle est là dès le départ.
:::

:::carte ref=K12/1 kp=MATH-302.C5:chiffres lire=prop-chiffres titre="Ce qu'il reste"
L'erreur grossit : des chiffres justes disparaissent.
:::

:::manipuler modele=fonction famille=affine m=-1 p=16 x=0 x_min=0 x_max=16 x_pas=1 y_min=0 y_max=20 nom_x="zéros" nom_y="chiffres justes" niveau=6 sans=formule,racines masquer=antecedent ref=K13 kp=MATH-302.C5:chiffres titre="Jusqu'où peut-on aller ?"
Ajoute des zéros au conditionnement, et regarde les chiffres fondre.
--- apres ---
C'est une règle de prudence : elle décrit le pire cas.
:::

:::carte ref=K14/1 kp=MATH-302.C5:chiffres titre="La soustraction dangereuse"
Deux nombres presque jumeaux.
:::

:::recap refs=P3,K14/2 kp=MATH-302.C5:chiffres titre="Compter ce qui reste"
:::

## Choisir la bonne méthode {#S5}

:::piege ref=K15 kp=MATH-302.C5:nombre confiance=oui titre="La vérification qui rassure"
Tu remplaces, et ça tombe presque juste.
--- apres ---
Quand le système est fragile, beaucoup de $x$ très différents donnent presque le même $b$.
:::

:::carte ref=K16/1 kp=MATH-302.C5:choisir lire=prop-carre titre="Le prix du carré"
Tu as déjà vu $A^{T}A$ dans la régression.
:::

:::estompe ref=K17 kp=MATH-302.C5:choisir montrer=0 titre="Quatre chiffres, ou huit"
**L'idée** : mesurer la fragilité de $X$, puis celle de son carré.
--- etape but="Celle de la table" ---
$10 \div 0{,}001 = 10\,000$.
--- etape but="Celle du carré" ---
Quatre zéros, plus quatre zéros : huit.
--- etape but="Ce qui reste" ---
$16 - 8 = 8$ chiffres justes, au pire.
:::

:::predire ref=K18 kp=MATH-302.C5:choisir titre="La belle formule"
Au tableau, $x = A^{-1}b$. Et dans la machine ?
--- apres ---
En Python, `numpy.linalg.solve(A, b)` résout directement, sans fabriquer l'inverse.
:::

:::carte ref=K19 kp=MATH-302.C5:choisir titre="La routine du professionnel"
Cinq gestes, dans le bon ordre.
:::

:::recap refs=P4,K16/2 kp=MATH-302.C5:choisir titre="Au carré"
:::

## Réparer {#S6}

:::predire ref=K23 kp=MATH-302.C5:reparer titre="Le portefeuille qui s'emballe"
Un ordinateur obéit, sans se méfier.
--- apres ---
Une toute petite différence de prévision, entre deux actions presque jumelles, devient un pari géant.
:::

:::estompe ref=K22 kp=MATH-302.C5:reparer montrer=0 titre="Pourquoi il s'emballe"
**L'idée** : les deux directions $(1 \,; 1)$ et $(1 \,; -1)$.
--- etape but="Ensemble" ---
$1 + 0{,}99 = 1{,}99$.
--- etape but="L'une contre l'autre" ---
$1 - 0{,}99 = 0{,}01$.
--- etape but="Le rapport" ---
$1{,}99 \div 0{,}01 = 199$.
:::

:::carte ref=K21/1 kp=MATH-302.C5:reparer lire=prop-diagonale titre="Épaissir la diagonale"
On ajoute le même petit nombre partout sur la diagonale.
:::

:::carte ref=K24 kp=MATH-302.C5:reparer titre="Une erreur choisie"
On change un peu le problème, exprès.
:::

:::recap refs=P5,K21/2 kp=MATH-302.C5:reparer titre="Avant, après"
:::

## Comme un quant {#S7}

:::carte ref=K20 kp=MATH-302.C5:choisir titre="Un message d'erreur"
Le programme s'arrête, au milieu de la nuit.
:::

:::carte ref=K25/1 kp=MATH-302.C5:reparer titre="Trop d'actions, pas assez de jours"
Compte les directions que la table peut vraiment montrer.
:::

:::carte ref=K26 kp=MATH-302.C5:reparer titre="Le premier geste"
Avant de réparer, cherche d'où vient la fragilité.
:::

:::carte ref=K27/1 kp=MATH-302.C5:chiffres titre="Ce que tu peux promettre"
Deux sources d'erreur : la machine, et tes mesures.
:::

:::carte ref=K28/1 kp=MATH-302.C5:nombre titre="Attention au signe"
Une valeur propre peut être négative. Un étirement, non.
:::

:::carte ref=K29 kp=MATH-302.C5:sensible titre="Des positions folles"
Tu reconnais le symptôme ?
:::

:::carte ref=K30/1 kp=MATH-302.C5:nombre titre="Mesurer sans calculer"
Secoue un peu les données, et regarde.
:::

:::recap refs=K25/2,K27/2,K30/2 kp=MATH-302.C5:reparer titre="Trois réflexes"
:::

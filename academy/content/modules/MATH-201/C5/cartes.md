## La flèche qui garde sa direction {#S1}

:::mission ref=K01 kp=MATH-201.C5:puissances retour=S7 titre="Un bond, puis une chute"
La première année, la population bondit de $170$ %. La deuxième, elle recule de près de $8$ %. Le maire veut un rythme pour les vingt ans à venir. Que fait écrire la biologiste ?
--- apres ---
Deux années ne disent rien du rythme final : elles mélangent deux comportements. Séparés, chacun se réduit à un nombre. À la longue, le plus grand en valeur absolue commande.
:::

:::predire ref=K02 kp=MATH-201.C5:direction titre="Deux groupes, un an plus tard"
Même vallée, même règle, deux départs différents. Fais l'année toi-même.
--- apres ---
Un des deux groupes grandit sans changer de forme : pour lui, toute la règle tient en **un seul nombre**. Existe-t-il de tels groupes pour n'importe quelle matrice ? Partons à la chasse.
:::

:::manipuler modele=matrice a=4 b=1 c=2 d=3 vx=1 vy=0 vy_min=-3 vy_max=3 vy_pas=1 sans=aire ref=K03 kp=MATH-201.C5:direction titre="La chasse aux flèches droites"
La matrice tord presque toutes les flèches. Règle la seconde composante de $v$ et cherche celles dont l'image reste sur la **même droite**. Va jusqu'au bout des deux côtés.
--- apres ---
Presque toutes les flèches dévient. Deux droites seulement résistent, et sur chacune la matrice se contente de multiplier.
:::

:::carte ref=K04/1 kp=MATH-201.C5:direction lire=def-propre titre="Les mots : vecteur propre, valeur propre"
Un vecteur **non nul** $v$ est un **vecteur propre** de $A$ s'il ressort sur sa propre droite :
$$Av = \lambda v.$$
Le nombre $\lambda$ (« lambda ») est sa **valeur propre**. Le cours de vecteurs mettait une flèche au-dessus de $v$ ; les livres de licence n'en mettent plus.
:::

:::classer ref=K05 kp=MATH-201.C5:direction titre="Propre, ou pas ?"
Quatre vecteurs passent dans la même matrice. Calcule chaque image, puis compare-la au départ. Deux cas sont là pour te faire hésiter.
:::

:::pont ref=K06 kp=MATH-201.C5:direction domaine=physique figure=chariots titre="Trois ressorts, deux chariots"
Pousse un chariot, l'autre bouge aussi : tout se mélange. Cherche les déplacements que les ressorts ramènent sans rien mélanger.
--- apres ---
Chaque vecteur propre est une façon pure de vibrer, avec son propre rythme. Une structure secouée à l'un de ces rythmes peut vibrer de plus en plus fort : on les calcule avant de construire un pont.
:::

## Le nombre qui fait tout écraser {#S2}

:::predire ref=K07 kp=MATH-201.C5:polynome titre="Attaquer par le nombre"
Essayer des flèches une par une ne marche que si la réponse est simple. Changeons de prise : on cherche $\lambda$ **avant** $v$. Retire un nombre sur la diagonale et observe.
--- apres ---
Si $Av = 5v$, alors $(A - 5I)v = 0$. Une matrice qui écrase un vecteur non nul n'est pas inversible : son déterminant est nul. Le bon nombre se trahit ainsi, sans connaître $v$.
:::

:::manipuler modele=fonction famille=trinome a=1 b=-0.7 c=-0.6 x=0 x_min=-1 x_max=2 x_pas=0.1 y_min=-1 y_max=2 lettre=t sans=racines,delta,sommet nom_x="nombre essayé" nom_y=déterminant ref=K08 kp=MATH-201.C5:polynome titre="Les deux nombres de la vallée"
Voici le déterminant de $M - tI$ pour la vallée des cigognes. Fais varier le nombre essayé $t$ et repère où le déterminant s'annule. Cherche des deux côtés de $0$.
--- apres ---
Le nombre positif est celui du groupe qui grandit sans changer de forme. Mais l'autre est **négatif** : quel groupe d'oiseaux serait multiplié par un nombre négatif ? Ce passager clandestin explique les sauts du relevé. On le démasque bientôt.
:::

:::carte ref=K09/1 kp=MATH-201.C5:polynome lire=def-polynome titre="Le mot : polynôme caractéristique"
$\lambda$ est valeur propre exactement quand $\det(A - \lambda I) = 0$. En taille $2$, avec la **trace** $s$ (somme de la diagonale) :
$$\lambda^2 - s\lambda + \det A = 0.$$
Le membre de gauche est le **polynôme caractéristique**. Tu sais déjà résoudre la suite.
:::

:::carte ref=K10 kp=MATH-201.C5:polynome lire=prop-determinant titre="La preuve, à remonter"
Les cinq lignes sont là, mélangées. Tu connais déjà chaque maillon : le noyau, l'inverse, le déterminant. Chaque ligne s'appuie sur la précédente.
:::

:::exemple ref=K11 kp=MATH-201.C5:polynome pourquoi_apres=3 titre="Deux valeurs, sans une seule flèche"
$$A = \begin{pmatrix} 1 & -2 \\ 3 & 6 \end{pmatrix}$$
--- etape but="Retirer t sur la diagonale" ---
$(1 - t)(6 - t) - (-2) \times 3 = t^2 - 7t + 12$.
--- etape but="Résoudre" ---
$\Delta = 49 - 48 = 1$, donc $t = \dfrac{7 - 1}{2} = 3$ ou $t = \dfrac{7 + 1}{2} = 4$.
--- etape but="Contrôler en dix secondes" ---
Somme : $3 + 4 = 7$, la trace. Produit : $3 \times 4 = 12$, le déterminant.
:::

:::piege ref=K12/1 kp=MATH-201.C5:polynome confiance=oui titre="Le réflexe du pivot"
--- apres ---
Une matrice triangulaire montre bien ses valeurs propres sur sa diagonale. Mais le pivot fabrique une **autre** matrice : le noyau reste, les valeurs propres changent. Retire $t$ d'abord, calcule ensuite.
:::

:::recap refs=P1,K04/2 titre="Sans regarder"
:::

## Toutes les flèches d'une valeur {#S3}

:::predire ref=K13 kp=MATH-201.C5:espace-propre titre="Le passager clandestin"
Tu connais le nombre : $-0{,}5$. Il manque la flèche. Écris $Mv = -0{,}5\,v$ ligne par ligne et résous.
--- apres ---
Quatre jeunes de plus, une adulte de moins : un **écart** entre deux populations. Chaque année, il change de signe et fond de moitié. Garde-le en tête, il va resservir.
:::

:::carte ref=K14/1 kp=MATH-201.C5:espace-propre lire=def-espace-propre titre="La page du livre : sous-espace propre"
« Soit $\lambda$ une valeur propre de $A$. On appelle **sous-espace propre** associé à $\lambda$ l'ensemble $E_\lambda = \mathrm{Ker}(A - \lambda I)$. »

Traduis : toutes les flèches multipliées par $\lambda$, plus $0$. Un noyau, donc un calcul que tu as déjà fait.
:::

:::estompe ref=K15 kp=MATH-201.C5:espace-propre montrer=0 titre="Trois équations, combien d'idées ?"
En taille $3$, une valeur peut garder plus qu'une droite. **L'idée** : écrire $A - \lambda I$, puis compter les inconnues libres.
--- etape but="Retirer 1 sur la diagonale" ---
Il ne reste que des $1$ : trois fois la même équation, $x + y + z = 0$.
--- etape but="Compter" ---
Trois inconnues, un pivot : deux inconnues libres. $E_1$ est un plan.
--- etape but="Passer à 4" ---
$-2x + y + z = 0$ et ses deux sœurs sont vérifiées par $x = y = z$ : $E_4$ est la droite de $(1\,; 1\,; 1)$.
:::

:::piege ref=K16 kp=MATH-201.C5:espace-propre confiance=oui titre="Une valeur qui compte double"
--- apres ---
Le même polynôme, deux matrices, deux réponses. Une valeur comptée deux fois **peut** donner deux directions ; seul le noyau le dit.
:::

:::pont ref=K17 kp=MATH-201.C5:espace-propre domaine=finance titre="Le risque a ses directions"
Deux titres bougent souvent ensemble. « Ensemble » : tu achètes les deux. « Écart » : tu achètes l'un et tu vends l'autre, pour le même montant. Laquelle des deux positions secoue le plus ?
--- apres ---
Chaque direction propre porte sa part de risque, et l'autre n'y ajoute rien. Avec beaucoup de titres, la plus grande valeur propre raconte souvent « tout monte ou tout baisse en même temps ».
:::

## Assez de directions ? {#S4}

:::predire ref=K18 kp=MATH-201.C5:diagonaliser figure=italique titre="Les matrices qui gardent assez"
Pour décomposer n'importe quel départ du plan, il faut une **base** : deux directions gardées, pas une. Sur la figure, l'écriture italique : chaque flèche pleine devient la flèche en tirets.
--- apres ---
Une matrice peut garder toutes les directions, deux, une seule, ou aucune. On ne peut donc pas promettre une base à l'avance. Mais il existe un signe qui la garantit.
:::

:::manipuler modele=fonction famille=trinome a=1 b=-6 c=5 c_min=5 c_max=12 c_pas=1 x_min=-1 x_max=7 y_min=-5 y_max=12 lettre=t sans=sommet nom_x="nombre essayé" nom_y=déterminant nom_zero="valeur propre" ref=K19 kp=MATH-201.C5:polynome titre="Quand les valeurs se rejoignent"
Toutes ces matrices ont la trace $6$. Monte le déterminant $c$ et suis les deux valeurs propres.
--- apres ---
Deux valeurs, puis une seule, puis plus aucune. La matrice du quart de tour est dans ce dernier cas : aucune flèche réelle ne garde sa droite.
:::

:::estompe ref=K20 kp=MATH-201.C5:independants montrer=0 titre="Deux valeurs différentes, deux vraies directions"
**L'idée** : supposer que les deux vecteurs se compensent, faire passer cette égalité dans la matrice, et voir qu'elle ne tient plus. Fais-le d'abord avec des nombres.
--- etape but="Appliquer A" ---
De $au + bv = 0$, on tire $a\lambda u + b\mu v = 0$.
--- etape but="Multiplier par λ" ---
La ligne de départ donne aussi $a\lambda u + b\lambda v = 0$.
--- etape but="Soustraire" ---
$b(\mu - \lambda)v = 0$. Or $\mu \neq \lambda$ et $v \neq 0$ : $b = 0$. Il reste $au = 0$, donc $a = 0$. La famille est libre.
:::

:::predire ref=K21 kp=MATH-201.C5:diagonaliser titre="La vallée dans son propre repère"
Prends pour base les deux directions de la vallée, $(5\,; 3)$ et $(4\,; -1)$. Chaque colonne de la nouvelle matrice dit où va un vecteur de la base, **en nouvelles coordonnées**. Presque rien à calculer.
--- apres ---
Quatre nombres et des mélanges au départ ; deux nombres et aucun mélange à l'arrivée. Rien n'a changé dans la vallée, seulement la façon de la regarder.
:::

:::carte ref=K22 kp=MATH-201.C5:diagonaliser lire=def-diagonalisable titre="La page du livre : diagonalisable"
« $A$ est **diagonalisable** s'il existe $P$ inversible et $D$ diagonale telles que $A = PDP^{-1}$. »

Traduis : assez de vecteurs propres pour une base. Ils forment les colonnes de $P$, et leurs valeurs, **dans le même ordre**, la diagonale de $D$. $P$ traduit du nouveau vers l'ancien.
:::

:::estompe ref=K23 kp=MATH-201.C5:diagonaliser montrer=1 titre="Une diagonalisation, avec un peu d'aide"
$$A = \begin{pmatrix} 4 & -2 \\ 1 & 1 \end{pmatrix}$$
--- etape but="Les valeurs" ---
$t^2 - 5t + 6 = (t - 3)(t - 2)$ : les valeurs propres sont $3$ et $2$.
--- etape but="Les vecteurs" ---
Pour $3$ : $x - 2y = 0$, donc $(2\,; 1)$. Pour $2$ : $2x - 2y = 0$, donc $(1\,; 1)$.
--- etape but="Le retour" ---
$P = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ a pour déterminant $1$, donc $P^{-1} = \begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix}$.
:::

:::python kp=MATH-201.C5:diagonaliser titre="La machine trouve-t-elle les mêmes flèches ?"
```python
import numpy as np
M = np.array([[0, 2], [0.3, 0.7]])
val, vec = np.linalg.eig(M)
print(val.real.round(3))
print((vec / vec[1]).real.round(3))
```
```sortie
[-0.5  1.2]
[[-4.     1.667]
 [ 1.     1.   ]]
```
--- apres ---
Une valeur par colonne. $(-4\,; 1)$ et $(1{,}667\,; 1)$ ont d'autres longueurs que $(4\,; -1)$ et $(5\,; 3)$, mais les mêmes droites. L'ordre des valeurs n'est pas garanti ; `.real` est là parce que `eig` peut répondre en nombres complexes.
:::

:::recap refs=P2,P3 titre="Sans regarder"
:::

## Répéter cent fois {#S5}

:::manipuler modele=combinaison ux=5 uy=3 vx=4 vy=-1 wx=0 wy=17 a=0 a_min=-1 a_max=6 a_pas=1 b=0 b_min=-6 b_max=2 b_pas=1 ref=K24 kp=MATH-201.C5:puissances titre="Démonter le lâcher"
Les $17$ adultes ne sont sur aucune des deux directions. Dose le groupe stable $(5\,; 3)$ et l'écart $(4\,; -1)$ pour les fabriquer exactement.
--- apres ---
Le départ est démonté en deux pièces, et tu sais ce que chacune devient : l'une est multipliée par $1{,}2$, l'autre par $-0{,}5$. Répéter la règle, c'est maintenant répéter deux multiplications.
:::

:::estompe ref=K25 kp=MATH-201.C5:puissances montrer=1 titre="Dix ans, sans dix tableaux"
**L'idée** : décomposer, multiplier chaque part par sa valeur propre à la puissance dix, recomposer.
--- etape but="Compter les femelles de chaque part" ---
$4 \times (5 + 3) = 32$ d'un côté, $-5 \times (4 - 1) = -15$ de l'autre. Total : $17$.
--- etape but="Multiplier dix fois" ---
$32 \times 1{,}2^{10} \approx 198{,}1$ et $-15 \times (-0{,}5)^{10} \approx -0{,}01$.
--- etape but="Recomposer" ---
Environ $198{,}1$ femelles. Les dix tableaux donnent $198{,}12$ : c'est le même nombre.
:::

:::carte ref=K26 kp=MATH-201.C5:puissances lire=def-dominante figure=zigzag titre="Le zigzag, expliqué"
La valeur propre la plus grande **en valeur absolue**, quand elle est seule à ce niveau, est la **dominante**. À la longue, elle commande, sauf si le départ n'a aucune part dessus. L'autre part s'efface ici en changeant de signe : le point saute de part et d'autre de la droite.
:::

:::estompe ref=K27 kp=MATH-201.C5:puissances montrer=0 titre="La formule des puissances, prouvée"
**L'idée** : écrire les produits à la suite et regarder ce qui se détruit au milieu.
--- etape but="Rang 1" ---
$A = PDP^{-1}$ : la formule $A^n = PD^nP^{-1}$ est vraie pour $n = 1$.
--- etape but="D'un rang au suivant" ---
$A^{n+1} = A^n A = PD^n\,P^{-1}P\,DP^{-1} = PD^{n+1}P^{-1}$.
--- etape but="Conclure" ---
Vraie au rang $1$, et chaque rang entraîne le suivant : elle est vraie pour tous. C'est une **récurrence**.
:::

:::piege ref=K28/1 kp=MATH-201.C5:puissances confiance=oui titre="Le raccourci de la calculatrice"
--- apres ---
Élever chaque case à la puissance ne marche que pour une matrice diagonale : là, rien ne se mélange. C'est tout l'intérêt de passer par $D$.
:::

:::recap refs=P4,K12/2 titre="Sans regarder"
:::

## Vers l'équilibre {#S6}

:::predire ref=K29 kp=MATH-201.C5:transition figure=deux-lacs titre="Deux lacs"
Exemple fictif. Les oiseaux passent d'un lac à l'autre selon les parts écrites sur les flèches. Suis le lac $1$, année après année, puis devine la fin.
--- apres ---
L'écart avec la part finale vaut $40$, puis $20$, puis $10$ points : il est divisé par deux chaque année. Un nombre qui multiplie un écart à chaque pas : c'est une valeur propre.
:::

:::carte ref=K30/1 kp=MATH-201.C5:transition lire=def-transition titre="Le mot : matrice de transition"
$$T = \begin{pmatrix} 0{,}8 & 0{,}3 \\ 0{,}2 & 0{,}7 \end{pmatrix}$$
Une colonne par **départ**, et chaque colonne fait $1$ (certains livres rangent les départs en lignes). L'équilibre vérifie $Tx = x$ : un vecteur propre de valeur $1$. L'**autre** valeur propre donne la vitesse.
:::

:::estompe ref=K31 kp=MATH-201.C5:transition montrer=0 titre="Pourquoi 1 est toujours là"
**L'idée** : montrer que $\det(T - I) = 0$ sans connaître les parts, seulement parce que personne ne disparaît.
--- etape but="Retirer 1 sur la diagonale" ---
Chaque colonne de $T$ fait $1$. Chaque colonne de $T - I$ fait donc $0$.
--- etape but="Additionner les lignes" ---
La somme de toutes les lignes est une ligne de zéros : les lignes sont liées.
--- etape but="Conclure" ---
$\det(T - I) = 0$ : $1$ est valeur propre. En taille $2$, l'autre est la trace moins $1$.
:::

:::piege ref=K32 kp=MATH-201.C5:transition confiance=oui titre="Équilibre, donc immobile ?"
--- apres ---
À l'équilibre, les **parts** ne bougent plus ; les oiseaux, si. Et une matrice de transition n'y conduit pas forcément : avec $-1$ pour seconde valeur propre, l'écart change de signe sans jamais fondre.
:::

:::pont ref=K33 kp=MATH-201.C5:transition domaine=finance titre="La bourse se souvient-elle d'hier ?"
Données réelles, clôtures du S&P 500 de 2007 à 2013. Deux états : séance de hausse, séance sans hausse. La seconde valeur propre mesure ce qui reste d'hier.
--- apres ---
Un écart multiplié par $-0{,}05$ environ disparaît dès le lendemain. Sur ces sept années, la séance d'hier ne disait presque rien de celle d'aujourd'hui.
:::

:::travail duree=30 titre="Ta population à deux états"
Invente une population ou une clientèle à deux états. Écris sa matrice, trouve ses deux directions, prédis dix ans, puis fais les trois premières années à la main.
--- grille ---
- Le sens des colonnes est écrit : départ ou arrivée.
- L'égalité $Av = \lambda v$ est vérifiée par un calcul pour chaque vecteur propre.
- La formule redonne exactement les nombres de la première année.
- Une limite du modèle est écrite en une phrase.
--- apres ---
Si tes deux valeurs propres ne sont pas réelles ou se confondent, change un seul nombre de ta matrice et recommence : c'est un résultat, pas un échec.
:::

:::recap refs=P5,K14/2 titre="Sans regarder"
:::

## Comme un quant {#S7}

:::carte ref=K34 kp=MATH-201.C5:direction titre="À toi : une machine qui se répète"
Appliquer cette matrice deux fois revient à l'appliquer une fois. Aucun nombre n'est donné, et pourtant ses valeurs propres sont presque connues.
:::

:::carte ref=K35 kp=MATH-201.C5:espace-propre titre="À toi : tous opposés à tous"
Deux titres peuvent faire exactement le contraire l'un de l'autre. Mais quatre, deux à deux ?
:::

:::carte ref=K36 kp=MATH-201.C5:espace-propre titre="À toi : cent titres, un seul mouvement"
La trace additionne tous les risques. Quelle part tient dans une seule direction ?
:::

:::carte ref=K37 kp=MATH-201.C5:puissances titre="À toi : une suite et son dixième terme"
Chaque terme dépend des deux précédents. Range deux termes voisins dans un vecteur : la suite devient une matrice que l'on répète.
:::

:::carte ref=K38 kp=MATH-201.C5:polynome confiance=oui titre="À toi : un seul budget pour la vallée"
La commune ne peut financer qu'une action. Compare les rythmes à la longue, pas les pourcentages de l'affiche.
:::

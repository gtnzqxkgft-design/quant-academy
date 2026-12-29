## Un milliard de noms {#S1}

:::mission ref=K01 kp=MATH-205.C7:moitie retour=S4 titre="L'annuaire de la planète"
Un milliard de noms, dans l'ordre alphabétique. Tu en cherches un.
--- apres ---
Couper en deux est l'une des idées les plus puissantes de l'informatique. Entre une bonne méthode et une mauvaise, il peut y avoir une seconde, ou un siècle.
:::

:::predire ref=K02 kp=MATH-205.C7:croissance titre="La course"
L'un part très en retard.
--- apres ---
Quand on parle de croissance, on ne regarde pas le départ, mais la **fin** de la course.
:::

## Et si c'était dix fois plus gros ? {#S2}

:::classer ref=K03 kp=MATH-205.C7:croissance titre="Doubler la taille"
Trois programmes. On leur donne deux fois plus de travail.
:::

:::carte ref=K04/1 kp=MATH-205.C7:croissance titre="Dix fois plus de clients"
Le programme marchait très bien en test. Et le jour du lancement ?
:::

:::manipuler modele=fonction famille=trinome a=1 b=0 c=0 x=10 x_min=0 x_max=24 x_pas=1 y_min=0 y_max=600 nom_x="noms" nom_y="comparaisons" niveau=400 sans=racines,delta,sommet,formule masquer=antecedent ref=K06 kp=MATH-205.C7:croissance titre="Un ordinateur quatre fois plus rapide"
Pars de $10$ noms, et monte jusqu'à la ligne.
--- apres ---
Une meilleure machine aide peu. Une meilleure **méthode** change tout.
:::

:::piege ref=K05 kp=MATH-205.C7:croissance confiance=oui titre="A contre B"
Ne réponds pas trop vite : fais le calcul.
--- apres ---
Ils sont à égalité pour $n = 100$. Avant, B est meilleur ; après, A gagne pour toujours.
:::

:::recap refs=P1,K04/2 kp=MATH-205.C7:croissance titre="Changer d'échelle"
:::

## Ne garder que l'essentiel {#S3}

:::carte ref=K07 kp=MATH-205.C7:grando titre="Qui pèse vraiment ?"
Trois termes. Un seul compte.
:::

:::carte ref=K08 kp=MATH-205.C7:grando lire=def-grando titre="La notation O"
On jette tout ce qui devient petit.
:::

:::carte ref=K09/1 kp=MATH-205.C7:grando titre="Le facteur caché"
La définition demande un nombre $C$, le même pour tous les $n$.
:::

:::piege ref=K10 kp=MATH-205.C7:grando confiance=oui titre="Au plus"
Une phrase bizarre, mais relis la définition.
--- apres ---
« Il y a au plus mille personnes dans cette salle » est vrai, même si elles sont dix. $O$ est une **borne**, pas une mesure.
:::

:::carte ref=K11 kp=MATH-205.C7:grando titre="Du plus lent au plus rapide"
Imagine $n$ égal à un million.
:::

:::recap refs=P2,K12 kp=MATH-205.C7:grando titre="Simplifier"
:::

## Couper en deux {#S4}

:::carte ref=K13/1 kp=MATH-205.C7:moitie figure=moitie titre="Combien de coupes ?"
Sur le dessin : de $16$ à $1$, en quatre coupes.
:::

:::exemple ref=K14/1 kp=MATH-205.C7:moitie pourquoi_apres=3 titre="Trouver un nom"
Exemple : une liste triée de $100$ noms.
--- etape but="Ce que permet chaque essai" ---
Un essai suffit pour $1$ nom, deux pour $3$, trois pour $7$ : on double, et on ajoute un.
--- etape but="Encadrer" ---
Six essais : $63$ noms. Sept essais : $127$ noms.
--- etape but="Conclure" ---
$100$ est entre les deux : il faut sept essais.
:::

:::carte ref=K15 kp=MATH-205.C7:moitie titre="Mille fois plus grand"
C'est ici que le logarithme devient ton ami.
:::

:::estompe ref=K16 kp=MATH-205.C7:moitie montrer=0 titre="Trier en coupant"
**L'idée** : peu d'étages, le même travail à chaque étage.
--- etape but="Les étages" ---
$8 \to 4 \to 2 \to 1$ : trois coupes.
--- etape but="Le travail d'un étage" ---
Toutes les cartes bougent une fois : $8$.
--- etape but="Le total" ---
$3 \times 8 = 24$.
:::

:::recap refs=P3,K13/2,K14/2 kp=MATH-205.C7:moitie titre="Moitiés"
:::

## Multiplier, puis ajouter {#S5}

:::predire ref=K17 kp=MATH-205.C7:affine titre="Rembourser pour rien"
Chaque mois, tu paies. Et la dette ne bouge pas.
--- apres ---
Cette valeur immobile s'appelle un **point fixe**. Tout se comprend en mesurant l'écart qui t'en sépare.
:::

:::carte ref=K18/1 kp=MATH-205.C7:affine lire=prop-affine titre="La valeur immobile"
Demain égale aujourd'hui : écris l'équation.
:::

:::estompe ref=K19 kp=MATH-205.C7:affine montrer=0 titre="Mesurer l'écart"
**L'idée** : changer de point de départ, pour ne garder qu'une multiplication.
--- etape but="Le point fixe" ---
$\ell = 2\ell + 1$, donc $\ell = -1$.
--- etape but="L'écart au départ" ---
$0 - (-1) = 1$.
--- etape but="Revenir à la suite" ---
$2^5 - 1 = 31$.
:::

:::carte ref=K20/1 kp=MATH-205.C7:affine titre="Les tours de Hanoï"
Une légende parle de $64$ disques d'or. À un geste par seconde, il faudrait des centaines de milliards d'années.
:::

:::piege ref=K21 kp=MATH-205.C7:affine confiance=oui titre="Un euro d'écart"
Juste en dessous de la valeur immobile.
--- apres ---
Si le facteur est plus petit que $1$, l'écart fond : on est attiré. S'il est plus grand que $1$, l'écart grandit : on est **repoussé**.
:::

:::recap refs=P4,K18/2,K20/2 kp=MATH-205.C7:affine titre="Points fixes"
:::

## Deux souvenirs au lieu d'un {#S6}

:::predire ref=K22 kp=MATH-205.C7:deux figure=escalier titre="Monter l'escalier"
Commence par un escalier de deux marches, puis de trois.
--- apres ---
C'est la suite de **Fibonacci**. Chaque terme se souvient des deux précédents : on parle de récurrence d'ordre deux.
:::

:::carte ref=K23/1 kp=MATH-205.C7:deux titre="Un pas à la main"
Avant toute formule, sache calculer le terme suivant.
:::

:::carte ref=K24 kp=MATH-205.C7:deux lire=prop-caracteristique titre="Essayer une puissance"
On parie que la solution ressemble à $r^n$. Que doit valoir $r$ ?
:::

:::carte ref=K25/1 kp=MATH-205.C7:deux titre="Somme et produit"
Tu connais déjà cette équation.
:::

:::estompe ref=K26 kp=MATH-205.C7:deux montrer=0 titre="La formule complète"
**L'idée** : deux racines, puis deux conditions de départ.
--- etape but="Trouver B" ---
$2A + 3B = 1$ avec $A = -B$ : $B = 1$.
--- etape but="Trouver A" ---
$A = -1$.
--- etape but="Sauter au rang 4" ---
$3^4 - 2^4 = 65$.
:::

:::carte ref=K27 kp=MATH-205.C7:deux titre="Un rapport qui se stabilise"
Prends deux termes voisins, et divise.
:::

:::recap refs=P5,K25/2 kp=MATH-205.C7:deux titre="Ordre deux"
:::

## Qui gagne à la longue ? {#S7}

:::carte ref=K28 kp=MATH-205.C7:longterme lire=prop-double titre="Une seule racine"
Il manque une solution. Il faut la fabriquer.
:::

:::carte ref=K29/1 kp=MATH-205.C7:longterme titre="Avec un n devant"
Remplace, tout simplement.
:::

:::piege ref=K30 kp=MATH-205.C7:longterme confiance=oui titre="Cent contre trois"
L'un part de $100$, l'autre de $3$.
--- apres ---
Le coefficient agit une fois, la racine agit à **chaque tour**. À la longue, seule la plus grande racine compte.
:::

:::recap refs=P6,K29/2 kp=MATH-205.C7:longterme titre="Le plus fort"
:::

## Comme un quant {#S8}

:::carte ref=K31/1 kp=MATH-205.C7:longterme titre="Le joueur et la banque"
Un classique des entretiens : une marche au hasard, et deux murs.
:::

:::carte ref=K20/3 kp=MATH-205.C7:affine titre="Encore Hanoï"
Essaie toujours ta formule sur un seul disque.
:::

:::carte ref=K14/3 kp=MATH-205.C7:moitie titre="Une grande liste"
Pense aux puissances de deux.
:::

:::carte ref=K25/3 kp=MATH-205.C7:deux titre="Deux racines"
Somme, produit.
:::

:::recap refs=K18/3,K29/3,K09/2 kp=MATH-205.C7:affine titre="Trois calculs d'examen"
:::

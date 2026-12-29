## Deux courbes jumelles {#S1}

:::mission ref=K01 kp=PROB-303.C3:fausse retour=S7 figure=jumelles titre="Une ressemblance frappante"
Regarde bien les deux courbes avant de répondre.
--- apres ---
Deux séries qui errent se ressemblent souvent sans raison. Avant de comparer deux prix, on vérifie s'ils errent.
:::

:::predire ref=K02 kp=PROB-303.C3:racine titre="0,99 ou 1 ?"
Un centième d'écart entre les deux coefficients.
--- apres ---
Ce centième sépare une série qui revient d'une série qui erre. Le voir demande du temps, et un vrai test.
:::

## Le coefficient qui vaut 1 {#S2}

:::exemple ref=K03/1 kp=PROB-303.C3:racine pourquoi_apres=1 titre="Regarder les variations"
$x_t = 0{,}8\,x_{t-1} + e_t$. On retire $x_{t-1}$ des deux côtés.
--- etape but="La variation" ---
$x_t - x_{t-1} = 0{,}8\,x_{t-1} - x_{t-1} + e_t$.
--- etape but="On regroupe" ---
$x_t - x_{t-1} = -0{,}2\,x_{t-1} + e_t$. Au-dessus de zéro, la série est tirée vers le bas.
:::

:::carte ref=K04/1 kp=PROB-303.C3:racine lire=def-racine titre="Le choc qui reste"
Un même choc, trois mémoires différentes.
:::

:::carte ref=K06 kp=PROB-303.C3:racine titre="Dix ans plus tard"
Une crise, un krach, une découverte.
:::

:::classer ref=K05 kp=PROB-303.C3:racine titre="Combien de différences ?"
Une différence retire un niveau d'errance.
:::

:::recap refs=P1,K03/2,K04/2 kp=PROB-303.C3:racine titre="Coefficient et mémoire"
:::

## Le test {#S3}

:::predire ref=K07 kp=PROB-303.C3:test titre="Qui doit prouver quoi ?"
Un test ressemble à un procès : quelqu'un est présumé innocent.
--- apres ---
On suppose que la série erre. Les données doivent montrer qu'elle revient.
:::

:::estompe ref=K08 kp=PROB-303.C3:test montrer=0 titre="Un test complet"
**L'idée** : le retour est-il assez net pour ne pas être un hasard ?
--- etape but="La statistique" ---
$-0{,}06 \div 0{,}02 = -3$.
--- etape but="Le verdict" ---
$-3 < -2{,}86$ : on rejette.
--- etape but="Le coefficient" ---
$1 + (-0{,}06) = 0{,}94$.
:::

:::carte ref=K09/1 kp=PROB-303.C3:test lire=def-df titre="La statistique"
Le même calcul que pour toute régression.
:::

:::manipuler modele=fonction famille=affine m=50 p=-50 x=1 x_min=0.9 x_max=1 x_pas=0.01 y_min=-6 y_max=1 niveau=-2.86 masquer=antecedent sans=formule ref=K10 kp=PROB-303.C3:test nom_x="coefficient" nom_y="statistique" titre="Passer sous le seuil"
Pars de la marche aléatoire, à droite, et recule.
--- apres ---
Entre 0,95 et 1, la série revient peut-être, mais ce test ne le voit pas.
:::

:::carte ref=K11 kp=PROB-303.C3:test titre="Un seuil plus dur"
Les tables habituelles ne servent pas ici.
:::

:::piege ref=K12 kp=PROB-303.C3:test confiance=oui titre="La conclusion trop rapide"
Une phrase que l'on entend souvent.
--- apres ---
On écrit : « les données ne permettent pas d'écarter la racine unitaire ». C'est plus long, et c'est juste.
:::

:::recap refs=P2,K09/2 kp=PROB-303.C3:test titre="Statistique du test"
:::

## Bien régler le test {#S4}

:::classer ref=K13 kp=PROB-303.C3:reglage titre="Trois réglages"
Regarde le dessin de la série avant de choisir.
:::

:::carte ref=K14 kp=PROB-303.C3:reglage lire=def-adf titre="Le test augmenté"
C'est la version que lancent tous les logiciels, sous le nom ADF.
:::

:::estompe ref=K15 kp=PROB-303.C3:reglage montrer=0 titre="Le poids des années"
**L'idée** : plus de jours, une erreur-type plus petite, une preuve plus nette.
--- etape but="Cent jours" ---
$-0{,}04 \div 0{,}028 \approx -1{,}43$.
--- etape but="Neuf fois plus" ---
$\sqrt{9} = 3$.
--- etape but="Neuf cents jours" ---
$-1{,}4286 \times 3 \approx -4{,}29$.
:::

:::carte ref=K16/1 kp=PROB-303.C3:reglage titre="Allonger la période"
Le coefficient ne change pas, la preuve si.
:::

:::carte ref=K17 kp=PROB-303.C3:reglage titre="Le programme du test"
La même boucle qu'au chapitre 2, avec une autre colonne à expliquer.
:::

:::recap refs=P3,K16/2 kp=PROB-303.C3:reglage titre="Effet de la durée"
:::

## La fausse relation {#S5}

:::predire ref=K18 kp=PROB-303.C3:fausse titre="Quatre mille paires"
Chaque paire est tirée au sort, sans aucun lien.
--- apres ---
Le test habituel suppose des restes sans mémoire. Avec deux marches, cette condition est fausse, et le test ne vaut plus rien.
:::

:::carte ref=K19 kp=PROB-303.C3:fausse lire=def-fallacieuse titre="La trace laissée"
On regarde ce que la droite n'explique pas.
:::

:::carte ref=K20/1 kp=PROB-303.C3:fausse titre="Le signal d'alerte"
Un nombre que le logiciel affiche en bas du tableau.
:::

:::piege ref=K21 kp=PROB-303.C3:fausse confiance=oui titre="Trop beau"
Un tableau que l'on te tend avec le sourire.
--- apres ---
Un R² très haut entre deux prix est une raison de vérifier, pas de se réjouir.
:::

:::carte ref=K22 kp=PROB-303.C3:fausse titre="Le remède"
On garde les mêmes données, regardées autrement.
:::

:::recap refs=P4,K20/2 kp=PROB-303.C3:fausse titre="Durbin-Watson"
:::

## Trancher {#S6}

:::classer ref=K23 kp=PROB-303.C3:choix titre="Deux tests, deux avis"
Pour chacun, demande-toi ce qu'il rejette.
:::

:::carte ref=K24 kp=PROB-303.C3:choix lire=met-choix titre="La bonne marche à suivre"
Cinq gestes, dans l'ordre.
:::

:::piege ref=K25 kp=PROB-303.C3:choix confiance=oui titre="Le réflexe coûteux"
Une habitude qui paraît prudente.
--- apres ---
Trop différencier jette le signal. Pas assez fabrique de faux liens. D'où le test.
:::

:::carte ref=K26/1 kp=PROB-303.C3:choix titre="Tester beaucoup"
Aucune de ces séries ne revient vraiment.
:::

:::recap refs=P5,K26/2 kp=PROB-303.C3:choix titre="Fausses alertes"
:::

## Comme un quant {#S7}

:::estompe ref=K27 kp=PROB-303.C3:test montrer=0 titre="L'écart de deux prix"
**L'idée** : prouver le retour, puis dire en combien de temps.
--- etape but="La preuve" ---
$-0{,}08 \div 0{,}025 = -3{,}2$.
--- etape but="Le coefficient" ---
$1 - 0{,}08 = 0{,}92$.
--- etape but="La demi-vie" ---
$\ln 0{,}5 \div \ln 0{,}92 \approx 8{,}3$ jours.
:::

:::carte ref=K29/1 kp=PROB-303.C3:reglage titre="Combien de jours demander ?"
Avant d'acheter des données, on calcule combien il en faut.
:::

:::piege ref=K28 kp=PROB-303.C3:choix confiance=oui titre="Vingt-cinq gagnants"
Le tableau des résultats est rempli de lignes vertes.
--- apres ---
On compte d'abord ce que le hasard donnerait. Ensuite seulement, on regarde ce qu'il y a de plus.
:::

:::piege ref=K31 kp=PROB-303.C3:choix confiance=oui figure=rupture titre="Le jour où tout change"
La série est calme avant, et calme après.
--- apres ---
Un seul saut suffit à tromper le test. Le dessin, lui, le montre tout de suite.
:::

:::carte ref=K30 kp=PROB-303.C3:choix titre="La question de l'entretien"
On juge ta prudence, pas ta mémoire.
:::

:::recap refs=K29/2,K16/3 kp=PROB-303.C3:reglage titre="Durée et preuve"
:::

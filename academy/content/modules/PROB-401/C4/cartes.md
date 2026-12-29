## Un aller et retour qui coûte {#S1}

:::mission ref=K01 kp=PROB-401.C4:typique retour=S7 titre="Plus vingt, moins vingt"
Hausses et baisses ont la même taille, et la même chance.
--- apres ---
Le hasard freine un placement, même quand il est équitable. Ce chapitre donne la formule exacte de ce freinage : c'est la formule d'Itô.
:::

:::predire ref=K02 kp=PROB-401.C4:integrale titre="Avant, ou après ?"
Une question de calendrier.
--- apres ---
Ce choix évident va changer tout le calcul intégral.
:::

## Additionner des gains {#S2}

:::exemple ref=K03/1 kp=PROB-401.C4:integrale pourquoi_apres=1 titre="Un gain, pas après pas"
4 actions pendant une hausse de 3 €, puis 2 actions pendant une baisse de 2 €.
--- etape but="Premier pas" ---
$4 \times 3 = 12$.
--- etape but="Second pas" ---
$2 \times (-2) = -4$.
--- etape but="Le total" ---
$12 - 4 = 8$ €.
:::

:::carte ref=K05 kp=PROB-401.C4:integrale lire=def-ito titre="La règle d'Itô"
On écrit $\int H\,\mathrm{d}W$ : une quantité, des mouvements.
:::

:::estompe ref=K04 kp=PROB-401.C4:integrale montrer=0 titre="Le même chemin, trois totaux"
**L'idée** : mouvements +2, −1, +3. Il reste à choisir la quantité.
--- etape but="Valeur de début" ---
$0 - 2 + 3 = 1$.
--- etape but="Valeur de fin" ---
$4 - 1 + 12 = 15$.
--- etape but="Le calcul du lycée" ---
$\frac{16}{2} = 8$.
:::

:::carte ref=K06/1 kp=PROB-401.C4:integrale lire=prop-wdw titre="Le total exact"
On retire la moitié de la somme des carrés.
:::

:::piege ref=K24 kp=PROB-401.C4:integrale confiance=oui titre="Un gain moyen positif"
Le calcul est juste. La conclusion ?
--- apres ---
Quand un test donne un gain trop beau, cherche d'abord un décalage d'un pas.
:::

:::recap refs=P1,K06/2 kp=PROB-401.C4:integrale titre="Gains et brownien"
:::

## Moyenne et variance {#S3}

:::carte ref=K07 kp=PROB-401.C4:isometrie titre="Le gain moyen"
Tu connais déjà la réponse, depuis le chapitre 1.
:::

:::estompe ref=K08 kp=PROB-401.C4:isometrie montrer=0 titre="Deux périodes"
**L'idée** : des périodes séparées, donc des variances qui s'ajoutent.
--- etape but="Première période" ---
$2^2 \times 3 = 12$.
--- etape but="Le total" ---
$12 + 1^2 \times 4 = 16$.
--- etape but="L'écart-type" ---
$\sqrt{16} = 4$.
:::

:::carte ref=K09/1 kp=PROB-401.C4:isometrie lire=prop-iso titre="L'isométrie d'Itô"
Un hasard d'un côté, un calcul ordinaire de l'autre.
:::

:::carte ref=K30 kp=PROB-401.C4:isometrie titre="Doubler la position"
Sans refaire tout le calcul.
:::

:::carte ref=K11/1 kp=PROB-401.C4:isometrie titre="Une quantité au hasard"
Ici, la quantité est elle-même le brownien.
:::

:::recap refs=P2,K09/2 kp=PROB-401.C4:isometrie titre="Variance d'un gain"
:::

## Le terme en plus {#S4}

:::piege ref=K23 kp=PROB-401.C4:formule confiance=oui titre="Dériver comme au lycée"
Compare les moyennes des deux côtés.
--- apres ---
La règle du lycée jette les carrés. Pour un brownien, on n'a pas le droit.
:::

:::estompe ref=K12 kp=PROB-401.C4:formule montrer=0 titre="La formule, sur un cube"
**L'idée** : deux dérivées, et une moitié.
--- etape but="Le hasard" ---
$f'(2) = 3 \times 4 = 12$.
--- etape but="La dérivée seconde" ---
$f''(2) = 6 \times 2 = 12$.
--- etape but="La dérive" ---
$\frac{12}{2} = 6$.
:::

:::carte ref=K14/1 kp=PROB-401.C4:formule lire=prop-ito titre="La formule d'Itô"
Garde le coefficient de $\mathrm{d}t$, celui que l'on oublie.
:::

:::manipuler modele=fonction famille=affine m=3 p=0 x=0 x_min=-4 x_max=4 x_pas=1 y_min=-14 y_max=14 niveau=-6 masquer=antecedent sans=formule ref=K13 kp=PROB-401.C4:formule nom_x="W" nom_y="dérive" titre="La dérive du cube"
Déplace $W$, et regarde le signe.
--- apres ---
À droite de 0, le cube monte en moyenne. À gauche, il descend. Tout dépend de la courbure.
:::

:::predire ref=K15 kp=PROB-401.C4:formule titre="Une courbe tournée vers le haut"
Bouge d'un pas à droite, puis d'un pas à gauche.
--- apres ---
C'est pour cela qu'une option vaut plus cher quand le cours est agité.
:::

:::carte ref=K16/1 kp=PROB-401.C4:formule figure=courbure titre="L'exponentielle monte"
La moyenne de deux points de la courbe est au-dessus de la courbe.
:::

:::recap refs=P3,K14/2 kp=PROB-401.C4:formule titre="Le terme en plus"
:::

## Avec une dérive {#S5}

:::classer ref=K20 kp=PROB-401.C4:general titre="Garder, ou jeter ?"
Compare chaque produit à $\mathrm{d}t$.
:::

:::carte ref=K25 kp=PROB-401.C4:general titre="Le raisonnement complet"
Quatre gestes, une seule idée nouvelle.
:::

:::exemple ref=K17/1 kp=PROB-401.C4:general pourquoi_apres=1 titre="Un carré qui dérive"
$\mathrm{d}X = 1\,\mathrm{d}t + 2\,\mathrm{d}W$, et $X = 5$. On suit $X^2$.
--- etape but="La dérive de X" ---
$2X \times 1 = 10$.
--- etape but="Les carrés" ---
$\frac{1}{2} \times 2 \times 2^2 = 4$.
--- etape but="Le total" ---
$10 + 4 = 14$.
:::

:::estompe ref=K18 kp=PROB-401.C4:general montrer=0 titre="Le logarithme d'un cours"
**L'idée** : $f'(S) = \frac{1}{S}$ et $f''(S) = -\frac{1}{S^2}$ font disparaître $S$.
--- etape but="La dérive" ---
$\frac{1}{S} \times 0{,}08\,S = 0{,}08$.
--- etape but="Les carrés" ---
$-\frac{1}{2} \times 0{,}04 = -0{,}02$.
--- etape but="Le total" ---
$0{,}08 - 0{,}02 = 0{,}06$.
:::

:::recap refs=P4,K17/2 kp=PROB-401.C4:general titre="Dérive d'un carré"
:::

## Moyenne et valeur typique {#S6}

:::carte ref=K19/1 kp=PROB-401.C4:typique lire=prop-log titre="Le freinage"
La même formule, pour n'importe quelle volatilité.
:::

:::predire ref=K28 kp=PROB-401.C4:typique titre="Dix ans très agités"
Fais le calcul du freinage avant de choisir.
--- apres ---
Une moyenne élevée peut venir de quelques gagnants immenses. La plupart des gens vivent la médiane.
:::

:::carte ref=K29/1 kp=PROB-401.C4:typique titre="La moitié du chemin"
Une trajectoire sur deux finit au-dessus de cette valeur.
:::

:::carte ref=K22/1 kp=PROB-401.C4:typique titre="Rendre l'exponentielle équitable"
La même idée qu'au chapitre 1 : retirer ce qui est prévisible.
:::

:::recap refs=P5,K19/2 kp=PROB-401.C4:typique titre="Freinage"
:::

## Comme un quant {#S7}

:::carte ref=K21/1 kp=PROB-401.C4:formule titre="Gagner dans les deux sens"
Le terme d'Itô, en euros.
:::

:::carte ref=K27/1 kp=PROB-401.C4:isometrie titre="Le risque d'une position"
L'isométrie, dans sa version de tous les jours.
:::

:::carte ref=K10/1 kp=PROB-401.C4:isometrie titre="Une position qui grandit"
Le risque se concentre à la fin.
:::

:::piege ref=K26 kp=PROB-401.C4:formule confiance=oui titre="La question de l'entretien"
Une réponse en une phrase.
--- apres ---
Taylor, plus un carré qui ne disparaît pas. Si tu sais le dire simplement, tu l'as compris.
:::

:::recap refs=K21/2,K27/2 kp=PROB-401.C4:formule titre="Gamma et risque"
:::

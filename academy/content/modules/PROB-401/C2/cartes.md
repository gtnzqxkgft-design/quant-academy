## Presque équitable {#S1}

:::mission ref=K01 kp=PROB-401.C2:ruine retour=S7 titre="Doubler cent euros"
Quarante-neuf chances sur cent : cela a l'air presque juste.
--- apres ---
Un tout petit désavantage devient énorme quand on le répète. Ce chapitre donne les formules : probabilité de ruine, durée du jeu, chance de toucher un niveau.
:::

:::predire ref=K02 kp=PROB-401.C2:marche titre="Cent pas au hasard"
Imagine cent personnes parties du même point.
--- apres ---
Retiens cette racine : la distance grandit comme la racine du temps. Elle revient partout en finance.
:::

## Où en est la marche ? {#S2}

:::carte ref=K03/1 kp=PROB-401.C2:marche titre="Des hausses et des baisses"
L'ordre des pas ne change rien à la fin.
:::

:::estompe ref=K04 kp=PROB-401.C2:marche montrer=0 titre="Compter les chemins"
**L'idée** : une position, c'est un nombre de pas vers le haut.
--- etape but="Les hausses" ---
3 hausses et 1 baisse donnent $+2$.
--- etape but="Les chemins" ---
La baisse a quatre places possibles : 4 chemins.
--- etape but="La probabilité" ---
$2^4 = 16$ chemins en tout, donc $\frac{4}{16} = 0{,}25$.
:::

:::carte ref=K05/1 kp=PROB-401.C2:marche lire=prop-marche titre="L'étalement"
La moyenne reste au départ. Le reste s'étale.
:::

:::carte ref=K06 kp=PROB-401.C2:marche titre="Une position interdite"
Essaie d'écrire un tel chemin.
:::

:::recap refs=P1,K05/2 kp=PROB-401.C2:marche titre="Position et étalement"
:::

## Réussir, ou tout perdre {#S3}

:::exemple ref=K08/1 kp=PROB-401.C2:ruine pourquoi_apres=1 titre="Un seul nombre pour juger un jeu"
Tu gagnes avec une probabilité de 0,625.
--- etape but="La chance de perdre" ---
$1 - 0{,}625 = 0{,}375$.
--- etape but="Le rapport" ---
$\rho = \frac{0{,}375}{0{,}625} = 0{,}6$.
--- etape but="La lecture" ---
Plus petit que 1 : le jeu est pour toi.
:::

:::estompe ref=K09 kp=PROB-401.C2:ruine montrer=0 titre="De deux à quatre euros"
**L'idée** : le rapport remplace les euros par ses puissances.
--- etape but="Le rapport" ---
$\rho = \frac{2}{3} \div \frac{1}{3} = 2$.
--- etape but="La formule" ---
$\frac{2^2 - 1}{2^4 - 1} = \frac{3}{15} = 0{,}2$.
--- etape but="Le jeu équitable" ---
$\frac{2}{4} = 0{,}5$.
:::

:::carte ref=K10/1 kp=PROB-401.C2:ruine lire=prop-ruine titre="La formule de la ruine"
Prends ta calculatrice, et garde trois décimales.
:::

:::predire ref=K12 kp=PROB-401.C2:ruine titre="Petites mises, ou grand coup ?"
On te conseille souvent d'y aller doucement.
--- apres ---
C'est l'inverse quand le jeu est **pour** toi : là, on mise petit et l'on joue souvent.
:::

:::carte ref=K29/1 kp=PROB-401.C2:ruine titre="Ruiné par un bon jeu"
Le début est le moment le plus fragile.
:::

:::recap refs=P2,K10/2 kp=PROB-401.C2:ruine titre="Chances de réussir"
:::

## Combien de temps ? {#S4}

:::manipuler modele=fonction famille=trinome a=-1 b=20 c=0 x=0 x_min=0 x_max=20 x_pas=1 y_min=0 y_max=115 niveau=75 masquer=antecedent sans=formule,delta,sommet ref=K11 kp=PROB-401.C2:duree nom_x="départ" nom_y="parties" unite_x="€" titre="La durée selon le départ"
Déplace le départ, et lis la durée moyenne.
--- apres ---
La courbe est la plus haute au milieu, loin des deux sorties.
:::

:::carte ref=K13/1 kp=PROB-401.C2:duree lire=prop-duree titre="Deux distances"
Regarde : la courbe était $x(20 - x)$.
:::

:::estompe ref=K14 kp=PROB-401.C2:duree montrer=0 titre="D'où vient ce produit ?"
**L'idée** : la martingale $S_n^2 - n$ garde une moyenne nulle.
--- etape but="Les deux fins" ---
$\frac{2}{8} = 0{,}25$ pour +6, et 0,75 pour −2.
--- etape but="Le carré final" ---
$0{,}25 \times 36 + 0{,}75 \times 4 = 12$.
--- etape but="La durée" ---
La moyenne de $S^2$ égale celle de la durée : 12.
:::

:::piege ref=K16 kp=PROB-401.C2:duree confiance=oui titre="999 parties, en moyenne"
Imagine la première partie.
--- apres ---
Une moyenne tirée par quelques cas énormes ne décrit pas une partie ordinaire. Demande aussi la médiane.
:::

:::recap refs=P3,K13/2 kp=PROB-401.C2:duree titre="Durée moyenne"
:::

## Retourner le chemin {#S5}

:::carte ref=K17/1 kp=PROB-401.C2:reflexion figure=chemin titre="Le miroir"
Dans ta tête, retourne la partie droite du dessin.
:::

:::carte ref=K30 kp=PROB-401.C2:reflexion titre="Le raisonnement complet"
Cinq gestes, une idée.
:::

:::estompe ref=K19 kp=PROB-401.C2:reflexion montrer=0 titre="Toucher, ou finir ?"
**L'idée** : on ajoute les chemins finis au-dessus et leurs miroirs.
--- etape but="Finir au-dessus" ---
$0{,}25 + 0{,}0625 = 0{,}3125$.
--- etape but="Les miroirs" ---
Autant : 0,3125.
--- etape but="Toucher" ---
$2 \times 0{,}3125 = 0{,}625$.
:::

:::carte ref=K18/1 kp=PROB-401.C2:reflexion lire=prop-reflexion titre="Le principe de réflexion"
Trois sortes de chemins touchent le niveau.
:::

:::carte ref=K20/1 kp=PROB-401.C2:reflexion titre="Toucher un cours"
Avec de tout petits pas, le calcul devient très court.
:::

:::piege ref=K21 kp=PROB-401.C2:reflexion confiance=oui titre="L'ordre de vente"
Une phrase que l'on entend souvent.
--- apres ---
Finir quelque part et y passer sont deux événements différents. Un ordre ne regarde que le passage.
:::

:::recap refs=P4,K18/2 kp=PROB-401.C2:reflexion titre="Toucher un niveau"
:::

## Des pas de plus en plus petits {#S6}

:::carte ref=K07/1 kp=PROB-401.C2:limite titre="Aller deux fois plus loin"
Combien de temps faut-il marcher ?
:::

:::carte ref=K23/1 kp=PROB-401.C2:limite lire=prop-limite titre="Couper le temps en morceaux"
Plus de pas, plus petits, pour la même journée.
:::

:::carte ref=K24/1 kp=PROB-401.C2:limite titre="D'un jour à plusieurs"
La règle que tous les gérants de risque connaissent.
:::

:::predire ref=K25 kp=PROB-401.C2:limite titre="Une courbe au microscope"
On coupe encore, encore et encore.
--- apres ---
Une courbe continue, mais sans pente nulle part. Il faudra un nouveau calcul pour la dériver.
:::

:::recap refs=P5,K24/2 kp=PROB-401.C2:limite titre="La racine du temps"
:::

## Comme un quant {#S7}

:::carte ref=K15/1 kp=PROB-401.C2:duree titre="Jusqu'au dernier euro"
Cette fois, aucun but : on joue tant qu'il reste de l'argent.
:::

:::carte ref=K26/1 kp=PROB-401.C2:limite titre="Est-ce loin ?"
Une distance se juge en écarts-types.
:::

:::carte ref=K27/1 kp=PROB-401.C2:limite titre="Quand l'avantage se voit"
Un bon gérant peut perdre longtemps. Combien de temps ?
:::

:::piege ref=K22 kp=PROB-401.C2:reflexion confiance=oui titre="Mille, un jour ?"
Aucune limite de temps, aucune limite d'argent.
--- apres ---
Certain, mais inutilisable : il faudrait un temps et un argent sans limite.
:::

:::carte ref=K28 kp=PROB-401.C2:ruine titre="La question de l'entretien"
Reviens à la mission : 49 contre 51.
:::

:::recap refs=K27/2,K26/2 kp=PROB-401.C2:limite titre="Avantage et hasard"
:::

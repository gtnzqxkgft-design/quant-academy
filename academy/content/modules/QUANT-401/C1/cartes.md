## La part du marché {#S1}

:::mission ref=K01 kp=QUANT-401.C1:droite retour=S6 titre="Quinze pour cent, et alors ?"
Que prévoyait son habitude ?
--- apres ---
Avant de féliciter une action ou un gérant, on retire ce que le marché a fait pour eux. Il faut donc mesurer leur **bêta**, puis savoir s'il est fiable.
:::

:::predire ref=K02 kp=QUANT-401.C1:droite titre="Le marché baisse"
Un bêta marche dans les deux sens.
--- apres ---
Mouvement attendu = bêta × mouvement du marché.
:::

## Une droite dans un nuage {#S2}

:::classer ref=K03 kp=QUANT-401.C1:droite titre="Trois habitudes"
Le sens d'abord, la force ensuite.
:::

:::estompe ref=K04 kp=QUANT-401.C1:droite montrer=0 titre="Un bêta à la main"
**L'idée** : mesurer si les écarts vont ensemble.
--- etape but="Les écarts ensemble" ---
Mois par mois, écart du marché × écart de l'action.
--- etape but="La pente" ---
Rapporte aux carrés des écarts du marché.
--- etape but="La hauteur" ---
La droite passe par les moyennes.
:::

:::piege ref=K05 kp=QUANT-401.C1:droite confiance=oui titre="Un mois à contre-sens"
Regarde un point, puis tout le nuage.
--- apres ---
Un seul mois peut-il démentir un bêta ? Non : une pente se juge sur beaucoup de points.
:::

:::carte ref=K06 kp=QUANT-401.C1:droite lire=def-modele titre="L'alpha, en Python"
Que gagne l'action quand le marché ne bouge pas ?
:::

:::recap refs=P1,K07/1 kp=QUANT-401.C1:droite titre="Deux pentes"
:::

## Deux sortes de risque {#S3}

:::estompe ref=K08 kp=QUANT-401.C1:morceaux montrer=0 figure=nuage titre="Trente pour cent, en deux morceaux"
**L'idée** : la droite d'un côté, les écarts de l'autre.
--- etape but="Le marché" ---
Bêta × volatilité du marché.
--- etape but="Ce qui reste" ---
Une différence de carrés.
--- etape but="Le retour" ---
Une racine.
:::

:::carte ref=K10 kp=QUANT-401.C1:morceaux titre="Soixante-quatre pour cent"
Compare avec la carte précédente : $576 \div 900$.
:::

:::carte ref=K11 kp=QUANT-401.C1:droite titre="Une autre route vers le bêta"
Trois nombres que l'on trouve partout.
:::

:::piege ref=K12 kp=QUANT-401.C1:morceaux confiance=oui titre="Très volatile"
D'où viennent ses mouvements ?
--- apres ---
Volatilité et bêta sont-ils la même chose ? Non : le bêta ne compte que ce qui vient du marché.
:::

:::carte ref=K14 kp=QUANT-401.C1:morceaux titre="Les écarts à la droite"
Un point au-dessus, un point au-dessous : les deux comptent.
:::

:::carte ref=K13/1 kp=QUANT-401.C1:morceaux titre="Beaucoup d'actions"
Leurs accidents n'arrivent pas le même jour.
:::

:::recap refs=P2,K09/1 kp=QUANT-401.C1:morceaux titre="Des carrés et des racines"
:::

## Peut-on s'y fier ? {#S4}

:::predire ref=K15 kp=QUANT-401.C1:precision titre="Cinq points"
Imagine la droite si un seul point bouge.
--- apres ---
Un bêta estimé s'accompagne toujours d'une **erreur type**.
:::

:::estompe ref=K16 kp=QUANT-401.C1:precision montrer=0 titre="Entre combien et combien ?"
**L'idée** : deux erreurs types de chaque côté.
--- etape but="Le bas" ---
Retire deux erreurs types.
--- etape but="Le haut" ---
Ajoute-les.
--- etape but="Comparer à 1" ---
Cette action bouge-t-elle vraiment plus que le marché ?
:::

:::exemple ref=K18/1 kp=QUANT-401.C1:precision pourquoi_apres=1 titre="Combien d'années pour le prouver ?"
Un vrai alpha de 4 %, et 16 % de volatilité spécifique.
--- etape but="Le but" ---
Un $t$ de 2 : l'alpha doit valoir deux erreurs types.
--- etape but="La racine" ---
$4 = 2 \times 16 \div \sqrt{n}$, donc $\sqrt{n} = 8$.
--- etape but="La durée" ---
$8^2 = 64$ années : plus qu'une carrière.
:::

:::piege ref=K20 kp=QUANT-401.C1:precision confiance=oui titre="Les vingt meilleures"
Talent, ou chance ?
--- apres ---
Un bel alpha passé se répète-t-il ? Peu : le tri a surtout retenu la chance.
:::

:::carte ref=K21 kp=QUANT-401.C1:precision titre="Rapprocher de 1"
Une correction simple, et souvent utile.
:::

:::recap refs=P3,K17/1 kp=QUANT-401.C1:precision titre="Deux précisions"
:::

## À quoi ça sert {#S5}

:::manipuler ref=K19 kp=QUANT-401.C1:usage modele=fonction famille=affine m=0.012 p=0 x=100 x_min=0 x_max=100 x_pas=10 niveau=0.6 y_min=0 y_max=1.3 nom_x="part d'action (%)" nom_y="bêta" sans=formule,racines masquer=antecedent titre="Régler son bêta"
Diminue la part d'action, cran par cran.
:::

:::estompe ref=K22 kp=QUANT-401.C1:usage montrer=0 titre="Effacer le marché"
**L'idée** : vendre autant de marché que l'on en porte.
--- etape but="Ce que tu portes" ---
Valeur × bêta.
--- etape but="Ce que tu vends" ---
Combien de contrats pour ce montant ?
--- etape but="Le jour de la chute" ---
Un contrat gagne 10 % de 50 000 €.
:::

:::piege ref=K24 kp=QUANT-401.C1:usage confiance=oui titre="Bêta nul"
Relis les deux sortes de risque.
--- apres ---
Neutre au marché, est-ce sans risque ? Non : le risque spécifique est toujours là.
:::

:::carte ref=K25 kp=QUANT-401.C1:droite titre="Dans l'ordre"
Des données jusqu'à la prudence.
:::

:::recap refs=P4,K23/1 kp=QUANT-401.C1:usage titre="Deux couvertures"
:::

## Comme en entretien {#S6}

:::classer ref=K26 kp=QUANT-401.C1:droite titre="Trois nouvelles"
Qui est touché : tout le monde, ou elle seule ?
:::

:::predire ref=K27 kp=QUANT-401.C1:usage titre="S'endetter"
Qui reçoit ce qui reste, après les intérêts ?
--- apres ---
La dette amplifie le bêta, comme un levier.
:::

:::carte ref=K30 kp=QUANT-401.C1:morceaux titre="Même bêta, autre volatilité"
Pour quel risque es-tu payé ?
:::

:::carte ref=K29 kp=QUANT-401.C1:droite titre="Un prix qui dort"
Que vaut un prix vieux de quatre jours ?
:::

:::recap refs=K28/1,K28/2 kp=QUANT-401.C1:usage titre="Un bêta d'ensemble"
:::

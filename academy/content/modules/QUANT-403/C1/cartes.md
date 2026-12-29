## Cinq, ou six ? {#S1}

:::mission ref=K01 kp=QUANT-403.C1:ratio retour=S6 titre="Un pour cent de trop"
Vingt-cinq jours sans lien : combien en tout ?
--- apres ---
Comparer un jour et plusieurs jours révèle si les mouvements **continuent** ou **s'annulent**. Les fonds de tendance vivent du premier cas, l'arbitrage du second.
:::

:::predire ref=K02 kp=QUANT-403.C1:lien titre="Ce qui reste demain"
Un lien de 0,2, c'est faible.
--- apres ---
Prévision = autocorrélation × mouvement du jour, quand la moyenne est nulle.
:::

## Un lien d'un jour à l'autre {#S2}

:::estompe ref=K04 kp=QUANT-403.C1:lien montrer=0 titre="Des voisins qui se ressemblent"
**L'idée** : multiplier chaque jour par le suivant.
--- etape but="La taille totale" ---
Tous les carrés.
--- etape but="Les voisins" ---
Trois couples, attention aux signes.
--- etape but="Le lien" ---
Une part entre −1 et 1.
:::

:::piege ref=K05 kp=QUANT-403.C1:lien confiance=oui titre="Rien à prévoir ?"
Le sens, ou la taille ?
--- apres ---
Autocorrélation nulle veut-il dire indépendance ? Non : l'agitation reste liée, même quand le sens ne l'est pas.
:::

:::carte ref=K26 kp=QUANT-403.C1:lien titre="L'indice et ses actions"
Qui réagit en premier à une nouvelle ?
:::

:::recap refs=P1,K29/2 kp=QUANT-403.C1:lien titre="Deux prévisions"
:::

## Un jour, ou plusieurs {#S3}

:::predire ref=K12 kp=QUANT-403.C1:ratio titre="Moins que prévu"
Un ratio de 1 : aucun lien.
--- apres ---
Au-dessus de 1, ça continue. En dessous, ça revient.
:::

:::estompe ref=K08 kp=QUANT-403.C1:ratio montrer=0 titre="Trente au lieu de vingt"
**L'idée** : comparer à ce que donneraient des jours sans lien.
--- etape but="L'attendu" ---
Des variances qui s'additionnent.
--- etape but="Le ratio" ---
Mesuré, divisé par attendu.
--- etape but="La lecture" ---
Que dépasse-t-il ?
:::

:::manipuler ref=K13 kp=QUANT-403.C1:ratio modele=fonction famille=affine m=1.6 p=1 x=0 x_min=0 x_max=0.5 x_pas=0.05 niveau=1.4 y_min=0.9 y_max=1.9 nom_x="lien à un jour" nom_y="ratio à 5 jours" sans=formule,racines masquer=antecedent titre="Renforce le lien"
Augmente l'autocorrélation, cran par cran.
:::

:::classer ref=K03 kp=QUANT-403.C1:ratio figure=horizons titre="Trois courbes"
Compare chaque courbe à la ligne 1.
:::

:::carte ref=K06 kp=QUANT-403.C1:ratio lire=prop-ratio titre="Des retards qui pèsent moins"
Quel poids pour le dernier retard ?
:::

:::exemple ref=K09/1 kp=QUANT-403.C1:ratio pourquoi_apres=1 titre="Un ratio à trois jours"
Autocorrélations : 0,12 à un jour, 0,03 à deux jours.
--- etape but="Le premier retard" ---
$\frac{2}{3} \times 0{,}12 = 0{,}08$.
--- etape but="Le second" ---
$\frac{1}{3} \times 0{,}03 = 0{,}01$.
--- etape but="Le ratio" ---
$1 + 2 \times 0{,}09 = 1{,}18$.
:::

:::recap refs=P2,K07/2 kp=QUANT-403.C1:ratio titre="Deux ratios"
:::

## Ce que dit un test {#S4}

:::carte ref=K30 kp=QUANT-403.C1:test titre="Un test pour plusieurs retards"
Que risque-t-on en regardant vingt nombres ?
:::

:::estompe ref=K16 kp=QUANT-403.C1:test montrer=0 titre="Visible, et minuscule"
**L'idée** : distinguer la certitude et la taille.
--- etape but="La précision" ---
Une racine.
--- etape but="La certitude" ---
Compte les erreurs types.
--- etape but="La taille" ---
Un carré.
:::

:::piege ref=K15 kp=QUANT-403.C1:test confiance=oui titre="« Significatif »"
Que fait un test quand il a beaucoup de jours ?
--- apres ---
Significatif veut-il dire important ? Non : cela veut dire « sans doute pas nul ».
:::

:::carte ref=K14 kp=QUANT-403.C1:test titre="Ljung-Box, en Python"
Un carré, et un nombre de couples.
:::

:::carte ref=K19 kp=QUANT-403.C1:test titre="Quand l'agitation se regroupe"
Imagine deux jours de crise côte à côte.
:::

:::recap refs=P3,K17/1 kp=QUANT-403.C1:test titre="Compter, puis juger"
:::

## Du lien à l'argent {#S5}

:::predire ref=K20 kp=QUANT-403.C1:usage titre="Une occasion chaque minute ?"
À quel prix achète-t-on, à quel prix vend-on ?
--- apres ---
Une grande partie des liens très courts vient de la façon dont on **échange**, pas de ce que vaut l'action.
:::

:::estompe ref=K21 kp=QUANT-403.C1:usage montrer=0 titre="Un vrai lien qui perd"
**L'idée** : mettre les frais en face du gain attendu.
--- etape but="Le gain attendu" ---
Une petite part du mouvement d'hier.
--- etape but="Après frais" ---
Attention au signe.
--- etape but="Le seuil" ---
Combien faut-il pour payer les frais ?
:::

:::carte ref=K22 kp=QUANT-403.C1:usage titre="Ne jouer que si ça paie"
On peut parier dans les deux sens.
:::

:::classer ref=K24 kp=QUANT-403.C1:usage titre="Trois faux amis ?"
Cherche d'abord l'explication banale.
:::

:::recap refs=P4,K23/2 kp=QUANT-403.C1:usage titre="Après frais"
:::

## Comme en entretien {#S6}

:::carte ref=K10 kp=QUANT-403.C1:ratio titre="Mesurer un ratio"
Des prix jusqu'au verdict.
:::

:::carte ref=K25 kp=QUANT-403.C1:usage titre="1988 : la marche aléatoire rejetée"
Que dit exactement un rejet ?
:::

:::piege ref=K27 kp=QUANT-403.C1:usage confiance=oui titre="L'anomalie qui s'efface"
Que se passe-t-il quand tout le monde sait ?
--- apres ---
Une anomalie publiée est-elle encore une occasion ? C'est à vérifier sur les années **après** la publication.
:::

:::carte ref=K28 kp=QUANT-403.C1:ratio titre="Exactement un"
Ce ratio mélange dix-neuf autocorrélations.
:::

:::carte ref=K18 kp=QUANT-403.C1:test titre="Quarante séries"
Combien de fausses alertes attends-tu ?
:::

:::recap refs=K11/1,K11/2 kp=QUANT-403.C1:ratio titre="Sans aucun lien"
:::

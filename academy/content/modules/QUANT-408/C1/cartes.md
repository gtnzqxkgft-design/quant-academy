## Un quart de journée {#S1}

:::mission ref=K01 kp=QUANT-408.C1:echelle retour=S6 titre="Un quart de journée"
Quatre quarts, quatre directions au hasard.
--- apres ---
Le hasard suit la **racine** du temps. Toute la formule de Black-Scholes repose sur cette racine.
:::

:::predire ref=K02 kp=QUANT-408.C1:echelle titre="Seize jours"
Certains jours effacent les autres.
--- apres ---
Mouvement type = mouvement d'un jour × racine du nombre de jours.
:::

## Un tout petit pas {#S2}

:::estompe ref=K03 kp=QUANT-408.C1:echelle montrer=0 titre="Dérive contre hasard"
**L'idée** : l'une suit le temps, l'autre sa racine.
--- etape but="La dérive" ---
Fois 0,01.
--- etape but="Le hasard" ---
Fois la racine de 0,01.
--- etape but="Le rapport" ---
Divise le second par la première.
:::

:::piege ref=K04 kp=QUANT-408.C1:echelle confiance=oui titre="Vingt-cinq fois plus petite"
Et sur cent ans ?
--- apres ---
Un terme minuscule est-il inutile ? Pas s'il s'ajoute toujours dans le même sens.
:::

:::carte ref=K06 kp=QUANT-408.C1:echelle titre="Un chemin, pas à pas"
Deux termes, deux échelles.
:::

:::recap refs=P1,K05/1 kp=QUANT-408.C1:echelle titre="Deux racines"
:::

## Les carrés {#S3}

:::predire ref=K07 kp=QUANT-408.C1:carres titre="Mille petits pas"
Que vaut le carré d'un tout petit nombre ?
--- apres ---
Courbe lisse : la somme des carrés **disparaît**. Brownien : elle reste égale à la durée.
:::

:::estompe ref=K08 kp=QUANT-408.C1:carres montrer=0 titre="Quatre jours, une volatilité"
**L'idée** : carrés, moyenne, racine.
--- etape but="Les carrés" ---
Plus aucun signe moins.
--- etape but="La moyenne" ---
Sur quatre jours.
--- etape but="La racine" ---
Retour en %.
:::

:::manipuler ref=K11 kp=QUANT-408.C1:carres modele=fonction famille=affine m=0.04 p=0 x=0 x_min=0 x_max=5 x_pas=0.5 niveau=0.1 y_min=0 y_max=0.22 nom_x="années" nom_y="somme des carrés" sans=formule,racines masquer=antecedent titre="Une horloge cachée"
Avance le temps, cran par cran.
:::

:::carte ref=K10 kp=QUANT-408.C1:carres titre="Une volatilité annuelle"
On ramène la variance, pas l'écart type.
:::

:::piege ref=K12 kp=QUANT-408.C1:carres confiance=oui titre="Toutes les secondes"
À quel prix se fait chaque échange ?
--- apres ---
Mesurer plus souvent est-il toujours mieux ? Non : le bruit des échanges finit par tout couvrir.
:::

:::recap refs=P2,K09/2 kp=QUANT-408.C1:carres titre="Volatilités réalisées"
:::

## Lire une équation {#S4}

:::predire ref=K13 kp=QUANT-408.C1:processus titre="Deux nombres, deux rôles"
Lequel accompagne le hasard ?
--- apres ---
Devant $\mathrm{d}t$ : la **dérive**. Devant $\mathrm{d}W$ : la **volatilité**.
:::

:::classer ref=K14 kp=QUANT-408.C1:processus titre="Trois caractères"
Que manque-t-il à chacun ?
:::

:::estompe ref=K15 kp=QUANT-408.C1:processus montrer=0 titre="Des % aux euros"
**L'idée** : remplacer $S$ par 200.
--- etape but="La dérive" ---
Par an.
--- etape but="Le hasard" ---
Son coefficient.
--- etape but="Un pas court" ---
La racine de 0,01.
:::

:::carte ref=K19 kp=QUANT-408.C1:processus titre="Un S en moins"
Imagine un cours tombé à 10 €.
:::

:::exemple ref=K16/2 kp=QUANT-408.C1:processus pourquoi_apres=1 titre="Une semaine de bourse"
Cours 120 €, volatilité 0,25, pas de 0,02 année.
--- etape but="Sur un an" ---
$0{,}25 \times 120 = 30$ €.
--- etape but="La racine" ---
$\sqrt{0{,}02} \approx 0{,}141$.
--- etape but="Sur le pas" ---
$30 \times 0{,}141 \approx 4{,}2$ €.
:::

:::recap refs=P3,K17/1 kp=QUANT-408.C1:processus titre="Hasard, puis dérive"
:::

## Le gain d'une position {#S5}

:::predire ref=K20 kp=QUANT-408.C1:gain figure=positions titre="Trois actions, puis une"
Le cours finit plus bas. Et toi ?
--- apres ---
Gain = position × mouvement, pas après pas. L'intégrale d'Itô en est la limite.
:::

:::estompe ref=K21 kp=QUANT-408.C1:gain montrer=0 titre="Deux calculs, un résultat"
**L'idée** : la position est choisie avant le mouvement.
--- etape but="Le gain" ---
Trois produits.
--- etape but="Les carrés" ---
Mouvements : 1, −2, 3.
--- etape but="La formule" ---
Compare avec le gain.
:::

:::carte ref=K24 kp=QUANT-408.C1:gain titre="Le gain, en Python"
Le niveau du cours ne compte pas.
:::

:::carte ref=K23 kp=QUANT-408.C1:gain titre="Une machine à gagner ?"
Que sait-on au début du pas ?
:::

:::recap refs=P4,K22/1 kp=QUANT-408.C1:gain titre="Deux variances"
:::

## Comme un quant {#S6}

:::carte ref=K26 kp=QUANT-408.C1:carres lire=def-vol titre="Des prix à la volatilité"
La racine vient-elle au début, ou à la fin ?
:::

:::carte ref=K27 kp=QUANT-408.C1:echelle titre="Le nombre magique : 16"
La racine de 256.
:::

:::piege ref=K28 kp=QUANT-408.C1:carres confiance=oui titre="Un seul mauvais jour"
Compare les carrés.
--- apres ---
Un jour sur vingt compte-t-il pour un vingtième ? Pas quand on élève au carré.
:::

:::carte ref=K29 kp=QUANT-408.C1:processus titre="Ce que dix ans apprennent"
L'un des deux nombres reste flou.
:::

:::carte ref=K25 kp=QUANT-408.C1:gain titre="Une règle très maligne"
Sans dérive, que vaut une bonne idée ?
:::

:::recap refs=K30/1,K30/2 kp=QUANT-408.C1:carres titre="La variance suit le temps"
:::

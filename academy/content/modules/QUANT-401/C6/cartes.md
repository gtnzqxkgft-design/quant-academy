## Sept fois trop peu {#S1}

:::mission ref=K01 kp=QUANT-401.C6:limites retour=S6 titre="Le portefeuille le moins risqué"
5 050 covariances à deviner, avec 120 mois.
--- apres ---
Un programme qui cherche le plus petit risque tombe sur les covariances les plus **fausses**. Les fonds passent donc par des facteurs : moins de nombres à deviner, moins d'illusions.
:::

:::predire ref=K02 kp=QUANT-401.C6:covariance titre="Un facteur, une action"
L'action amplifie le facteur.
--- apres ---
Risque dû à un facteur = exposition × volatilité du facteur.
:::

## Reconstruire la covariance {#S2}

:::classer ref=K03 kp=QUANT-401.C6:covariance figure=pieces titre="Trois morceaux"
Regarde combien de lignes a chacun.
:::

:::estompe ref=K04 kp=QUANT-401.C6:covariance montrer=0 titre="Deux actions, un facteur"
**L'idée** : le lien passe par le facteur, le reste est propre à chacune.
--- etape but="La part commune" ---
L'exposition compte deux fois.
--- etape but="Tout le risque de A" ---
Ajoute ce qui n'arrive qu'à elle.
--- etape but="Le lien" ---
Seul le facteur les relie.
:::

:::piege ref=K05 kp=QUANT-401.C6:covariance confiance=oui titre="Rien en commun"
Relis la forme de $D$.
--- apres ---
Sans facteur commun, deux actions sont-elles vraiment sans lien ? Le modèle le suppose. La réalité, pas toujours.
:::

:::carte ref=K06 kp=QUANT-401.C6:covariance titre="La matrice, en Python"
Seule la diagonale reçoit un supplément.
:::

:::estompe ref=K15 kp=QUANT-401.C6:covariance montrer=0 titre="Compter les nombres"
**L'idée** : moins de nombres à deviner, moins d'erreurs.
--- etape but="Sans modèle" ---
La moitié du tableau suffit.
--- etape but="Les expositions" ---
Une par action et par facteur.
--- etape but="Le total" ---
Trois morceaux à additionner.
:::

:::recap refs=P1,K07/1 kp=QUANT-401.C6:covariance titre="Deux covariances"
:::

## Commun ou propre ? {#S3}

:::predire ref=K12 kp=QUANT-401.C6:decoupe titre="Deux cents fois la technologie"
Quel risque les 200 partagent-elles ?
--- apres ---
Diversifier efface le risque **propre**, pas le risque **commun**.
:::

:::estompe ref=K08 kp=QUANT-401.C6:decoupe montrer=0 titre="Douze, cinq, treize"
**L'idée** : additionner des carrés, comme dans un triangle rectangle.
--- etape but="L'exposition" ---
Une moyenne pondérée.
--- etape but="La part commune" ---
Exposition × volatilité.
--- etape but="Le total" ---
Des carrés, puis une racine.
:::

:::carte ref=K14 kp=QUANT-401.C6:decoupe titre="Découper un risque"
Que devient un poids dans une variance ?
:::

:::exemple ref=K10/1 kp=QUANT-401.C6:decoupe pourquoi_apres=1 titre="La part des facteurs"
Risque des facteurs 9 %, risque propre 3 %.
--- etape but="Les deux variances" ---
$81$ et $9$.
--- etape but="Le total" ---
$81 + 9 = 90$.
--- etape but="La part" ---
$81 \div 90 = 90$ %.
:::

:::recap refs=P2,K09/1,K11/1 kp=QUANT-401.C6:decoupe titre="Racines et carrés"
:::

## S'en servir {#S4}

:::manipuler ref=K13 kp=QUANT-401.C6:usage modele=fonction famille=trinome a=100 b=-300 c=289 x=0 x_min=0 x_max=3 x_pas=0.25 y_min=0 y_max=300 nom_x="indice vendu" nom_y="variance" sans=racines,delta,sommet,formule titre="Retire le marché"
Augmente la vente, cran par cran.
:::

:::carte ref=K17 kp=QUANT-401.C6:usage titre="Payé pour choisir"
Qu'a-t-il vraiment choisi ?
:::

:::carte ref=K19 kp=QUANT-401.C6:usage titre="Deux paris contraires"
Quand l'un perd, que fait l'autre ?
:::

:::carte ref=K18/1 kp=QUANT-401.C6:usage titre="Régler son bêta"
Retire seulement ce qui dépasse.
:::

:::recap refs=P3,K20/2 kp=QUANT-401.C6:usage titre="Couvrir, combiner"
:::

## Quand il se trompe {#S5}

:::predire ref=K21 kp=QUANT-401.C6:limites titre="Vingt fonds, les mêmes actions"
Et si l'un d'eux doit tout vendre ?
--- apres ---
En août 2007, des fonds neutres ont perdu ensemble en quelques jours. Leurs modèles ne voyaient pas qu'ils tenaient les mêmes positions.
:::

:::carte ref=K22 kp=QUANT-401.C6:limites titre="Noter le modèle"
Compare chaque rendement à son annonce.
:::

:::classer ref=K24 kp=QUANT-401.C6:limites titre="Trop rassurant, juste, trop inquiet"
Compare au nombre 1.
:::

:::piege ref=K26 kp=QUANT-401.C6:limites confiance=oui titre="Trois années calmes"
Qu'est-ce qui a changé d'un coup ?
--- apres ---
Un modèle juste hier l'est-il aujourd'hui ? Il apprend du passé, donc avec du retard.
:::

:::recap refs=P4,K23/2 kp=QUANT-401.C6:limites titre="Observé, annoncé"
:::

## Comme en entretien {#S6}

:::carte ref=K25 kp=QUANT-401.C6:limites lire=def-modele titre="Construire un modèle"
Chaque étape nourrit la suivante.
:::

:::piege ref=K29 kp=QUANT-401.C6:decoupe confiance=oui titre="Laquelle ajoute du risque ?"
Pense au fonds, pas à l'action seule.
--- apres ---
La plus agitée est-elle la plus dangereuse ? Pas dans un grand fonds : ce qui compte, c'est ce qu'elle partage avec le reste.
:::

:::carte ref=K27 kp=QUANT-401.C6:limites titre="A et B, la même société"
Que disent les zéros de $D$ ?
:::

:::carte ref=K28 kp=QUANT-401.C6:limites titre="Trop beau, encore"
Que cherche exactement ce programme ?
:::

:::recap refs=K30/1,K30/3 kp=QUANT-401.C6:decoupe titre="Deux expositions"
:::

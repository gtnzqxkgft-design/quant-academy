## Perdre, et bien travailler {#S1}

:::mission ref=K01 kp=PORT-301.C4:suivi retour=S6 figure=deux_courbes titre="Moins dix-sept"
La réunion annuelle commence.
--- apres ---
Beaucoup de fonds sont jugés **par rapport à un indice**. Leur risque est de s'en éloigner.
:::

:::predire ref=K02/1 kp=PORT-301.C4:suivi titre="Le seul nombre qui compte"
Un mois, deux rendements.
--- apres ---
Cet écart change chaque mois. Son écart-type porte un nom, que tu vas rencontrer.
:::

## L'écart de suivi {#S2}

:::carte ref=K03 kp=PORT-301.C4:suivi lire=def-suivi titre="Trois pour cent de quoi ?"
Un nombre écrit dans presque tous les contrats.
:::

:::estompe ref=K04 kp=PORT-301.C4:suivi montrer=0 titre="Trois années face à l'indice"
**L'idée** : calculer un écart-type, mais sur les différences.
--- etape but="La moyenne des écarts" ---
Fonds moins indice, chaque année.
--- etape but="Les distances au carré" ---
À partir de la moyenne.
--- etape but="L'écart-type" ---
Diviser, puis prendre la racine.
:::

:::piege ref=K05 kp=PORT-301.C4:suivi confiance=oui titre="Toujours un point derrière"
Une régularité étonnante.
--- apres ---
L'écart de suivi dit si l'écart **bouge**. Il ne dit pas s'il est bon.
:::

:::recap refs=P1,K06/1 kp=PORT-301.C4:suivi titre="Du gain régulier"
:::

## Les paris actifs {#S3}

:::classer ref=K07 kp=PORT-301.C4:actifs titre="Quel est ton pari ?"
Regarde les deux poids ensemble.
:::

:::predire ref=K09 kp=PORT-301.C4:actifs titre="La somme de tes paris"
Tout l'argent est placé.
--- apres ---
**Poids actif** = poids dans le fonds − poids dans l'indice. Leur somme est nulle.
:::

:::estompe ref=K10 kp=PORT-301.C4:actifs montrer=0 titre="Deux petits paris"
**L'idée** : traiter les paris comme un petit portefeuille à part.
--- etape but="L'effet d'un pari" ---
Poids actif fois volatilité.
--- etape but="Les deux carrés" ---
Un pari contre compte autant qu'un pari pour.
--- etape but="L'écart de suivi" ---
La racine.
:::

:::piege ref=K11 kp=PORT-301.C4:actifs confiance=oui titre="Banque contre banque"
Deux paris de même taille.
--- apres ---
Ce que deux entreprises ont en commun **s'annule** dans un pari de l'une contre l'autre.
:::

:::recap refs=P2,K08/1,K12/1 kp=PORT-301.C4:actifs titre="Poids actifs"
:::

## Optimiser sous un budget {#S4}

:::predire ref=K13 kp=PORT-301.C4:sous_budget titre="Une laisse, plus ou moins longue"
Trois pour cent au plus, dit le contrat.
--- apres ---
La limite d'écart de suivi est une **contrainte** de plus dans l'optimisation.
:::

:::manipuler modele=fonction famille=affine m=5 p=0 x=1.4 x_min=0 x_max=1.4 x_pas=0.1 y_min=0 y_max=8 niveau=3 sans=racines masquer=antecedent nom_x="taille des paris" nom_y="écart de suivi (%)" ref=K15 kp=PORT-301.C4:sous_budget titre="Réduire sans rien changer d'autre"
Recule jusqu'à respecter la limite.
:::

:::exemple ref=K14/1 kp=PORT-301.C4:sous_budget pourquoi_apres=1 titre="La bonne taille"
Écart de suivi de 4 %, limite de 3 %.
--- etape but="Ce que l'on sait" ---
Deux fois plus de paris, deux fois plus d'écart de suivi.
--- etape but="Le rapport" ---
$3 \div 4 = 0{,}75$ : on garde 75 % de chaque pari.
:::

:::carte ref=K16 kp=PORT-301.C4:sous_budget lire=prop-taille titre="Et le gain, alors ?"
Quatre points promis, une limite à respecter.
:::

:::piege ref=K17 kp=PORT-301.C4:sous_budget confiance=oui titre="Détester une petite entreprise"
Elle pèse un millième de l'indice.
--- apres ---
Sans vente à découvert, un pari **contre** ne dépasse jamais le poids dans l'indice.
:::

:::recap refs=P3,K18/1 kp=PORT-301.C4:sous_budget titre="La taille et le gain"
:::

## Répartir entre les postes {#S5}

:::predire ref=K19 kp=PORT-301.C4:postes titre="De l'argent, ou du risque ?"
Trois équipes, trois métiers.
--- apres ---
Un **budget de risque** partage ce que le fonds accepte de risquer, pas seulement son argent.
:::

:::exemple ref=K20/1 kp=PORT-301.C4:postes pourquoi_apres=1 titre="Trois équipes ensemble"
Écarts de suivi de 4 %, 4 % et 7 %, sans lien.
--- etape but="Les carrés" ---
$16 + 16 + 49 = 81$.
--- etape but="La racine" ---
$\sqrt{81} = 9$ %.
:::

:::piege ref=K22 kp=PORT-301.C4:postes confiance=oui titre="Chacun dans son budget"
Et pourtant, le total explose.
--- apres ---
On mesure chaque équipe, **et** le fonds entier.
:::

:::recap refs=P4,K21/1 kp=PORT-301.C4:postes titre="Partager le total"
:::

## Comme un quant {#S6}

:::carte ref=K27 kp=PORT-301.C4:postes titre="Très actif, vraiment ?"
Les frais, eux, sont bien réels.
:::

:::carte ref=K23 kp=PORT-301.C4:postes titre="Du fonds aux équipes"
Le budget descend, la mesure remonte.
:::

:::carte ref=K29 kp=PORT-301.C4:actifs titre="Un pari pur"
A, et rien que A.
:::

:::carte ref=K25 kp=PORT-301.C4:postes titre="La meilleure équipe"
Quatre fois meilleure, sur le papier.
:::

:::recap refs=K26/1,K28/1,K30/1 kp=PORT-301.C4:suivi titre="Ratios et durées"
:::

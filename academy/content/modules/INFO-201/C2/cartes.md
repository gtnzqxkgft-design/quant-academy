## L'action qui amplifie {#S1}

:::mission ref=K01 kp=INFO-201.C2:beta retour=S3 titre="L'action qui amplifie"
Regarde ce qu'elle fait quand l'indice bouge de 1 %.
--- apres ---
Le **bêta** est la pente de la droite : rendements de l'action, face à ceux de l'indice.
:::

:::predire ref=K02 kp=INFO-201.C2:aligner titre="Deux fichiers, deux calendriers"
Chaque pays a ses jours fériés.
--- apres ---
Avant tout calcul, on garde seulement les **dates communes**.
:::

## Les mêmes jours, face à face {#S2}

:::estompe ref=K03 kp=INFO-201.C2:aligner montrer=0 titre="Date contre date"
**L'idée** : une ligne, une date.
--- etape but="Compter" ---
Présents dans les deux listes.
--- etape but="Associer" ---
Même jour, des deux côtés.
--- etape but="L'erreur classique" ---
Le deuxième avec le deuxième.
:::

:::carte ref=K04 kp=INFO-201.C2:aligner titre="pandas associe les dates"
Un jour absent devient un trou.
:::

:::carte ref=K06 kp=INFO-201.C2:aligner titre="Des cours aux rendements"
Un premier jour n'a pas de veille.
:::

:::carte ref=K07 kp=INFO-201.C2:aligner figure=ferme titre="Fermé le mardi"
Combien de jours couvre chaque flèche ?
:::

:::piege ref=K05 kp=INFO-201.C2:aligner confiance=oui titre="Sur les cours, directement ?"
Deux courbes qui montent.
--- apres ---
Monter en même temps suffit-il à être lié ? Non : compare les variations, pas les niveaux.
:::

:::recap refs=P1,K08/1 kp=INFO-201.C2:aligner titre="La même durée des deux côtés"
:::

## Mesurer le bêta {#S3}

:::predire ref=K09 kp=INFO-201.C2:beta titre="Quand l'indice chute"
Multiplie.
--- apres ---
Bêta au-dessus de 1 : l'action **amplifie** l'indice. Au-dessous : elle l'amortit.
:::

:::estompe ref=K10 kp=INFO-201.C2:beta montrer=0 titre="Trois mois à la main"
**L'idée** : la pente, encore elle.
--- etape but="Les produits" ---
Écarts aux moyennes : −4, 0, 4 pour l'action.
--- etape but="Le bêta" ---
Divise par les carrés de l'indice.
--- etape but="La hauteur à zéro" ---
Garde ce nombre en tête.
:::

:::carte ref=K11 kp=INFO-201.C2:beta titre="Une ligne avec NumPy"
La variance de qui, en bas ?
:::

:::manipuler ref=K12 kp=INFO-201.C2:beta modele=fonction famille=affine m=1.5 p=0 x=3 x_min=-8 x_max=8 x_pas=1 niveau=-6 y_min=-12 y_max=12 nom_x="indice (%)" nom_y="action (%)" sans=formule,racines masquer=antecedent titre="Jusqu'à −6 %"
Fais bouger l'indice.
:::

:::classer ref=K13 kp=INFO-201.C2:beta figure=pentes titre="Trois façons de suivre l'indice"
Compare à 1.
:::

:::piege ref=K14 kp=INFO-201.C2:beta confiance=oui titre="Petit bêta, petit risque ?"
D'où vient la chute ?
--- apres ---
Que mesure le bêta ? Le lien avec l'indice. Le risque propre à l'entreprise lui échappe.
:::

:::recap refs=P2,K15/1 kp=INFO-201.C2:beta titre="Du bêta aux euros"
:::

## Ce que l'indice n'explique pas {#S4}

:::predire ref=K16 kp=INFO-201.C2:alpha titre="Le demi-point en plus"
Retire la part de l'indice.
--- apres ---
**Alpha** : ce qui reste en moyenne, une fois retiré bêta × indice. C'est la constante de la droite.
:::

:::estompe ref=K17 kp=INFO-201.C2:alpha montrer=0 titre="Du mois à l'année"
**L'idée** : indice × bêta, puis le reste.
--- etape but="La part de l'indice" ---
Multiplie.
--- etape but="Le reste" ---
Retire.
--- etape but="Sur un an" ---
Douze mois.
:::

:::carte ref=K18 kp=INFO-201.C2:alpha titre="Les deux d'un coup"
Quel coefficient est la constante ?
:::

:::exemple ref=K20/2 kp=INFO-201.C2:alpha pourquoi_apres=1 titre="Un alpha négatif"
Action 6 %, indice 10 %, bêta 0,8.
--- etape but="La part de l'indice" ---
$0{,}8 \times 10 = 8$ %.
--- etape but="Le reste" ---
$6 - 8 = -2$ % : elle a fait moins que prévu.
:::

:::piege ref=K19 kp=INFO-201.C2:alpha confiance=oui titre="Un alpha formidable ?"
Compte d'abord la part de l'indice.
--- apres ---
Battre l'indice, est-ce avoir un alpha ? Pas si l'on a pris deux fois son risque.
:::

:::recap refs=P3,K20/1 kp=INFO-201.C2:alpha titre="Retirer la part de l'indice"
:::

## Ce que le bêta ne prouve pas {#S5}

:::predire ref=K22 kp=INFO-201.C2:limites titre="Deux sites, deux bêtas"
Même action, même jour.
--- apres ---
Un bêta dépend de l'**indice**, de la **période** et de la **fréquence**. Écris-les toujours.
:::

:::estompe ref=K23 kp=INFO-201.C2:limites montrer=0 titre="Une fourchette, pas un point"
**L'idée** : deux erreurs types de chaque côté.
--- etape but="Le bas" ---
Retire 0,4.
--- etape but="Le haut" ---
Ajoute 0,4.
--- etape but="La question" ---
1 est-il dedans ?
:::

:::classer ref=K26 kp=INFO-201.C2:limites titre="Établi, pas prouvé, ou faux"
Passé, avenir, ou confusion ?
:::

:::piege ref=K25 kp=INFO-201.C2:limites confiance=oui titre="L'entreprise a changé"
Cinq ans de données, et une grande nouvelle.
--- apres ---
Un bêta est-il gravé dans l'action ? Non : il suit l'activité et les dettes.
:::

:::recap refs=P4,K24/1 kp=INFO-201.C2:limites titre="Loin de zéro ?"
:::

## Comme un quant {#S6}

:::carte ref=K27 kp=INFO-201.C2:aligner lire=def-aligner titre="Du fichier au bêta"
Où naissent les bêtas faux ?
:::

:::carte ref=K28 kp=INFO-201.C2:aligner titre="Tokyo répond demain"
Un décalage d'un jour.
:::

:::carte ref=K31 kp=INFO-201.C2:beta titre="Le nuage du modèle"
Un point par mois.
:::

:::carte ref=K21 kp=INFO-201.C2:alpha titre="Au-dessus du livret"
On ne paie pas un gérant pour un livret.
:::

:::carte ref=K29 kp=INFO-201.C2:beta titre="Effacer l'indice"
Pense à l'exposition, pas au montant.
:::

:::piege ref=K30 kp=INFO-201.C2:alpha confiance=oui titre="« Ai-je de l'alpha ? »"
Il te manque un nombre.
--- apres ---
Quelle question poser d'abord ? « Quel est ton bêta ? »
:::

:::recap refs=K32/1,K32/2 kp=INFO-201.C2:alpha titre="De la covariance à l'alpha"
:::

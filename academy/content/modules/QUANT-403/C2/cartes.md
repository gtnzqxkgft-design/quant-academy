## Les gagnantes d'hier {#S1}

:::mission ref=K01 kp=QUANT-403.C2:tri retour=S6 titre="Acheter ce qui a déjà monté ?"
Ton intuition : trop tard, ou pas encore ?
--- apres ---
Jegadeesh et Titman publient ce résultat en 1993. Depuis, on l'a cherché dans beaucoup de pays. Reste à savoir ce qu'il en reste après les **frais**, et quand il **casse**.
:::

:::predire ref=K02 kp=QUANT-403.C2:tri titre="Gagner des deux côtés"
Tu as vendu les perdantes.
--- apres ---
Gain = rendement des gagnantes − rendement des perdantes.
:::

## Classer sans tricher {#S2}

:::estompe ref=K03 kp=QUANT-403.C2:tri montrer=0 figure=fenetres titre="Douze mois, moins un"
**L'idée** : mesurer le passé, sauter un mois, puis investir.
--- etape but="La formation" ---
Du premier prix au deuxième.
--- etape but="Jusqu'à aujourd'hui" ---
Le dernier mois change tout.
--- etape but="Le mois sauté" ---
Attention au signe.
:::

:::piege ref=K04 kp=QUANT-403.C2:tri confiance=oui titre="Pourquoi sauter un mois ?"
Que fait souvent une action juste après un bond ?
--- apres ---
Une hausse se prolonge-t-elle toujours ? Sur un mois, elle recule souvent un peu. Sur un an, elle a plutôt continué.
:::

:::classer ref=K05 kp=QUANT-403.C2:tri titre="Le rang, pas le rendement"
Cent en haut, cent en bas.
:::

:::carte ref=K06 kp=QUANT-403.C2:tri titre="Deux groupes, en Python"
Une liste triée se lit aussi par la fin.
:::

:::recap refs=P1,K07/1 kp=QUANT-403.C2:tri titre="Formation et gain"
:::

## Garder plusieurs mois {#S3}

:::predire ref=K08 kp=QUANT-403.C2:detention titre="Six mois, mais chaque mois"
Pense à plusieurs portefeuilles en parallèle.
--- apres ---
On ne remplace que le plus ancien : c'est la méthode des portefeuilles **décalés**.
:::

:::estompe ref=K09 kp=QUANT-403.C2:detention montrer=0 titre="Quatre portefeuilles à la fois"
**L'idée** : chaque portefeuille reçoit une part égale du capital.
--- etape but="Le gain du mois" ---
Une moyenne.
--- etape but="Le renouvellement" ---
Un portefeuille sur quatre.
--- etape but="Sur l'année" ---
Combien de fois quatre mois ?
:::

:::carte ref=K12 kp=QUANT-403.C2:detention titre="Et pendant trois ans ?"
Une avance dure-t-elle toujours ?
:::

:::carte ref=K28 kp=QUANT-403.C2:detention titre="Cent vingt mesures ?"
Que partagent deux mesures voisines ?
:::

:::recap refs=P2,K11/1 kp=QUANT-403.C2:detention titre="Parts et moyennes"
:::

## Payer la rotation {#S4}

:::estompe ref=K15 kp=QUANT-403.C2:net montrer=0 titre="Du brut au net"
**L'idée** : chaque échange coûte, même quand il ne sert à rien.
--- etape but="Les frais" ---
Rotation × coût.
--- etape but="Le net" ---
Ce qui reste.
--- etape but="Sur un an" ---
Douze mois.
:::

:::manipuler ref=K13 kp=QUANT-403.C2:net modele=fonction famille=affine m=-0.4 p=0.8 x=0 x_min=0 x_max=3 x_pas=0.25 y_min=-0.5 y_max=1 nom_x="rotation par mois" nom_y="gain net (%)" sans=formule masquer=racines titre="Échange de plus en plus"
Augmente la rotation, cran par cran.
:::

:::carte ref=K14 kp=QUANT-403.C2:net titre="Mesurer la rotation"
Un achat et une vente coûtent tous les deux.
:::

:::piege ref=K17 kp=QUANT-403.C2:net confiance=oui titre="Même gain, vraiment ?"
Lequel change le plus souvent d'avis ?
--- apres ---
Deux gains bruts égaux se valent-ils ? Non : c'est le net que tu mets dans ta poche.
:::

:::carte ref=K18 kp=QUANT-403.C2:net titre="Vendre les perdantes"
Que faut-il pour vendre ce que l'on n'a pas ?
:::

:::exemple ref=K16/2 kp=QUANT-403.C2:net pourquoi_apres=1 titre="Que reste-t-il ?"
Brut 1,5 %, rotation 300 %, frais 0,2 %.
--- etape but="La rotation" ---
Trois fois le capital.
--- etape but="Les frais" ---
$3 \times 0{,}2 = 0{,}6$ %.
--- etape but="Le net" ---
$1{,}5 - 0{,}6 = 0{,}9$ %.
:::

:::recap refs=P3,K16/1 kp=QUANT-403.C2:net titre="Deux gains nets"
:::

## Ce qui se cache derrière {#S5}

:::predire ref=K19 kp=QUANT-403.C2:lecture titre="Après une belle année"
Qui monte le plus quand tout monte ?
--- apres ---
Le bêta de la stratégie **change** avec le passé du marché.
:::

:::estompe ref=K20 kp=QUANT-403.C2:lecture montrer=0 titre="Le rebond qui fait mal"
**L'idée** : séparer le marché et le momentum.
--- etape but="Le bêta" ---
Achats moins ventes.
--- etape but="Le rebond" ---
Bêta × marché.
--- etape but="Le résultat" ---
Ajoute le reste.
:::

:::carte ref=K22 kp=QUANT-403.C2:lecture titre="Retirer le marché"
Le bêta des achats, puis celui des ventes.
:::

:::classer ref=K23 kp=QUANT-403.C2:lecture titre="Trois explications"
Trop lent, trop loin, ou risqué ?
:::

:::recap refs=P4,K21/2 kp=QUANT-403.C2:lecture titre="Deux bêtas"
:::

## Comme en entretien {#S6}

:::carte ref=K25 kp=QUANT-403.C2:tri lire=def-momentum titre="De bout en bout"
Rien du futur.
:::

:::carte ref=K24 kp=QUANT-403.C2:lecture titre="Cent actions, un secteur"
De quoi dépendent-elles toutes ?
:::

:::piege ref=K27 kp=QUANT-403.C2:tri confiance=oui titre="Les faillites disparues"
Quelles perdantes manquent ?
--- apres ---
Un biais embellit-il toujours une stratégie ? Pas ici : vendre une future faillite rapporte beaucoup.
:::

:::carte ref=K26 kp=QUANT-403.C2:lecture titre="Avant, après la publication"
Que sait-on de plus aujourd'hui ?
:::

:::carte ref=K29 kp=QUANT-403.C2:net titre="Deux cents fois plus gros"
Qui bouge le prix, au fond ?
:::

:::recap refs=K30/1,K30/2 kp=QUANT-403.C2:tri titre="Acheter, vendre"
:::

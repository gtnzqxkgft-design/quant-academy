## D'où vient l'avance ? {#S1}

:::mission ref=K01 kp=PORT-503.C4:allocation retour=S6 titre="Trois points de mieux"
Deux décisions possibles : quels secteurs, quels titres.
--- apres ---
Une avance se découpe. On sépare le **poids des secteurs** du **choix des titres** : c'est l'attribution de Brinson.
:::

:::predire ref=K02 kp=PORT-503.C4:allocation titre="L'indice entier"
On aura besoin de ce nombre partout.
--- apres ---
11 % : c'est ce que gagne un euro placé sans rien décider.
:::

## Choisir les secteurs {#S2}

:::predire ref=K03 kp=PORT-503.C4:allocation titre="Moins d'énergie"
Que gagnait l'argent placé ailleurs ?
--- apres ---
Un secteur qui monte moins que l'ensemble mérite un poids plus faible.
:::

:::estompe ref=K04 kp=PORT-503.C4:allocation montrer=0 titre="Deux écarts de poids"
**L'idée** : poids en plus, fois avance du secteur.
--- etape but="La technologie" ---
20 points de poids en plus.
--- etape but="L'énergie" ---
20 points de poids en moins.
--- etape but="L'ensemble" ---
Additionne.
:::

:::piege ref=K05 kp=PORT-503.C4:allocation confiance=oui titre="Un secteur qui monte"
Compare-le à l'ensemble, pas à zéro.
--- apres ---
Gagner de l'argent sur un secteur suffit-il ? Non : il faut qu'il gagne plus que le reste.
:::

:::manipuler ref=K19 kp=PORT-503.C4:allocation modele=fonction famille=affine m=0.09 p=-3.6 x=40 x_min=40 x_max=80 x_pas=10 niveau=2.7 y_min=0 y_max=4 nom_x="poids (%)" nom_y="allocation" sans=formule,racines masquer=antecedent titre="Charger un secteur"
Augmente le poids, cran par cran.
:::

:::carte ref=K07 kp=PORT-503.C4:allocation lire=def-allocation titre="L'allocation, en Python"
Deux écarts, multipliés.
:::

:::recap refs=P1,K06/1 kp=PORT-503.C4:allocation titre="Deux allocations"
:::

## Choisir les titres {#S3}

:::predire ref=K08 kp=PORT-503.C4:selection titre="De bons titres d'énergie"
Combien de points de mieux que le secteur ?
--- apres ---
On prend le poids de l'**indice** : le gérant de titres n'a pas décidé du poids.
:::

:::piege ref=K10 kp=PORT-503.C4:selection confiance=oui titre="18 %, c'est beaucoup"
Que gagnait-on en achetant tout le secteur ?
--- apres ---
Un gros gain prouve-t-il un bon choix ? Pas si tout le secteur a fait mieux.
:::

:::estompe ref=K09 kp=PORT-503.C4:selection montrer=0 titre="Deux secteurs, deux choix"
**L'idée** : poids de l'indice, fois avance des titres.
--- etape but="La technologie" ---
Titres moins secteur.
--- etape but="L'énergie" ---
Même calcul.
--- etape but="L'ensemble" ---
Garde les signes.
:::

:::classer ref=K12 kp=PORT-503.C4:selection titre="Quelle décision ?"
Un poids, un titre, ou rien.
:::

:::carte ref=K18 kp=PORT-503.C4:selection titre="Sans choisir les poids"
Juge-le sur ce qu'il décide.
:::

:::recap refs=P2,K11/1 kp=PORT-503.C4:selection titre="Deux sélections"
:::

## Le compte est bon {#S4}

:::predire ref=K14 kp=PORT-503.C4:somme titre="Quand les deux se croisent"
Plus de poids, sur de moins bons titres.
--- apres ---
**Interaction** = écart de poids × avance des titres. C'est ce que les deux premiers effets laissent de côté.
:::

:::estompe ref=K13 kp=PORT-503.C4:somme montrer=0 figure=morceaux titre="Le dernier morceau"
**L'idée** : le coin où les deux décisions se croisent.
--- etape but="La technologie" ---
Plus de poids, moins bons titres.
--- etape but="L'énergie" ---
Moins de poids, meilleurs titres.
--- etape but="La vérification" ---
Additionne les trois effets.
:::

:::carte ref=K15 kp=PORT-503.C4:somme titre="Deux effets, en Python"
Quel poids pour chacun ?
:::

:::piege ref=K17 kp=PORT-503.C4:somme confiance=oui titre="Deux méthodes honnêtes"
Écris les deux formules côte à côte.
--- apres ---
Deux sociétés donnent deux sélections différentes : l'une ment-elle ? Non, si chacune dit quel poids elle utilise.
:::

:::recap refs=P3,K16/1 kp=PORT-503.C4:somme titre="Deux interactions"
:::

## Plusieurs périodes {#S5}

:::estompe ref=K20 kp=PORT-503.C4:durees montrer=0 titre="Dix points, deux fois"
**L'idée** : composer d'abord, comparer ensuite.
--- etape but="Le fonds" ---
Multiplie ses coefficients.
--- etape but="L'indice" ---
Pareil.
--- etape but="L'avance" ---
Une différence.
:::

:::piege ref=K21 kp=PORT-503.C4:durees confiance=oui titre="La somme ne tombe pas juste"
Reprends l'exemple des deux trimestres.
--- apres ---
Une attribution annuelle est-elle une simple addition ? Non : il faut une méthode de chaînage.
:::

:::exemple ref=K22/1 kp=PORT-503.C4:durees pourquoi_apres=1 titre="Une avance qui s'enchaîne"
Fonds : +20 %, deux fois. Indice : +10 %, deux fois.
--- etape but="Une période" ---
$1{,}2 \div 1{,}1 \approx 1{,}091$.
--- etape but="Deux périodes" ---
$1{,}091 \times 1{,}091 \approx 1{,}19$.
--- etape but="Vérifier" ---
$1{,}44 \div 1{,}21 \approx 1{,}19$. Les avances géométriques s'enchaînent exactement.
:::

:::carte ref=K23 kp=PORT-503.C4:durees titre="Des poids périmés"
Que détenait-il vraiment en juin ?
:::

:::carte ref=K24 kp=PORT-503.C4:durees titre="Dans quel ordre ?"
Du découpage à la vérification.
:::

:::recap refs=P4,K22/2 kp=PORT-503.C4:durees titre="Deux avances géométriques"
:::

## Comme en entretien {#S6}

:::estompe ref=K25 kp=PORT-503.C4:somme montrer=0 titre="Europe et États-Unis"
**L'idée** : l'avance d'abord, puis ses morceaux.
--- etape but="L'avance" ---
Fonds moins indice.
--- etape but="Les pays" ---
Chaque pays contre l'indice entier.
--- etape but="Les titres" ---
Chaque choix contre son pays.
:::

:::carte ref=K26 kp=PORT-503.C4:selection titre="Le découvreur de titres"
Compare ce qu'il dit et ce que montrent les nombres.
:::

:::carte ref=K27/1 kp=PORT-503.C4:allocation titre="L'argent qui dort"
Les liquidités sont un secteur comme un autre.
:::

:::carte ref=K28 kp=PORT-503.C4:somme titre="Pays ou secteurs"
Qu'est-ce qui dépend du découpage ?
:::

:::carte ref=K30 kp=PORT-503.C4:somme titre="Un demi-point disparu"
Que ne voit pas ce calcul ?
:::

:::recap refs=K29/1,K29/2 kp=PORT-503.C4:somme titre="Le morceau manquant"
:::

## Vingt-cinq, ou deux ? {#S1}

:::mission ref=K01 kp=QUANT-401.C4:erreurs retour=S6 titre="Deux études, un seul marché"
Que se passe-t-il pour 500 actions, un jour de panique ?
--- apres ---
Beaucoup de lignes ne font pas beaucoup d'informations. En 1973, Fama et MacBeth proposent une parade simple : une régression **par mois**, puis une moyenne.
:::

:::predire ref=K02 kp=QUANT-401.C4:coupe titre="Un point de ratio"
C'est la pente d'une droite.
--- apres ---
Avantage = pente × écart de caractéristique.
:::

## Un mois à la fois {#S2}

:::classer ref=K03 kp=QUANT-401.C4:coupe titre="Le temps, ou les titres ?"
Demande-toi ce qu'est un point du nuage.
:::

:::estompe ref=K04 kp=QUANT-401.C4:coupe montrer=0 titre="La pente d'un mois"
**L'idée** : une droite à travers les actions du mois.
--- etape but="Les écarts ensemble" ---
Écart du ratio × écart du rendement.
--- etape but="La pente" ---
Rapporte aux carrés des écarts du ratio.
--- etape but="La lecture" ---
Combien de points de ratio entre elles ?
:::

:::manipuler ref=K13 kp=QUANT-401.C4:coupe modele=fonction famille=affine m=0.5 p=-1 x=0 x_min=0 x_max=8 x_pas=1 niveau=1.5 y_min=-1.5 y_max=3.2 nom_x="ratio" nom_y="rendement (%)" sans=formule,racines masquer=antecedent titre="Lire la droite du mois"
Augmente le ratio, cran par cran.
:::

:::piege ref=K05 kp=QUANT-401.C4:coupe confiance=oui titre="Un mauvais mois"
Combien de mois faut-il pour juger ?
--- apres ---
Une pente négative tue-t-elle une idée ? Non : on juge la moyenne de centaines de pentes.
:::

:::carte ref=K06 kp=QUANT-401.C4:coupe titre="Des rangs, pas des monstres"
Combien d'actions sont plus petites ?
:::

:::recap refs=P1,K07/1 kp=QUANT-401.C4:coupe titre="Deux avantages"
:::

## Puis la moyenne {#S3}

:::carte ref=K10 kp=QUANT-401.C4:fmb lire=def-fmb titre="La méthode, dans l'ordre"
Le ratio d'abord, le rendement ensuite.
:::

:::estompe ref=K08 kp=QUANT-401.C4:fmb montrer=0 figure=mois titre="Quatre pentes, une prime"
**L'idée** : traiter les pentes comme de simples nombres.
--- etape but="La moyenne" ---
C'est la prime.
--- etape but="La dispersion" ---
Une racine à la fin.
--- etape but="Le verdict" ---
Compte la prime en erreurs types.
:::

:::carte ref=K14 kp=QUANT-401.C4:fmb titre="Fama et MacBeth, en Python"
Une pente par tour de boucle.
:::

:::carte ref=K12 kp=QUANT-401.C4:fmb titre="Une pente qui s'achète"
Quelles actions pèsent en positif, lesquelles en négatif ?
:::

:::exemple ref=K09/1 kp=QUANT-401.C4:fmb pourquoi_apres=1 titre="Au moins combien, par an ?"
Moyenne 0,9 %, écart type 4 %, sur 400 mois.
--- etape but="L'erreur type" ---
$4 \div 20 = 0{,}2$ %.
--- etape but="Le bas, par mois" ---
$0{,}9 - 2 \times 0{,}2 = 0{,}5$ %.
--- etape but="Le bas, par an" ---
$12 \times 0{,}5 = 6$ %.
:::

:::recap refs=P2,K11/1 kp=QUANT-401.C4:fmb titre="Deux statistiques"
:::

## Combien d'informations ? {#S4}

:::predire ref=K15 kp=QUANT-401.C4:erreurs titre="Cent fois la même histoire"
Que t'apprend la centième action ?
--- apres ---
Des actions liées comptent pour moins que leur nombre.
:::

:::estompe ref=K16 kp=QUANT-401.C4:erreurs montrer=0 titre="Une précision imaginaire"
**L'idée** : comparer avec et sans indépendance.
--- etape but="Sans lien" ---
Une racine de 100.
--- etape but="Avec un lien" ---
Le nombre d'actions ne sert presque plus.
--- etape but="L'illusion" ---
Un rapport.
:::

:::carte ref=K19 kp=QUANT-401.C4:erreurs titre="Dix fois plus d'actions"
Qu'as-tu ajouté, au fond ?
:::

:::piege ref=K18 kp=QUANT-401.C4:erreurs confiance=oui titre="Des mois qui se ressemblent"
Pense aux cent actions, mais dans le temps.
--- apres ---
La méthode corrige-t-elle tout ? Non : elle suppose encore des mois indépendants.
:::

:::recap refs=P3,K17/1 kp=QUANT-401.C4:erreurs titre="Compter les vraies informations"
:::

## Lire une prime {#S5}

:::predire ref=K20 kp=QUANT-401.C4:lecture titre="Un bêta flou"
Imagine les points qui s'étalent sur le côté.
--- apres ---
C'est l'**atténuation** : du bruit sur l'axe du bas aplatit la droite.
:::

:::carte ref=K23 kp=QUANT-401.C4:lecture titre="Une prime qui fond"
Quelles actions ont un grand ratio ?
:::

:::piege ref=K26 kp=QUANT-401.C4:lecture confiance=oui titre="Précise, et minuscule"
Calcule la prime sur un an.
--- apres ---
Un grand $t$ veut-il dire une grande prime ? Non : il mesure la précision.
:::

:::carte ref=K25 kp=QUANT-401.C4:lecture titre="Le poids des minuscules"
Qui vote, dans cette régression ?
:::

:::recap refs=P4,K21/1 kp=QUANT-401.C4:lecture titre="Deux primes aplaties"
:::

## Comme en entretien {#S6}

:::classer ref=K24 kp=QUANT-401.C4:lecture titre="Trois lignes d'un tableau"
Le signe, puis le $t$.
:::

:::carte ref=K27 kp=QUANT-401.C4:lecture titre="Le ratio de fin janvier"
Que contient un prix de fin janvier ?
:::

:::carte ref=K29 kp=QUANT-401.C4:fmb titre="Quand a-t-on gagné ?"
Une moyenne cache un film.
:::

:::carte ref=K28 kp=QUANT-401.C4:lecture titre="Le bêta ne paie pas ?"
Que prédisait le MEDAF ?
:::

:::recap refs=K22/1,K22/2 kp=QUANT-401.C4:lecture titre="Par an, combien ?"
:::

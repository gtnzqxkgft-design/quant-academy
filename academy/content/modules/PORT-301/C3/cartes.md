## Équilibré, vraiment ? {#S1}

:::mission ref=K01 kp=PORT-301.C3:contributions retour=S6 figure=camembert titre="Soixante et quarante"
C'est le portefeuille « prudent » le plus connu.
--- apres ---
Partager l'argent et partager le **risque** sont deux choses différentes. Ce chapitre partage le risque.
:::

:::predire ref=K02/1 kp=PORT-301.C3:contributions titre="Moitié-moitié"
La même somme des deux côtés.
--- apres ---
Le risque se partage selon les **carrés** : l'actif agité écrase l'autre.
:::

## Qui porte le risque ? {#S2}

:::exemple ref=K03/1 kp=PORT-301.C3:contributions pourquoi_apres=1 titre="Deux lignes sans lien"
70 % à une volatilité de 10 %, 30 % à une volatilité de 80 %.
--- etape but="Le mouvement de chaque ligne" ---
$0{,}7 \times 10 = 7$ et $0{,}3 \times 80 = 24$ points.
--- etape but="Le total" ---
$7^2 + 24^2 = 625$.
--- etape but="La part de la première" ---
$49 \div 625 \approx 8$ %.
:::

:::estompe ref=K05 kp=PORT-301.C3:contributions montrer=0 titre="Du mouvement à la part"
**L'idée** : une ligne compte par sa part **fois** sa volatilité.
--- etape but="Le mouvement" ---
Une part, une volatilité.
--- etape but="La volatilité totale" ---
Les carrés, puis la racine.
--- etape but="La part du risque" ---
Un carré, comparé au total.
:::

:::piege ref=K04 kp=PORT-301.C3:contributions confiance=oui titre="Dix fois dix pour cent"
Un partage qui paraît très juste.
--- apres ---
Des parts égales d'argent ne donnent des risques égaux que pour des actifs qui se ressemblent.
:::

:::recap refs=P1,K06/1 kp=PORT-301.C3:contributions titre="Avec un lien"
:::

## L'inverse de la volatilité {#S3}

:::predire ref=K07 kp=PORT-301.C3:inverse titre="Deux fois plus agité"
Le même effet des deux côtés.
--- apres ---
Une part proportionnelle à $\frac{1}{\sigma}$ : c'est la méthode la plus simple pour calmer un portefeuille.
:::

:::manipuler modele=fonction famille=affine m=20 p=0 compare=affine compare_m=-5 compare_p=5 x=0 x_min=0 x_max=1 x_pas=0.05 y_min=0 y_max=20 nom_a="actions" nom_b="obligations" nom_x="part x d'actions" nom_y="risque (points)" sans=racines masquer=image_b ref=K09 kp=PORT-301.C3:inverse titre="Où les risques se croisent"
Pars de zéro action, et avance.
:::

:::carte ref=K08/1 kp=PORT-301.C3:inverse lire=def-inverse titre="La formule à deux actifs"
Une fraction très courte.
:::

:::piege ref=K11 kp=PORT-301.C3:inverse confiance=oui titre="Deux jumeaux et un étranger"
Un tiers chacun, trois volatilités égales.
--- apres ---
L'inverse de la volatilité ignore les **corrélations**. Elle marche bien quand elles sont toutes proches.
:::

:::recap refs=P2,K13/1 kp=PORT-301.C3:inverse titre="Deux, puis trois actifs"
:::

## La parité de risque {#S4}

:::predire ref=K14 kp=PORT-301.C3:parite titre="Égal, oui, mais quoi ?"
Quatre lignes, une égalité.
--- apres ---
**Parité de risque** : des parts du risque égales, corrélations comprises.
:::

:::estompe ref=K10 kp=PORT-301.C3:parite montrer=0 titre="Vérifier avec un lien"
**L'idée** : partager le terme commun en deux moitiés.
--- etape but="La variance" ---
Deux carrés, et le lien.
--- etape but="Le terme de la première" ---
Son carré, et sa moitié du lien.
--- etape but="Sa part" ---
Le terme, comparé à la variance.
:::

:::carte ref=K15 kp=PORT-301.C3:parite lire=prop-deux titre="Le lien change, et alors ?"
Deux actifs seulement.
:::

:::carte ref=K17 kp=PORT-301.C3:parite titre="Dix actifs, pas de formule"
Un programme avance pas à pas.
:::

:::piege ref=K18 kp=PORT-301.C3:parite confiance=oui titre="Le moins risqué de tous ?"
Un partage si harmonieux.
--- apres ---
Partager le risque et le **minimiser** sont deux buts différents.
:::

:::recap refs=P3,K16/1 kp=PORT-301.C3:parite titre="Des risques égaux"
:::

## Comparer, puis ajouter du levier {#S5}

:::classer ref=K20 kp=PORT-301.C3:comparer titre="Trois méthodes, trois portefeuilles"
Le rapport entre les deux parts les trahit.
:::

:::predire ref=K21 kp=PORT-301.C3:comparer titre="Trop calme"
Le client voudrait gagner davantage.
--- apres ---
On garde les proportions, et on agrandit avec un **emprunt** : le portefeuille est « levé ».
:::

:::exemple ref=K23/1 kp=PORT-301.C3:comparer pourquoi_apres=1 titre="Le prix de l'emprunt"
Rendement 7 %, levier 3, emprunt à 4 %.
--- etape but="Le gain" ---
$3 \times 7 = 21$.
--- etape but="L'intérêt" ---
On emprunte 2 fois le capital : $2 \times 4 = 8$.
--- etape but="Ce qui reste" ---
$21 - 8 = 13$ %.
:::

:::piege ref=K24 kp=PORT-301.C3:comparer confiance=oui titre="À l'abri ?"
Beaucoup d'obligations, beaucoup d'emprunt.
--- apres ---
Les quatre risques peuvent être égaux et tomber le même mois.
:::

:::recap refs=P4,K22/1 kp=PORT-301.C3:comparer titre="Choisir sa volatilité"
:::

## Comme un quant {#S6}

:::carte ref=K26 kp=PORT-301.C3:comparer titre="Ce qu'elles ne demandent pas"
Trois méthodes modestes.
:::

:::carte ref=K25 kp=PORT-301.C3:inverse titre="Trop calme pour être vrai"
Un demi pour cent de volatilité.
:::

:::carte ref=K27 kp=PORT-301.C3:comparer titre="Plus grand, ou meilleur ?"
Levier de 2, emprunt au taux sans risque.
:::

:::carte ref=K30 kp=PORT-301.C3:comparer titre="Tous à la même porte"
Une règle très répandue.
:::

:::recap refs=K12/1,K28/1,K29/1 kp=PORT-301.C3:parite titre="Jumeaux, chocs et prix"
:::

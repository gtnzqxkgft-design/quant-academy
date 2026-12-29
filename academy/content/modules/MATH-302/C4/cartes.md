## Dix taux, trois nombres {#S1}

:::mission ref=K01 kp=MATH-302.C4:lire retour=S6 titre="Dix taux, trois nombres"
Ton chef veut la journée résumée en une phrase. Tu as dix colonnes.
--- apres ---
Quand des colonnes bougent ensemble, quelques axes bien choisis racontent presque tout. On les trouve avec les valeurs propres de la matrice de covariance.
:::

:::predire ref=K02 kp=MATH-302.C4:axe figure=nuage-axe titre="Un seul axe"
Regarde la forme du nuage.
--- apres ---
On l'appelle la **première composante principale**. La deuxième lui est perpendiculaire, et ainsi de suite.
:::

## Préparer la table {#S2}

:::carte ref=K03/1 kp=MATH-302.C4:centrer lire=def-centrer titre="Partir du centre"
On s'intéresse aux écarts, pas au niveau de départ.
:::

:::estompe ref=K04 kp=MATH-302.C4:centrer montrer=0 titre="La matrice de covariance"
**L'idée** : trois sommes de produits, puis une division.
--- etape but="La variance de x" ---
$(4 + 1 + 1) \div 2 = 3$.
--- etape but="La covariance" ---
$(6 + 1 + 2) \div 2 = 4{,}5$.
--- etape but="La variance de y" ---
$(9 + 1 + 4) \div 2 = 7$.
:::

:::piege ref=K05 kp=MATH-302.C4:centrer confiance=oui titre="Une étape que l'on oublie"
Le calcul marche sans elle. Le résultat, lui, change de sens.
--- apres ---
Certains outils centrent tout seuls, d'autres non. Vérifie-le avant de lire un résultat.
:::

:::carte ref=K06 kp=MATH-302.C4:centrer titre="Jamais sous zéro"
Une vérification simple, pour repérer une matrice fausse.
:::

:::recap refs=P1,K03/2 kp=MATH-302.C4:centrer titre="Nombre, moins moyenne"
:::

## Le grand axe {#S3}

:::carte ref=K07/1 kp=MATH-302.C4:axe lire=prop-axe figure=deux-axes titre="Mesurer l'étalement"
Le grand axe traverse le nuage dans sa longueur.
:::

:::estompe ref=K08 kp=MATH-302.C4:axe montrer=0 titre="Deux axes, un total"
**L'idée** : une variance par axe, et un total qui ne bouge pas.
--- etape but="Le grand axe" ---
$9 + 4 = 13$.
--- etape but="Le petit axe" ---
$9 - 4 = 5$.
--- etape but="Le total" ---
$13 + 5 = 18 = 9 + 9$.
:::

:::manipuler modele=fonction famille=affine m=1 p=4 x=0 x_min=0 x_max=4 x_pas=0.5 y_min=0 y_max=10 niveau=7 nom_x="covariance" nom_y="variance du grand axe" sans=formule,racines masquer=antecedent ref=K14 kp=MATH-302.C4:axe titre="Lie les deux actions"
Augmente la covariance : les points se rapprochent d'une droite.
--- apres ---
À 4, les deux actions bougent exactement pareil. Le grand axe porte toute la variance : 8 sur 8.
:::

:::piege ref=K09 kp=MATH-302.C4:axe confiance=oui titre="Une action, ou un mélange ?"
On lit souvent cette phrase.
--- apres ---
Choisir des colonnes, c'est trier. Trouver des axes, c'est **tourner** la table.
:::

:::carte ref=K10 kp=MATH-302.C4:axe titre="Quand les variances diffèrent"
L'axe se penche vers l'action la plus agitée.
:::

:::classer ref=K11 kp=MATH-302.C4:axe titre="Trois mots, trois rôles"
Un axe, ses actions, ses jours.
:::

:::recap refs=P2,K07/2 kp=MATH-302.C4:axe titre="Variance le long d'un axe"
:::

## Combien d'axes garder ? {#S4}

:::carte ref=K13/1 kp=MATH-302.C4:part lire=def-part titre="La part expliquée"
Une fraction toute simple.
:::

:::carte ref=K15/1 kp=MATH-302.C4:part titre="Un total déjà connu"
Pas besoin de calculer toutes les valeurs propres.
:::

:::carte ref=K16 kp=MATH-302.C4:part titre="Jusqu'à 90 %"
Une règle courante, mais pas une loi.
:::

:::recap refs=P3,K13/2,K15/2 kp=MATH-302.C4:part titre="Trois parts"
:::

## Le score d'un jour {#S5}

:::carte ref=K18/1 kp=MATH-302.C4:score lire=def-score titre="Une ombre sur l'axe"
Deux nombres entrent, un seul sort.
:::

:::exemple ref=K19 kp=MATH-302.C4:score pourquoi_apres=2 titre="Aller et retour"
Axe $(0{,}6 \,; 0{,}8)$. Un jour centré : $(5 \,; -5)$.
--- etape but="Le score" ---
$5 \times 0{,}6 - 5 \times 0{,}8 = -1$.
--- etape but="Reconstruire" ---
$-1$ fois l'axe : $(-0{,}6 \,; -0{,}8)$.
--- etape but="L'erreur" ---
$(5{,}6 \,; -4{,}2)$ : très grande. Ce jour-là, les deux actions se sont opposées.
:::

:::carte ref=K20/1 kp=MATH-302.C4:score titre="Ce que l'on perd"
Avant même de reconstruire, tu connais l'erreur moyenne.
:::

:::recap refs=P4,K18/2 kp=MATH-302.C4:score titre="Produit scalaire"
:::

## Lire un axe {#S6}

:::predire ref=K21 kp=MATH-302.C4:lire titre="Que des signes plus"
Lis les poids comme une phrase.
--- apres ---
Pour des actions, le premier axe ressemble presque toujours à cela.
:::

:::classer ref=K22 kp=MATH-302.C4:lire titre="Niveau, pente, courbure"
Regarde les signes, dans l'ordre : court, moyen, long.
:::

:::piege ref=K23 kp=MATH-302.C4:lire confiance=oui titre="Deux ordinateurs, deux réponses"
Mêmes données, même logiciel, signes opposés.
--- apres ---
Avant de comparer deux résultats, choisis une règle : par exemple, le plus grand poids est positif.
:::

:::predire ref=K24 kp=MATH-302.C4:lire titre="Des mètres aux millimètres"
Personne n'a grandi. Seule l'écriture change.
--- apres ---
On divise donc souvent chaque colonne par son écart-type : elles comptent alors toutes autant. La matrice de covariance devient la matrice de **corrélation**.
:::

:::carte ref=K26/1 kp=MATH-302.C4:lire lire=prop-correl titre="Quand toutes les variances valent 1"
Deux colonnes, chacune divisée par son écart-type.
:::

:::recap refs=P5,K25/2,K26/2 kp=MATH-302.C4:lire titre="Unités et corrélation"
:::

## Comme un quant {#S7}

:::carte ref=K17 kp=MATH-302.C4:part titre="Un signal dans le bruit ?"
Une expérience à faire avant de croire à un résultat.
:::

:::carte ref=K12 kp=MATH-302.C4:axe titre="Deux axes, un lien ?"
Une propriété très utile pour mesurer des risques.
:::

:::carte ref=K28/1 kp=MATH-302.C4:score titre="Ne plus dépendre du niveau"
On fait disparaître un seul mouvement, pas tous.
:::

:::carte ref=K29/1 kp=MATH-302.C4:part titre="L'autre chemin"
Tu connais déjà les valeurs singulières. Elles donnent tout.
:::

:::carte ref=K30 kp=MATH-302.C4:lire titre="Et pourquoi ?"
La question que l'on te posera juste après.
:::

:::carte ref=K27/1 kp=MATH-302.C4:axe titre="Cent actions liées"
Une petite corrélation, partagée par toutes.
:::

:::recap refs=K27/2,K28/2,K29/2 kp=MATH-302.C4:axe titre="Trois calculs d'entretien"
:::

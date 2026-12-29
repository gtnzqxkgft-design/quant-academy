## Trois heures de plus {#S1}

:::mission ref=K01 kp=PROB-403.C1:precision retour=S6 titre="Le client veut mieux"
Cent fois plus précis. Rien que ça.
--- apres ---
La précision coûte cher : chaque décimale de plus demande 100 fois plus de tirages. On gagne donc à mieux simuler, avant de simuler plus.
:::

:::predire ref=K02 kp=PROB-403.C1:biais titre="La balance déréglée"
Imagine les 1 000 affichages.
--- apres ---
Ce décalage constant est un **biais**. Répéter ne le corrige pas.
:::

## Viser une précision {#S2}

:::predire ref=K03 kp=PROB-403.C1:precision titre="40 centimes sur 8 euros"
Beaucoup, ou peu ?
--- apres ---
L'erreur relative permet de comparer des prix très différents.
:::

:::manipuler ref=K09 kp=PROB-403.C1:precision modele=fonction famille=exponentielle u0=8 taux=-0.5 x=0 x_min=0 x_max=6 x_pas=1 niveau=1 y_min=0 y_max=9 nom_x="crans" nom_y="erreur" unite_y=€ lettre=t sans=formule masquer=antecedent titre="Quatre fois plus, à chaque cran"
Avance d'un cran à la fois.
:::

:::estompe ref=K04 kp=PROB-403.C1:precision montrer=0 titre="Du petit essai au grand calcul"
**L'idée** : l'erreur suit la racine du nombre de tirages.
--- etape but="Le rapport des erreurs" ---
Ce que tu as, sur ce que tu veux.
--- etape but="Le facteur" ---
Prends le carré.
--- etape but="Le total" ---
Multiplie l'essai.
:::

:::carte ref=K05 kp=PROB-403.C1:precision lire=met-essai titre="Avant de lancer"
On ne lance pas trois heures de calcul au hasard.
:::

:::piege ref=K06 kp=PROB-403.C1:precision confiance=oui titre="Un centime"
Compare l'erreur au prix.
--- apres ---
Un centime, est-ce peu ? Tout dépend du prix. Donne toujours l'erreur **et** ce qu'elle représente.
:::

:::recap refs=P1,K07/1 kp=PROB-403.C1:precision titre="Deux budgets"
:::

## Variance fois temps {#S3}

:::predire ref=K10 kp=PROB-403.C1:efficacite titre="Rapide, ou précis ?"
Compte le temps total, à précision égale.
--- apres ---
Le bon critère est le produit **variance × temps par tirage**. Le plus petit gagne.
:::

:::classer ref=K11 kp=PROB-403.C1:efficacite titre="Une bonne idée ?"
Regarde le produit des deux.
:::

:::estompe ref=K12 kp=PROB-403.C1:efficacite montrer=0 titre="A contre B"
**L'idée** : un produit par méthode, puis un rapport.
--- etape but="La méthode A" ---
Variance fois temps.
--- etape but="La méthode B" ---
Même calcul.
--- etape but="Le verdict" ---
Le plus grand, sur le plus petit.
:::

:::piege ref=K13 kp=PROB-403.C1:efficacite confiance=oui titre="Erreur ÷ 2, temps × 3"
Combien coûterait la même erreur, sans l'astuce ?
--- apres ---
L'erreur ou la variance ? Diviser l'erreur par 2, c'est diviser la variance par 4. Vérifie toujours de laquelle on parle.
:::

:::carte ref=K14 kp=PROB-403.C1:efficacite titre="Le comparateur"
Tu vas t'en servir dans tout ce module.
:::

:::recap refs=P2,K15/1 kp=PROB-403.C1:efficacite titre="Deux duels"
:::

## Deux erreurs différentes {#S4}

:::predire ref=K17 kp=PROB-403.C1:biais figure=cibles titre="Deux tireurs"
Imagine le centre de chaque nuage.
--- apres ---
À gauche, un biais. À droite, du hasard. Seul le second s'efface avec le nombre.
:::

:::classer ref=K20 kp=PROB-403.C1:biais titre="Biais, ou hasard ?"
L'erreur va-t-elle toujours dans le même sens ?
:::

:::estompe ref=K18 kp=PROB-403.C1:biais montrer=0 titre="L'erreur totale"
**L'idée** : comme les côtés d'un triangle rectangle.
--- etape but="Les carrés" ---
Un pour le biais, un pour le hasard.
--- etape but="L'erreur totale" ---
Reviens aux centimes.
--- etape but="Avec plus de tirages" ---
Lequel des deux diminue ?
:::

:::piege ref=K19 kp=PROB-403.C1:biais confiance=oui titre="Un milliard de tirages"
Suis l'arrondi, tirage après tirage.
--- apres ---
Plus de tirages rendent-ils un prix juste ? Non, seulement plus stable. On obtient alors une fourchette étroite autour d'un mauvais prix.
:::

:::recap refs=P3,K21/1 kp=PROB-403.C1:biais titre="Deux erreurs totales"
:::

## Quand la fourchette ment {#S5}

:::predire ref=K22 kp=PROB-403.C1:fiable titre="Zéro faillite"
Mille essais, est-ce beaucoup ?
--- apres ---
Sans un seul cas observé, l'erreur affichée n'a aucun sens.
:::

:::exemple ref=K23/1 kp=PROB-403.C1:fiable pourquoi_apres=1 titre="La règle des trois"
1 200 tirages, aucun cas. Que peut-on dire ?
--- etape but="La question" ---
Quelle probabilité rend encore « aucun cas » plausible, à 5 % près ?
--- etape but="La règle" ---
$3 \div 1\,200 = 0{,}0025$.
--- etape but="La phrase honnête" ---
La probabilité est sans doute inférieure à 0,25 %.
:::

:::carte ref=K16 kp=PROB-403.C1:fiable titre="L'erreur qui remonte"
Quel tirage peut faire cela ?
:::

:::piege ref=K25 kp=PROB-403.C1:fiable confiance=oui titre="S'arrêter au bon moment"
Pense aux essais jetés.
--- apres ---
A-t-on le droit de choisir sa graine ? Oui, avant de voir le résultat. Jamais après.
:::

:::carte ref=K26 kp=PROB-403.C1:fiable titre="Huit ordinateurs"
Les 8 résultats se ressemblent beaucoup.
:::

:::recap refs=P4,K27/1 kp=PROB-403.C1:fiable titre="Borner, puis réunir"
:::

## Comme un quant {#S6}

:::carte ref=K08/1 kp=PROB-403.C1:precision titre="Combien de temps ?"
Un essai chronométré, puis un carré.
:::

:::carte ref=K28 kp=PROB-403.C1:fiable titre="Une moyenne sans mémoire"
Chaque tirage corrige un peu la moyenne.
:::

:::carte ref=K24 kp=PROB-403.C1:fiable titre="Le gain jamais vu"
L'erreur connaît-elle ce qui manque ?
:::

:::carte ref=K29/1 kp=PROB-403.C1:fiable titre="Vingt prix d'un coup"
Combien d'erreurs sont normales ?
:::

:::carte ref=K30 kp=PROB-403.C1:biais titre="Où dépenser ton temps ?"
Compare la taille des deux erreurs.
:::

:::recap refs=K15/2,K15/3 kp=PROB-403.C1:efficacite titre="Deux derniers duels"
:::

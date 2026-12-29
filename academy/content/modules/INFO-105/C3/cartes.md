## La publicité qui dit vrai et qui trompe {#S1}

:::mission ref=K01 kp=INFO-105.C3:cumul retour=S6 titre="5 % de moyenne, et moins d'argent"
Une publicité exacte, un client déçu.
--- apres ---
La moyenne des rendements ne dit pas ce qu'il reste. Les rendements se **composent** : chacun porte sur ce que le précédent a laissé.
:::

:::predire ref=K02 kp=INFO-105.C3:cumul titre="La moitié en plus, la moitié en moins"
La moyenne vaut zéro. Et la richesse ?
--- apres ---
`(1 + r).cumprod()` suit la richesse, une période après l'autre.
:::

## Des prix aux rendements {#S2}

:::classer ref=K03 kp=INFO-105.C3:simple titre="Trois gestes sur la même table"
Un jour, une période, ou des euros ?
:::

:::carte ref=K04 kp=INFO-105.C3:simple lire=def-simple titre="Le meilleur jour"
Une ligne pour toutes les actions.
:::

:::carte ref=K05/1 kp=INFO-105.C3:simple titre="Le rendement du portefeuille"
Chaque action compte selon sa part.
:::

:::piege ref=K06 kp=INFO-105.C3:simple confiance=oui titre="Une seule case vide"
Un prix manque, un seul.
--- apres ---
Un rendement a besoin de deux prix. Une case vide en abîme donc deux.
:::

:::recap refs=P1,K26 kp=INFO-105.C3:simple titre="Du prix au rendement"
:::

## Des rendements à la richesse {#S3}

:::carte ref=K07 kp=INFO-105.C3:cumul titre="De la case vide aux euros"
Cinq gestes pour suivre 100 €.
:::

:::estompe ref=K08 kp=INFO-105.C3:cumul montrer=2 titre="Suivre 100 €"
**L'idée** : un rendement de 2 % multiplie la richesse par 1,02.
--- etape but="Les données" ---
Un rendement par période.
--- etape but="Le départ" ---
100 €, qui multiplient toute la courbe à la fin.
--- etape but="La composition" ---
Le produit des coefficients, au fur et à mesure.
:::

:::exemple ref=K09/1 kp=INFO-105.C3:cumul pourquoi_apres=2 titre="Deux gains à la suite"
100 € gagnent 30 %, puis 20 %.
--- etape but="Le premier gain" ---
$100 \times 1{,}3 = 130$ €.
--- etape but="Le second" ---
$130 \times 1{,}2 = 156$ €.
--- etape but="Le total" ---
56 % de gain, plus que $30 + 20$.
:::

:::predire ref=K11 kp=INFO-105.C3:cumul titre="Cinq baisses de 10 %"
Une chute régulière, jour après jour.
--- apres ---
Chaque baisse porte sur un prix déjà plus petit : la perte totale reste sous la somme.
:::

:::carte ref=K12 kp=INFO-105.C3:cumul figure=sommet lire=def-perte titre="La pire chute"
Pour chaque jour, quel était le plus haut déjà atteint ?
:::

:::recap refs=P2,K29/1 kp=INFO-105.C3:cumul titre="Ce qu'il reste"
:::

## Des rendements qui s'additionnent {#S4}

:::predire ref=K13 kp=INFO-105.C3:log titre="Aller et retour"
Le prix double, puis revient.
--- apres ---
Avec les logarithmes, un aller-retour donne zéro. Une multiplication devient une addition.
:::

:::estompe ref=K14 kp=INFO-105.C3:log montrer=2 titre="Additionner les jours"
**L'idée** : le logarithme transforme les multiplications en additions.
--- etape but="Les prix" ---
Une série de prix.
--- etape but="Le retour" ---
`np.exp` de la somme, moins 1, redonne le rendement total.
--- etape but="Les logarithmes" ---
L'écart entre le logarithme d'un jour et celui de la veille.
:::

:::classer ref=K15 kp=INFO-105.C3:log titre="Simple ou logarithmique ?"
Dans le temps, ou entre actions ?
:::

:::piege ref=K17 kp=INFO-105.C3:log confiance=oui titre="Moins de −100 % ?"
Un nombre qui paraît impossible.
--- apres ---
Un rendement logarithmique peut passer sous −1. On revient toujours au prix avec l'exponentielle.
:::

:::recap refs=P3,K10/1 kp=INFO-105.C3:log titre="La somme des trimestres"
:::

## Ramener à l'année {#S5}

:::predire ref=K18 kp=INFO-105.C3:annee titre="2 % par mois"
Douze mois au même rythme.
--- apres ---
Un rendement s'annualise avec une **puissance**, pas avec une multiplication.
:::

:::carte ref=K20 kp=INFO-105.C3:annee lire=prop-annee titre="Par an, combien ?"
Une puissance, pour n'importe quelle durée.
:::

:::carte ref=K21/1 kp=INFO-105.C3:annee figure=racine titre="Le risque d'une année"
Le risque ne grandit pas aussi vite que le temps.
:::

:::classer ref=K22 kp=INFO-105.C3:annee titre="Trois façons d'arriver à l'année"
Un gain, un risque, un compte.
:::

:::piege ref=K23 kp=INFO-105.C3:annee confiance=oui titre="365 % par an"
Une semaine formidable.
--- apres ---
Annualiser une durée très courte amplifie la chance. On donne plutôt le chiffre et sa durée.
:::

:::recap refs=P4,K19/2 kp=INFO-105.C3:annee titre="D'une période à l'année"
:::

## Comme un quant {#S6}

:::carte ref=K27 kp=INFO-105.C3:annee titre="Le bilan d'une stratégie"
Un rendement et un risque, par an.
:::

:::carte ref=K28 kp=INFO-105.C3:cumul titre="Le calme et l'agité"
Vingt ans plus tard.
:::

:::carte ref=K25 kp=INFO-105.C3:annee titre="252 ou 365 ?"
Le même fichier, deux résultats.
:::

:::carte ref=K24/1 kp=INFO-105.C3:annee titre="Remonter à l'année"
Le total est connu, le rythme ne l'est pas.
:::

:::recap refs=K30/1,K16/1 kp=INFO-105.C3:cumul titre="Aller et revenir"
:::

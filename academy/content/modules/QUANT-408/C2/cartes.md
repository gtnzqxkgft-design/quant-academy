## Le carré qui monte {#S1}

:::mission ref=K01 kp=QUANT-408.C2:regle retour=S6 titre="Un cours immobile, un carré qui monte"
Essaie avec 10, puis 12 ou 8.
--- apres ---
Le hasard enrichit tout ce qui est **creusé vers le haut**. Une option en est l'exemple le plus connu.
:::

:::predire ref=K02 kp=QUANT-408.C2:regle titre="Douze ou huit"
Le carré d'abord, la moyenne ensuite.
--- apres ---
Ce petit supplément est le **terme d'Itô**.
:::

## La formule complète {#S2}

:::estompe ref=K03 kp=QUANT-408.C2:regle montrer=0 titre="Le carré, terme par terme"
**L'idée** : une part de dérive, une part de hasard au carré.
--- etape but="La dérive" ---
Dérivée × dérive du cours.
--- etape but="Le terme d'Itô" ---
Un demi, et un carré.
--- etape but="Le total" ---
Additionne.
:::

:::carte ref=K04 kp=QUANT-408.C2:regle titre="Trois dérivées, un nombre"
Le demi vient de Taylor.
:::

:::piege ref=K05 kp=QUANT-408.C2:regle confiance=oui titre="Avec le temps en plus"
De quoi dépend cette fonction ?
--- apres ---
Suffit-il de dériver en prix ? Non : si le temps apparaît dans la formule, sa dérivée compte aussi.
:::

:::carte ref=K29 kp=QUANT-408.C2:regle titre="Pourquoi un terme en plus ?"
Souviens-toi de la somme des carrés.
:::

:::recap refs=P1,K06/2 kp=QUANT-408.C2:regle titre="Deux carrés"
:::

## Logarithme et puissances {#S3}

:::predire ref=K07 kp=QUANT-408.C2:exemples titre="Une courbe creusée vers le bas"
Imagine le graphe du logarithme.
--- apres ---
$\ln S$ a pour dérive $\mu - \frac{1}{2}\sigma^2$.
:::

:::estompe ref=K08 kp=QUANT-408.C2:exemples montrer=0 titre="Huit pour cent, et pourtant…"
**L'idée** : la moyenne et la trajectoire du milieu se séparent.
--- etape but="Le terme d'Itô" ---
Un carré, puis la moitié.
--- etape but="La dérive du logarithme" ---
Retire.
--- etape but="Ce que cela veut dire" ---
Aucune dérive : pile ou face.
:::

:::classer ref=K10 kp=QUANT-408.C2:exemples titre="Trois courbes"
Vers le haut, vers le bas, ou droite ?
:::

:::carte ref=K12 kp=QUANT-408.C2:exemples titre="Toutes les puissances"
L'exposant 1 ne donne rien.
:::

:::exemple ref=K09/3 kp=QUANT-408.C2:exemples pourquoi_apres=1 titre="Une action très agitée"
Dérive 0,15, volatilité 0,6.
--- etape but="Le carré" ---
$0{,}6^2 = 0{,}36$.
--- etape but="La moitié" ---
$0{,}18$.
--- etape but="La dérive du logarithme" ---
$0{,}15 - 0{,}18 = -0{,}03$ : la trajectoire du milieu descend.
:::

:::recap refs=P2,K11/2 kp=QUANT-408.C2:exemples titre="Un logarithme, un inverse"
:::

## Où finit le cours ? {#S4}

:::predire ref=K13 kp=QUANT-408.C2:loi figure=repartition titre="A, B ou C ?"
La courbe est étirée d'un côté.
--- apres ---
Prix lognormal : la moyenne est **au-dessus** de la médiane.
:::

:::estompe ref=K14 kp=QUANT-408.C2:loi montrer=0 titre="Un mauvais tirage, dans quatre ans"
**L'idée** : tout calculer sur le logarithme, puis revenir au prix.
--- etape but="Le centre" ---
Dérive du logarithme × durée.
--- etape but="La largeur" ---
Racine de la durée.
--- etape but="Le prix" ---
Centre moins largeur, puis exponentielle.
:::

:::manipuler ref=K15 kp=QUANT-408.C2:loi modele=fonction famille=exponentielle u0=100 taux=0.05 x=0 x_min=0 x_max=12 x_pas=1 y_min=80 y_max=190 niveau=150 nom_x="années" nom_y="prix moyen" unite_y=€ sans=formule masquer=antecedent lettre=t titre="La moyenne grossit"
Avance d'année en année.
:::

:::carte ref=K17 kp=QUANT-408.C2:loi titre="Un prix final, une ligne"
Pas besoin de tout le chemin.
:::

:::piege ref=K18 kp=QUANT-408.C2:loi confiance=oui titre="Le tirage zéro"
Combien de tirages sont au-dessus de zéro ?
--- apres ---
Le milieu est-il la moyenne ? Pas quand un côté s'étire bien plus loin que l'autre.
:::

:::recap refs=P3,K16/2 kp=QUANT-408.C2:loi titre="Deux largeurs"
:::

## Moyenne et variance {#S5}

:::predire ref=K19 kp=QUANT-408.C2:moments titre="Dix pour cent, ou cinquante ?"
Quel nombre entre dans la moyenne ?
--- apres ---
$E(S_T) = S_0\,e^{\mu T}$ : la volatilité n'y est **pas**.
:::

:::estompe ref=K20 kp=QUANT-408.C2:moments montrer=0 titre="Du carré à la variance"
**L'idée** : moyenne du carré, moins carré de la moyenne.
--- etape but="La moyenne" ---
Aucune dérive.
--- etape but="Le carré" ---
Il monte, lui.
--- etape but="La variance" ---
La différence.
:::

:::carte ref=K22 kp=QUANT-408.C2:moments titre="Ni hausse, ni baisse"
Cherche la dérive nulle.
:::

:::recap refs=P4,K21/1 kp=QUANT-408.C2:moments titre="Une moyenne, une variance"
:::

## Comme un quant {#S6}

:::carte ref=K24 kp=QUANT-408.C2:regle lire=def-ito titre="Quatre étapes"
Toujours les mêmes.
:::

:::carte ref=K26 kp=QUANT-408.C2:exemples titre="Doubler chaque jour"
Essaie avec deux jours seulement.
:::

:::carte ref=K27 kp=QUANT-408.C2:loi titre="Ce que le vendeur oublie"
Calcule la dérive du logarithme.
:::

:::carte ref=K28 kp=QUANT-408.C2:loi titre="La volatilité qui arrête tout"
Quand les deux termes se valent.
:::

:::piege ref=K25 kp=QUANT-408.C2:exemples confiance=oui titre="Deux monnaies, deux histoires"
Dans quelle monnaie compte chacun ?
--- apres ---
Une moyenne supporte-t-elle qu'on prenne l'inverse ? Non : 1/2 et 2 ont pour moyenne 1,25, pas 1.
:::

:::carte ref=K23 kp=QUANT-408.C2:moments titre="Très longtemps, très agité"
Qui tient la moyenne ?
:::

:::recap refs=K30/1,K30/2 kp=QUANT-408.C2:moments titre="Deux prix moyens"
:::

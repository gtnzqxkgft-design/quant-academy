## Dormir ce mois-ci {#S1}

:::mission ref=K01 kp=FIN-301.C2:sens retour=S6 titre="Dix millions, et une mauvaise nuit"
Tu crois à tes actions. Tu crains seulement le mois qui vient.
--- apres ---
Se couvrir, c'est ajouter une position qui gagne quand la tienne perd. Tout l'art est de choisir le bon sens, puis la bonne dose.
:::

:::predire ref=K02 kp=FIN-301.C2:sens titre="Le plein, dans six mois"
Cette fois, l'entreprise ne possède rien encore. Elle devra acheter.
--- apres ---
Acheter à terme fixe un prix d'achat. Vendre à terme fixe un prix de vente.
:::

## Dans quel sens ? {#S2}

:::classer ref=K03 kp=FIN-301.C2:sens titre="Qui a peur de quoi ?"
Trois métiers, deux peurs.
:::

:::carte ref=K04/1 kp=FIN-301.C2:sens lire=def-couverture figure=compense titre="Deux droites, une ligne plate"
Ce que l'une perd, l'autre le gagne.
:::

:::carte ref=K30/1 kp=FIN-301.C2:sens titre="Le gain du vendeur"
Un contrat porte sur beaucoup de tonnes à la fois.
:::

:::piege ref=K05 kp=FIN-301.C2:sens confiance=oui titre="La couverture qui perd"
Une scène que tous les trésoriers ont vécue.
--- apres ---
Une assurance qui n'a pas servi n'est pas une erreur. On compare toujours le **total** à ce que l'on voulait garantir.
:::

:::recap refs=P1,K04/2 kp=FIN-301.C2:sens titre="Le total, toujours"
:::

## Ce qui passe à travers {#S3}

:::carte ref=K06/1 kp=FIN-301.C2:base lire=def-base titre="La base"
Deux prix pour la même marchandise, le même jour.
:::

:::estompe ref=K07 kp=FIN-301.C2:base montrer=0 titre="La récolte"
**L'idée** : additionner la vente et le futures, puis regarder ce qui reste.
--- etape but="Le futures" ---
$220 - 208 = 12$ € de gain.
--- etape but="Le total" ---
$205 + 12 = 217$ €.
--- etape but="La base finale" ---
$205 - 208 = -3$ €. Et $220 - 3 = 217$.
:::

:::carte ref=K08/1 kp=FIN-301.C2:base lire=prop-prix titre="Le prix que tu connais déjà"
Le prix total ne dépend plus du marché. Seulement de la base.
:::

:::piege ref=K09 kp=FIN-301.C2:base confiance=oui titre="Presque le même produit"
Il n'existe pas de futures pour tout.
--- apres ---
On choisit le futures dont le prix ressemble **le plus** au sien, et une échéance juste après la date dont on a besoin.
:::

:::recap refs=P2,K08/2 kp=FIN-301.C2:base titre="Départ, plus base"
:::

## La bonne dose {#S4}

:::predire ref=K10 kp=FIN-301.C2:ratio titre="Un pour un ?"
Ta marchandise est plus calme que le futures.
--- apres ---
Ce nombre, 0,6, s'appelle le **ratio de couverture**. On le note $h$.
:::

:::manipuler modele=fonction famille=trinome a=25 b=-30 c=16 x=0 x_min=0 x_max=1.2 x_pas=0.1 y_min=0 y_max=18 nom_x="dose h" nom_y="agitation" sans=racines,delta,sommet,formule ref=K11 kp=FIN-301.C2:ratio titre="Le fond de la vallée"
Augmente la dose, petit à petit.
--- apres ---
La vallée ne descend pas jusqu'à zéro : ce qui reste est le risque de base.
:::

:::exemple ref=K12/1 kp=FIN-301.C2:ratio pourquoi_apres=2 titre="Mesurer, puis doser"
Exemple fictif : écart-type de la marchandise 2 €, du futures 5 €, corrélation 0,75.
--- etape but="Comparer les deux mouvements" ---
$2 \div 5 = 0{,}4$ : la marchandise est bien plus calme.
--- etape but="Tenir compte du lien" ---
$h^{*} = 0{,}75 \times 0{,}4 = 0{,}3$.
--- etape but="Lire le résultat" ---
Pour 100 unités, on vend 30 unités de futures.
:::

:::piege ref=K14 kp=FIN-301.C2:ratio confiance=oui titre="Une corrélation parfaite"
Deux prix qui montent et baissent toujours en même temps.
--- apres ---
La corrélation dit s'ils vont **ensemble**. Le rapport des écarts-types dit **de combien**. Il faut les deux.
:::

:::carte ref=K13/1 kp=FIN-301.C2:ratio lire=prop-ratio titre="Est-ce que cela marche ?"
Une couverture se juge avant de la mettre en place.
:::

:::carte ref=K15 kp=FIN-301.C2:ratio figure=nuage-pente titre="Une droite dans un nuage"
On n'a jamais besoin de deviner $h^{*}$ : le passé le dessine.
:::

:::recap refs=P3,K12/2 kp=FIN-301.C2:ratio titre="Corrélation et rapport"
:::

## Compter les contrats {#S5}

:::carte ref=K16/1 kp=FIN-301.C2:contrats lire=met-contrats titre="Par paquets"
Un futures ne se vend pas à la tonne.
:::

:::estompe ref=K17 kp=FIN-301.C2:contrats montrer=0 titre="Le carburant de l'été"
**L'idée** : le ratio, puis le nombre, puis le sens.
--- etape but="La dose" ---
$h^{*} = 0{,}9 \times 4 \div 5 = 0{,}72$.
--- etape but="Le nombre" ---
$0{,}72 \times 90\,000 \div 1\,000 = 64{,}8$.
--- etape but="Le sens" ---
Elle craint la hausse : elle achète 65 contrats.
:::

:::carte ref=K18 kp=FIN-301.C2:contrats titre="Par prudence"
Deux ceintures valent mieux qu'une ?
:::

:::recap refs=P4,K16/2 kp=FIN-301.C2:contrats titre="Dose, quantité, paquets"
:::

## Régler son bêta {#S6}

:::carte ref=K19/1 kp=FIN-301.C2:beta lire=prop-beta titre="Le mois tranquille"
Voici la réponse chiffrée à la question du début.
:::

:::estompe ref=K22 kp=FIN-301.C2:beta montrer=0 titre="Le jour de la chute"
**L'idée** : vérifier, avec un vrai choc, que les deux côtés s'annulent.
--- etape but="Le portefeuille" ---
$1{,}2 \times 10\,\% = 12$ % de perte : 120 000 €.
--- etape but="Les futures" ---
24 contrats, 5 000 € chacun : 120 000 € de gain.
--- etape but="Dans l'autre sens" ---
Les signes changent, le total reste nul.
:::

:::piege ref=K21 kp=FIN-301.C2:beta confiance=oui titre="Un portefeuille sans marché"
Tu as retiré tout le risque du marché.
--- apres ---
Pas de risque de marché, pas de prime de risque. Des fonds entiers vivent ainsi : ils ne gardent que l'effet de leurs **choix**.
:::

:::carte ref=K20/1 kp=FIN-301.C2:beta titre="Baisser le son, sans l'éteindre"
On ne veut pas toujours aller jusqu'à zéro.
:::

:::carte ref=K23 kp=FIN-301.C2:beta titre="Monter le son"
Le bouton tourne dans les deux sens.
:::

:::recap refs=P5,K20/2 kp=FIN-301.C2:beta titre="La différence de bêta"
:::

## Comme un quant {#S7}

:::predire ref=K24 kp=FIN-301.C2:contrats titre="Avoir raison, et manquer d'argent"
Le stock vaut plus cher. Les futures perdent.
--- apres ---
Une couverture se finance. Avant de la mettre en place, on prévoit l'argent d'une très mauvaise semaine.
:::

:::carte ref=K25/1 kp=FIN-301.C2:contrats titre="Le virement de ce soir"
Calcule avant que le téléphone ne sonne.
:::

:::carte ref=K26/1 kp=FIN-301.C2:ratio titre="Avec un tableau de covariances"
C'est ainsi que les données arrivent, en pratique.
:::

:::carte ref=K27/1 kp=FIN-301.C2:ratio titre="Ce qui reste vraiment"
Attention : l'effet est moins fort qu'on ne le croit.
:::

:::carte ref=K29/1 kp=FIN-301.C2:beta titre="Isoler ses choix"
Tes choix étaient-ils bons, ou le marché a-t-il fait le travail ?
:::

:::carte ref=K28 kp=FIN-301.C2:contrats titre="Trois ans, en douze morceaux"
Une couverture longue, faite de contrats courts.
:::

:::recap refs=K27/2,K29/2,K25/2 kp=FIN-301.C2:ratio titre="Trois calculs de gérant"
:::

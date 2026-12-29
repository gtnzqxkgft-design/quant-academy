## Tout dans A, puis tout dans B {#S1}

:::mission ref=K01 kp=PORT-301.C2:sensibilite figure=bascule retour=S6 titre="Un mois, deux avis"
Tu relances le même programme.
--- apres ---
Un optimiseur prend tes estimations pour des vérités. Il mise gros là où elles se trompent le plus.
:::

:::predire ref=K02/1 kp=PORT-301.C2:sensibilite titre="Deux points de plus"
Deux jumeaux, un petit écart.
--- apres ---
Plus deux actifs se ressemblent, plus un petit écart fait basculer les parts.
:::

## Des parts nerveuses {#S2}

:::exemple ref=K03/1 kp=PORT-301.C2:sensibilite pourquoi_apres=2 titre="Avec moins de lien"
Corrélation 0,5, rendements de 8 % et 7 %.
--- etape but="Le haut" ---
$8 - 0{,}5 \times 7 = 4{,}5$.
--- etape but="Le bas" ---
$0{,}5 \times (8 + 7) = 7{,}5$.
--- etape but="La part" ---
$4{,}5 \div 7{,}5 = 60$ %.
:::

:::piege ref=K04 kp=PORT-301.C2:sensibilite confiance=oui titre="Qui fait trembler les parts ?"
Des étrangers, ou des jumeaux ?
--- apres ---
Deux actifs très liés sont presque interchangeables : l'optimiseur en choisit un, et vend l'autre.
:::

:::classer ref=K05 kp=PORT-301.C2:precision titre="Solide ou fragile ?"
Trois nombres que l'optimiseur croit sur parole.
:::

:::recap refs=P1,K10/1 kp=PORT-301.C2:precision titre="Symétrie et erreur type"
:::

## Ce que l'on sait vraiment {#S3}

:::predire ref=K08 kp=PORT-301.C2:precision titre="Vingt fois plus de données"
Mois, ou jours ?
--- apres ---
Pour un **rendement**, il faut de la durée. Pour une **volatilité**, il faut beaucoup de mesures.
:::

:::estompe ref=K06 kp=PORT-301.C2:precision montrer=0 titre="Un quart de siècle"
**L'idée** : entourer la moyenne de deux erreurs types.
--- etape but="L'erreur type" ---
La volatilité, et la racine du temps.
--- etape but="Le bas" ---
Deux erreurs types en dessous.
--- etape but="Le haut" ---
Deux erreurs types au-dessus.
:::

:::carte ref=K09/1 kp=PORT-301.C2:precision lire=prop-erreur titre="Et la volatilité ?"
Cette fois, les jours comptent.
:::

:::piege ref=K12 kp=PORT-301.C2:precision confiance=oui titre="Cent actifs, soixante jours"
Aucun message d'erreur à l'écran.
--- apres ---
Il faut nettement plus de jours que d'actifs, ou bien rétrécir la matrice.
:::

:::recap refs=P2,K07/1,K11/1 kp=PORT-301.C2:precision titre="Années et covariances"
:::

## Rétrécir {#S4}

:::predire ref=K13 kp=PORT-301.C2:retrecir titre="Une paire qui sort du lot"
Une mesure très haute, des voisines plus basses.
--- apres ---
**Rétrécir**, c'est rapprocher une mesure bruitée d'une valeur simple et raisonnable.
:::

:::exemple ref=K14/1 kp=PORT-301.C2:retrecir pourquoi_apres=1 titre="Une moyenne à deux poids"
Mesure 0,7, cible 0,3, $\delta = 0{,}1$.
--- etape but="La cible" ---
$0{,}1 \times 0{,}3 = 0{,}03$.
--- etape but="La mesure" ---
$0{,}9 \times 0{,}7 = 0{,}63$.
--- etape but="La somme" ---
$0{,}03 + 0{,}63 = 0{,}66$.
:::

:::manipuler modele=fonction famille=affine m=-10 p=16 x=0 x_min=0 x_max=1 x_pas=0.1 y_min=0 y_max=20 niveau=12 sans=racines masquer=antecedent nom_x="rétrécissement δ" nom_y="covariance" ref=K16 kp=PORT-301.C2:retrecir titre="De la mesure à la cible"
À gauche, 100 % de la mesure.
:::

:::estompe ref=K15 kp=PORT-301.C2:retrecir montrer=0 titre="Adoucir un lien"
**L'idée** : garder les variances, réduire la covariance.
--- etape but="Le lien mesuré" ---
Une corrélation.
--- etape but="La covariance rétrécie" ---
Un quart de cible, trois quarts de mesure.
--- etape but="Le nouveau lien" ---
Encore une corrélation.
:::

:::piege ref=K17 kp=PORT-301.C2:retrecir confiance=oui titre="Fausser exprès ?"
Ton collègue est choqué.
--- apres ---
Un biais petit et stable vaut mieux qu'un bruit énorme.
:::

:::recap refs=P3,K18/1 kp=PORT-301.C2:retrecir titre="Vers le centre"
:::

## Juger sur des jours nouveaux {#S5}

:::predire ref=K19 kp=PORT-301.C2:hors titre="Huit, puis treize"
L'annonce était belle.
--- apres ---
On juge une méthode sur des données qu'elle n'a **jamais** vues : c'est le contrôle hors échantillon.
:::

:::carte ref=K21 kp=PORT-301.C2:hors lire=def-hors titre="Un test honnête"
Estimer, fixer, mesurer.
:::

:::piege ref=K22 kp=PORT-301.C2:hors confiance=oui titre="Quarante essais"
Tu gardes le meilleur.
--- apres ---
Une période qui a servi à choisir ne peut plus servir à juger.
:::

:::recap refs=P4,K20/1 kp=PORT-301.C2:hors titre="L'annonce et la réalité"
:::

## Comme un quant {#S6}

:::classer ref=K24 kp=PORT-301.C2:sensibilite titre="À chaque mal son remède"
Rendements, matrice, ou règle du client ?
:::

:::carte ref=K25 kp=PORT-301.C2:precision titre="Se passer d'un nombre"
Renoncer peut être une force.
:::

:::carte ref=K29 kp=PORT-301.C2:precision titre="Un an, ou vingt ans ?"
La fenêtre est un choix.
:::

:::carte ref=K26 kp=PORT-301.C2:hors titre="Une belle brochure"
Les dates sont écrites en petit.
:::

:::recap refs=K28/1,K30/1,K27/1 kp=PORT-301.C2:retrecir titre="Références et remèdes"
:::

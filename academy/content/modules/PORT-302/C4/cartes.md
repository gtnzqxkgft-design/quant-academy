## L'argent d'un côté, le risque de l'autre {#S1}

:::mission ref=K01 kp=PORT-302.C4:contribution retour=S6 titre="Neuf dixièmes de calme"
Le fonds se présente comme « prudent ».
--- apres ---
La part de l'argent et la part du **risque** sont deux choses différentes. Un gérant regarde d'abord la seconde.
:::

:::predire ref=K02/1 kp=PORT-302.C4:contribution titre="Parler en euros"
Une ligne, un pourcentage.
--- apres ---
On traduit d'abord chaque ligne en euros de volatilité : on peut alors les comparer.
:::

## Partager le risque {#S2}

:::exemple ref=K03/1 kp=PORT-302.C4:contribution pourquoi_apres=2 titre="Partager cinquante"
Deux lignes indépendantes, de volatilités 30 et 40 k€.
--- etape but="Le total" ---
$\sqrt{900 + 1\,600} = 50$ k€.
--- etape but="La première" ---
$900 \div 50 = 18$ k€.
--- etape but="La seconde" ---
$1\,600 \div 50 = 32$ k€. Et $18 + 32 = 50$.
:::

:::piege ref=K04 kp=PORT-302.C4:contribution figure=parts confiance=oui titre="Un partage sans reste"
La diversification complique-t-elle l'addition ?
--- apres ---
Les volatilités seules ne s'additionnent pas. Les contributions, si : c'est un théorème.
:::

:::estompe ref=K05 kp=PORT-302.C4:contribution montrer=0 titre="Avec une corrélation"
**L'idée** : chaque ligne prend la moitié du terme de corrélation.
--- etape but="Le terme de la ligne" ---
Son carré, plus sa moitié du lien.
--- etape but="La contribution" ---
Ce terme, divisé par la volatilité totale.
--- etape but="La part" ---
La contribution, comparée au total.
:::

:::classer ref=K06 kp=PORT-302.C4:contribution titre="Plus, zéro, moins"
Imagine un jour où le fonds perd.
:::

:::recap refs=P1,K07/1 kp=PORT-302.C4:contribution titre="La part du risque"
:::

## Un euro de plus, une ligne de moins {#S3}

:::predire ref=K08 kp=PORT-302.C4:marginale titre="Même volatilité, autre effet"
Dix mille euros à placer.
--- apres ---
Ce qui compte pour un petit achat : sa volatilité **et** sa corrélation avec le fonds.
:::

:::carte ref=K09/1 kp=PORT-302.C4:marginale lire=def-marginale titre="Cent euros de plus"
Une dérivée, en langage de gérant.
:::

:::manipuler modele=fonction famille=trinome a=1 b=-12 c=100 x=0 x_min=0 x_max=14 x_pas=1 y_min=0 y_max=140 nom_x="taille x (k€)" nom_y="variance totale" sans=racines,delta,sommet,formule ref=K11 kp=PORT-302.C4:marginale titre="Une ligne qui protège"
Augmente la nouvelle ligne, peu à peu.
--- apres ---
Au point le plus bas, la VaR marginale est nulle : un euro de plus n'aide plus. Au-delà, la protection devient elle-même un risque.
:::

:::piege ref=K12 kp=PORT-302.C4:marginale confiance=oui titre="Le même tarif pour tous ?"
Deux euros de risque par tranche.
--- apres ---
Une dérivée décrit un petit pas. Pour un grand pas, on refait le calcul complet.
:::

:::classer ref=K13 kp=PORT-302.C4:marginale titre="Trois questions de gérant"
Un peu, tout, ou le partage.
:::

:::recap refs=P2,K10/1 kp=PORT-302.C4:marginale titre="Avec, moins sans"
:::

## Les facteurs {#S4}

:::predire ref=K14 kp=PORT-302.C4:facteurs titre="Trente entreprises"
Des noms différents, des métiers différents.
--- apres ---
Deux sortes de risque : les **facteurs**, communs à beaucoup d'actions, et le risque **propre** à chacune.
:::

:::exemple ref=K15/1 kp=PORT-302.C4:facteurs pourquoi_apres=1 titre="La part du marché"
Un fonds de bêta 0,9, un marché de volatilité 20 %.
--- etape but="Traduire le bêta" ---
Quand le marché bouge de 1 %, le fonds bouge de 0,9 %.
--- etape but="Multiplier" ---
$0{,}9 \times 20 = 18$ %.
:::

:::estompe ref=K16 kp=PORT-302.C4:facteurs montrer=0 titre="Marché et risque propre"
**L'idée** : deux causes indépendantes, donc deux variances qui s'ajoutent.
--- etape but="Le marché" ---
Le bêta, fois la volatilité du marché.
--- etape but="Le total" ---
La racine de la somme des carrés.
--- etape but="La part" ---
La variance du marché, comparée au total.
:::

:::classer ref=K18 kp=PORT-302.C4:facteurs titre="Qui est touché ?"
Tout le monde, un groupe, ou une seule entreprise.
:::

:::piege ref=K17 kp=PORT-302.C4:facteurs confiance=oui titre="Neutre, donc sans risque ?"
Une phrase de brochure.
--- apres ---
Retirer un facteur ne retire que ce facteur.
:::

:::recap refs=P3,K19/1 kp=PORT-302.C4:facteurs titre="Deux causes, un total"
:::

## Réduire au bon endroit {#S5}

:::carte ref=K20 kp=PORT-302.C4:agir titre="Dix de trop"
Trois lignes de même taille.
:::

:::exemple ref=K21/1 kp=PORT-302.C4:agir pourquoi_apres=1 titre="L'effet d'une petite vente"
Une ligne contribue pour 80 k€. On en vend 5 %.
--- etape but="La part vendue" ---
5 % de sa contribution.
--- etape but="La baisse" ---
$80 \times 0{,}05 = 4$ k€ de VaR en moins, environ.
:::

:::piege ref=K22 kp=PORT-302.C4:agir confiance=oui titre="Faire le ménage"
Une petite ligne qui ne sert à rien ?
--- apres ---
Avant de vendre une ligne, regarde le signe de sa contribution.
:::

:::recap refs=P4,K23/1,K24/1 kp=PORT-302.C4:agir titre="Gain et risque"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=PORT-302.C4:agir titre="Limite dépassée"
Cinq gestes, dans l'ordre.
:::

:::carte ref=K29 kp=PORT-302.C4:facteurs titre="Cinquante lignes"
Bien réparti, vraiment ?
:::

:::carte ref=K26 kp=PORT-302.C4:facteurs titre="Les liens se resserrent"
Des corrélations de temps calme.
:::

:::carte ref=K27/1 kp=PORT-302.C4:contribution titre="La ligne qui retire"
Une corrélation négative.
:::

:::recap refs=K30/1,K28/1 kp=PORT-302.C4:contribution titre="Argent ou risque"
:::

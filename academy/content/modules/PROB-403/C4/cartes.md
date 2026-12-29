## Entre deux mesures {#S1}

:::mission ref=K01 kp=PROB-403.C4:budget retour=S6 titre="Un relevé par jour"
Trois points, et beaucoup de vide entre eux.
--- apres ---
Une simulation avance par petits sauts. Entre deux dates, elle ne voit rien : le découpage du temps crée une erreur, en plus du hasard.
:::

:::predire ref=K02 kp=PROB-403.C4:euler titre="La minute qui vient"
Tu ne connais que la vitesse d'aujourd'hui.
--- apres ---
C'est la méthode d'**Euler** : avancer d'un petit pas comme si rien ne changeait, puis recommencer.
:::

## Un pas, avec du hasard {#S2}

:::predire ref=K03 kp=PROB-403.C4:euler titre="La tendance d'un petit pas"
Un centième d'année, soit deux ou trois jours.
--- apres ---
La tendance avance avec le pas $h$. Le hasard, lui, avance avec $\sqrt{h}$.
:::

:::estompe ref=K04 kp=PROB-403.C4:euler montrer=0 titre="Un pas complet"
**L'idée** : une tendance, plus un choc.
--- etape but="La racine du pas" ---
Quel nombre, multiplié par lui-même ?
--- etape but="Le choc" ---
Quatre facteurs.
--- etape but="Le nouveau cours" ---
Départ, tendance, choc.
:::

:::piege ref=K06 kp=PROB-403.C4:euler confiance=oui titre="Cent fois plus petit"
Prends la racine.
--- apres ---
Pourquoi pas 100 ? Les variances s'additionnent, pas les écarts-types. Cent petits chocs font dix fois un petit choc.
:::

:::carte ref=K07 kp=PROB-403.C4:euler lire=prop-euler titre="Un chemin en quatre lignes"
Chaque pas part du cours obtenu au pas précédent.
:::

:::recap refs=P1,K05/1 kp=PROB-403.C4:euler titre="Deux chocs"
:::

## De combien se trompe-t-on ? {#S3}

:::predire ref=K08 kp=PROB-403.C4:ordre figure=escalier titre="Deux fois plus de pas"
Compare le vrai chemin et les segments.
--- apres ---
Pour un prix moyen, l'erreur d'Euler est proportionnelle au pas.
:::

:::manipuler ref=K09 kp=PROB-403.C4:ordre modele=fonction famille=exponentielle u0=16 taux=-0.5 x=0 x_min=0 x_max=7 x_pas=1 niveau=1 y_min=0 y_max=18 nom_x="crans" nom_y="biais" unite_y=c lettre=t sans=formule masquer=antecedent titre="Affiner, cran par cran"
Avance d'un cran à la fois.
:::

:::estompe ref=K10 kp=PROB-403.C4:ordre montrer=0 titre="Suivre le biais"
**L'idée** : deux fois plus de pas, deux fois moins de biais.
--- etape but="20 pas" ---
Divise une fois.
--- etape but="40 pas" ---
Divise encore.
--- etape but="Le but" ---
Combien de fois plus petit ?
:::

:::classer ref=K11 kp=PROB-403.C4:ordre titre="Quelle erreur compte ?"
Une moyenne, ou un chemin ?
:::

:::piege ref=K13 kp=PROB-403.C4:ordre confiance=oui titre="Combien de pas ?"
Que regarde cette option ?
--- apres ---
Faut-il toujours découper ? Non. Avec une formule exacte et un seul moment qui compte, un pas suffit.
:::

:::recap refs=P2,K12/1 kp=PROB-403.C4:ordre titre="La moyenne, puis le chemin"
:::

## La correction de Milstein {#S4}

:::predire ref=K14 kp=PROB-403.C4:milstein titre="Quel niveau ?"
Le pas n'est pas encore fait.
--- apres ---
Milstein corrige cet oubli : la taille du choc change **pendant** le pas.
:::

:::estompe ref=K15 kp=PROB-403.C4:milstein montrer=0 titre="Calculer la correction"
**L'idée** : un facteur fixe, puis le tirage.
--- etape but="Le facteur" ---
La volatilité est au carré.
--- etape but="Le tirage" ---
Le carré d'abord.
--- etape but="La correction" ---
Un produit.
:::

:::piege ref=K17 kp=PROB-403.C4:milstein confiance=oui titre="Un choc constant"
Que change le niveau du taux ?
--- apres ---
Un schéma plus savant est-il toujours meilleur ? Non. Ici, Euler et Milstein donnent le même chemin.
:::

:::carte ref=K18 kp=PROB-403.C4:milstein titre="Pour un prix moyen"
Rappelle-toi les deux sortes d'erreur.
:::

:::carte ref=K19 kp=PROB-403.C4:milstein lire=prop-milstein titre="Milstein, en Python"
Une ligne de plus qu'Euler.
:::

:::recap refs=P3,K16/1 kp=PROB-403.C4:milstein titre="Deux corrections"
:::

## Où dépenser le calcul ? {#S5}

:::predire ref=K20 kp=PROB-403.C4:budget titre="Mille pas, cent chemins"
Deux erreurs se partagent le résultat.
--- apres ---
Un bon réglage donne des tailles voisines aux deux erreurs.
:::

:::estompe ref=K21 kp=PROB-403.C4:budget montrer=0 titre="Deux fois plus précis"
**L'idée** : réduire les deux erreurs à la fois.
--- etape but="Le biais" ---
Il suit le pas.
--- etape but="Le hasard" ---
Il suit une racine.
--- etape but="Le prix à payer" ---
Pas × trajectoires.
:::

:::exemple ref=K23/1 kp=PROB-403.C4:budget pourquoi_apres=1 titre="Choisir le nombre de pas"
Biais de 0,45 € avec 8 pas. On veut 0,15 €.
--- etape but="Le rapport" ---
$0{,}45 \div 0{,}15 = 3$.
--- etape but="Le nombre de pas" ---
$8 \times 3 = 24$.
--- etape but="Ensuite" ---
On choisit assez de trajectoires pour une erreur standard voisine de 0,15 €.
:::

:::piege ref=K24 kp=PROB-403.C4:budget figure=barriere confiance=oui titre="Une option qui peut mourir"
Suis la courbe entre deux points.
--- apres ---
Des points exacts suffisent-ils ? Pas si le contrat regarde tout le chemin. C'est la fièvre du début.
:::

:::carte ref=K25 kp=PROB-403.C4:ordre titre="Prouver que ça marche"
Un schéma se teste sur un cas connu.
:::

:::recap refs=P4,K22/1 kp=PROB-403.C4:budget titre="Pas et budget"
:::

## Comme un quant {#S6}

:::carte ref=K26/1 kp=PROB-403.C4:ordre titre="Deviner le pas nul"
Le biais fond en ligne droite.
:::

:::carte ref=K27 kp=PROB-403.C4:euler titre="Un cours négatif"
Quelle est la taille du choc, sur un an ?
:::

:::carte ref=K28/1 kp=PROB-403.C4:ordre titre="Les mêmes chocs"
Deux petits pas pour un grand.
:::

:::carte ref=K29 kp=PROB-403.C4:budget titre="Un prix têtu"
Biais, ou hasard ?
:::

:::carte ref=K30/1 kp=PROB-403.C4:budget titre="Chronomètre"
Compte tous les pas de toutes les trajectoires.
:::

:::recap refs=K05/2,K05/3 kp=PROB-403.C4:euler titre="Deux derniers chocs"
:::

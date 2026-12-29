## Une longueur sans fin {#S1}

:::mission ref=K01 kp=PROB-401.C3:quadratique retour=S7 figure=zoom titre="Mesurer une courbe hachée"
Agrandis un morceau : il est aussi agité que le tout.
--- apres ---
La longueur du brownien est infinie, mais la somme des **carrés** de ses mouvements est finie, et connue. Tout le calcul des options repose sur ce fait.
:::

:::predire ref=K02 kp=PROB-401.C3:accroissements titre="Ni mémoire, ni rappel"
Pense à la pièce des deux premiers chapitres.
--- apres ---
C'est la marche au hasard, avec des pas infiniment nombreux et infiniment petits.
:::

## Des accroissements {#S2}

:::carte ref=K03/1 kp=PROB-401.C3:accroissements lire=def-brownien titre="Le temps fait la variance"
Un mouvement entre deux dates suit une loi normale, de moyenne nulle.
:::

:::exemple ref=K04/1 kp=PROB-401.C3:accroissements pourquoi_apres=1 titre="De la durée à l'écart-type"
Entre les temps 10 et 14.
--- etape but="La durée" ---
$14 - 10 = 4$. C'est aussi la variance.
--- etape but="La racine" ---
$\sqrt{4} = 2$.
--- etape but="La lecture" ---
Deux fois sur trois environ, le brownien aura bougé de moins de 2.
:::

:::estompe ref=K05 kp=PROB-401.C3:accroissements montrer=0 titre="Repartir du présent"
**L'idée** : on remet le compteur à zéro, là où l'on est.
--- etape but="La moyenne" ---
$3 + 0 = 3$.
--- etape but="L'écart-type" ---
$\sqrt{13 - 4} = 3$.
--- etape but="La distance" ---
$(9 - 3) \div 3 = 2$.
:::

:::carte ref=K06/1 kp=PROB-401.C3:accroissements titre="Un départ et une taille"
Un cours très simple, construit avec un brownien.
:::

:::manipuler modele=fonction famille=affine m=4 p=0 x=0 x_min=0 x_max=12 x_pas=1 y_min=0 y_max=52 niveau=36 masquer=antecedent sans=formule ref=K30 kp=PROB-401.C3:accroissements nom_x="jour" nom_y="variance" titre="La variance avance droit"
Avance d'un jour à la fois.
--- apres ---
La variance monte en ligne droite, l'écart-type de moins en moins vite.
:::

:::piege ref=K07 kp=PROB-401.C3:accroissements confiance=oui titre="Un même brownien"
Dessine l'axe du temps, et colorie les deux morceaux.
--- apres ---
Des morceaux de temps séparés donnent des mouvements indépendants. Deux **positions**, elles, sont liées.
:::

:::recap refs=P1,K04/2 kp=PROB-401.C3:accroissements titre="Durée et écart-type"
:::

## Deux dates à la fois {#S3}

:::carte ref=K08/1 kp=PROB-401.C3:covariance lire=prop-cov titre="Le chemin partagé"
Les deux positions ont une partie du chemin en commun.
:::

:::estompe ref=K10 kp=PROB-401.C3:covariance montrer=0 titre="Ajouter deux positions"
**L'idée** : deux variances, et le lien compté deux fois.
--- etape but="Les variances" ---
$2 + 5 = 7$.
--- etape but="Le lien" ---
La covariance vaut 2, la date la plus petite.
--- etape but="Le total" ---
$7 + 2 \times 2 = 11$.
:::

:::carte ref=K09/1 kp=PROB-401.C3:covariance titre="Un lien qui se dilue"
Divise la covariance par les deux écarts-types.
:::

:::recap refs=P2,K09/2 kp=PROB-401.C3:covariance titre="Lien entre deux dates"
:::

## Ses martingales {#S4}

:::classer ref=K12 kp=PROB-401.C3:martingales titre="Laquelle reste équitable ?"
Souviens-toi du carré de la marche, au chapitre 1.
:::

:::carte ref=K13/1 kp=PROB-401.C3:martingales lire=prop-mart titre="Le carré, plus tard"
Le carré d'aujourd'hui, et le temps qui reste.
:::

:::carte ref=K14/1 kp=PROB-401.C3:martingales titre="Combien de temps avant la sortie ?"
Le théorème d'arrêt marche encore, avec cette martingale.
:::

:::recap refs=P3,K13/2 kp=PROB-401.C3:martingales titre="Carré et temps"
:::

## Toucher un niveau {#S5}

:::carte ref=K15/1 kp=PROB-401.C3:passage titre="Une distance en écarts-types"
C'est le premier calcul, à chaque fois.
:::

:::estompe ref=K16 kp=PROB-401.C3:passage montrer=0 titre="Toucher six"
**L'idée** : finir au-dessus, puis compter les miroirs.
--- etape but="L'écart-type" ---
$\sqrt{9} = 3$.
--- etape but="Finir au-dessus" ---
$6 \div 3 = 2$ écarts-types : 0,023.
--- etape but="Toucher" ---
$2 \times 0{,}023 = 0{,}046$.
:::

:::carte ref=K17/1 kp=PROB-401.C3:passage lire=prop-max titre="Le plus haut point"
On regarde le maximum atteint, pas la fin.
:::

:::piege ref=K18 kp=PROB-401.C3:passage confiance=oui titre="Un millième, en une seconde"
Compare d'abord 0,001 et l'écart-type.
--- apres ---
Un ordre placé tout près du cours se déclenche presque toujours, dans les deux sens.
:::

:::recap refs=P4,K15/2 kp=PROB-401.C3:passage titre="Passage"
:::

## La somme des carrés {#S6}

:::carte ref=K19/1 kp=PROB-401.C3:quadratique titre="Additionner les tailles"
Voici le calcul de la première page.
:::

:::carte ref=K20 kp=PROB-401.C3:quadratique titre="Additionner les carrés"
Même découpage, autre total.
:::

:::carte ref=K24 kp=PROB-401.C3:quadratique titre="Le programme"
Une boucle, un carré.
:::

:::estompe ref=K23 kp=PROB-401.C3:quadratique montrer=0 titre="Un hasard qui disparaît"
**L'idée** : beaucoup de petits carrés indépendants, et leur total ne tremble plus.
--- etape but="La moyenne" ---
$n \times \frac{1}{n} = 1$.
--- etape but="La variance" ---
$\frac{2}{200} = 0{,}01$.
--- etape but="L'écart-type" ---
$\sqrt{0{,}01} = 0{,}1$.
:::

:::carte ref=K21/1 kp=PROB-401.C3:quadratique lire=prop-qv titre="La variation quadratique"
Le total des carrés ne dépend plus du hasard.
:::

:::predire ref=K22 kp=PROB-401.C3:quadratique titre="Et pour une voiture ?"
Elle aussi bouge un peu à chaque instant.
--- apres ---
Voilà pourquoi le calcul du lycée oublie ces carrés : pour une courbe lisse, ils disparaissent.
:::

:::piege ref=K25 kp=PROB-401.C3:quadratique confiance=oui titre="Une pente quelque part ?"
Continu ne veut pas dire lisse.
--- apres ---
On ne peut pas dériver un brownien. Il faut une autre façon de calculer.
:::

:::carte ref=K26/1 kp=PROB-401.C3:quadratique titre="Une pente qui explose"
Le même calcul, avec des nombres.
:::

:::recap refs=P5,K21/2 kp=PROB-401.C3:quadratique titre="Somme des carrés"
:::

## Comme un quant {#S7}

:::estompe ref=K27 kp=PROB-401.C3:quadratique montrer=0 titre="Le morceau oublié"
**L'idée** : on refait le calcul du lycée, sans jeter les carrés.
--- etape but="La voiture" ---
Des pas de plus en plus fins : 0.
--- etape but="Le brownien" ---
La durée : 5.
--- etape but="Ce qui reste" ---
$9 - 5 = 4$.
:::

:::carte ref=K28/1 kp=PROB-401.C3:quadratique titre="Un cours plus nerveux"
Le cours bouge plus fort que le brownien.
:::

:::carte ref=K11/1 kp=PROB-401.C3:covariance titre="La moyenne de deux cours"
Certaines options se règlent sur une moyenne, pas sur le dernier cours.
:::

:::predire ref=K29 kp=PROB-401.C3:quadratique titre="La question de l'entretien"
Que gagne-t-on à regarder plus souvent ?
--- apres ---
On connaît assez bien la volatilité d'une action. Sa tendance, presque pas : voilà pourquoi les gérants se méfient des prévisions.
:::

:::recap refs=K28/2,K11/2 kp=PROB-401.C3:quadratique titre="Carrés et moyennes"
:::

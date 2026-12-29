## Changer de langue {#S1}

:::mission ref=K01 kp=MATH-204.C5:resoudre retour=S8 titre="La ruse des astronomes"
Une planète à suivre, des centaines de multiplications, une seule plume.
--- apres ---
Traduire, faire le calcul facile, revenir : la même ruse marche sur les équations différentielles. Dans la langue de **Laplace**, dériver devient multiplier.
:::

:::predire ref=K02 kp=MATH-204.C5:transformee titre="Un euro par an, à vie et au-delà"
Fais une estimation avant tout calcul.
--- apres ---
Tu viens de calculer une **transformée de Laplace** : celle de la fonction $1$, avec un taux $s = 0{,}05$.
:::

## Le dictionnaire {#S2}

:::carte ref=K04/1 kp=MATH-204.C5:transformee figure=aire lire=def-transformee titre="Le présent pèse plus lourd"
On multiplie la fonction par $e^{-st}$, puis on prend toute l'aire.
:::

:::classer ref=K03 kp=MATH-204.C5:transformee titre="Trois mots à connaître"
Regroupe les exponentielles avant d'intégrer.
:::

:::manipuler modele=secante f="100/(x-2)" lettre=x a=4 a_min=3 a_max=11 a_pas=0.5 h=1 h_crans=0.5,1 x_min=3 x_max=12 y_min=0 y_max=100 sans=formule,derivee masquer=taux nom_x="taux (%)" nom_y=prix unite_y=€ ref=K05 kp=MATH-204.C5:transformee titre="Le prix d'un revenu qui grandit"
Déplace le point $a$ et lis le prix.
--- apres ---
$\frac{1}{s - g}$ : c'est la formule de **Gordon-Shapiro**, celle des dividendes qui grandissent. Tu la connaissais déjà.
:::

:::piege ref=K07 kp=MATH-204.C5:transformee confiance=oui titre="Quand l'aire est infinie"
La formule $\frac{1}{s - 3}$ donne un nombre pour $s = 1$. Faut-il la croire ?
--- apres ---
Une formule peut répondre alors que la question n'a **pas de sens**. Vérifie d'abord que l'aire est finie.
:::

:::recap refs=P1,K06/1,K27/1 kp=MATH-204.C5:transformee titre="Trois traductions"
:::

## Dériver, c'est multiplier {#S3}

:::carte ref=K08/1 kp=MATH-204.C5:derivee lire=prop-derivee titre="La règle qui fait tout"
Plus de dérivée : une multiplication, et une soustraction.
:::

:::piege ref=K09 kp=MATH-204.C5:derivee confiance=oui titre="Le zéro de droite"
À droite, il n'y a rien. Et pourtant.
--- apres ---
La valeur de départ entre **toute seule** dans l'équation. Plus de constante à chercher à la fin.
:::

:::carte ref=K10/1 kp=MATH-204.C5:derivee titre="Deux fois la même règle"
$y''$ est la dérivée de $y'$. Recommence.
:::

:::recap refs=P2,K29/1,K10/2 titre="Avec le départ"
:::

## Couper, puis revenir {#S4}

:::classer ref=K11 kp=MATH-204.C5:inverse titre="Lire à l'envers"
Tu as la traduction. Retrouve l'original.
:::

:::carte ref=K12/1 kp=MATH-204.C5:inverse lire=prop-cacher titre="Cacher un facteur"
Une fraction compliquée, deux fractions simples.
:::

:::estompe ref=K13 kp=MATH-204.C5:inverse montrer=0 titre="Deux lettres, deux valeurs"
**L'idée** : donner à $s$ la valeur qui annule un facteur.
--- etape but="Trouver A" ---
On cache $s$, on met $s = 0$ : $\frac{6}{2} = 3$.
--- etape but="Trouver B" ---
On cache $s + 2$, on met $s = -2$ : $\frac{4}{-2} = -2$.
--- etape but="Vérifier le départ" ---
$3 - 2 = 1$, et le $s$ du haut a bien $1$ pour coefficient.
:::

:::piege ref=K17 kp=MATH-204.C5:inverse confiance=oui titre="Un produit en bas"
Deux traductions connues, multipliées. C'est tentant.
--- apres ---
Les **sommes** se traduisent terme à terme. Les **produits**, jamais : il faut couper.
:::

:::recap refs=P3,K14/1,K12/2 titre="Lire et couper"
:::

## Du début à la fin {#S5}

:::estompe ref=K15 kp=MATH-204.C5:resoudre montrer=0 titre="Traduire, calculer, revenir"
**L'idée** : trois étapes, toujours dans cet ordre.
--- etape but="Traduire" ---
$sY - 1 + 3Y = \frac{12}{s}$, donc $(s + 3)Y = 1 + \frac{12}{s}$.
--- etape but="Couper : le premier nombre" ---
$Y = \frac{s + 12}{s(s + 3)}$, et en $s = 0$ : $4$.
--- etape but="Couper : le second" ---
En $s = -3$ : $\frac{9}{-3} = -3$. Donc $y = 4 - 3e^{-3t}$.
:::

:::carte ref=K16/1 kp=MATH-204.C5:resoudre titre="À un instant précis"
Une arrivée, un écart, une exponentielle.
:::

:::predire ref=K26 kp=MATH-204.C5:resoudre titre="Quand sortir Laplace ?"
Tu as maintenant deux méthodes. Laquelle, et quand ?
--- apres ---
Une équation simple se résout de tête. Garde Laplace pour ce qui **s'allume**, s'éteint ou frappe.
:::

:::recap refs=P4,K16/2 kp=MATH-204.C5:resoudre titre="Résoudre seul"
:::

## Quand ça oscille {#S6}

:::classer ref=K18 kp=MATH-204.C5:second titre="Le carré en bas"
Regarde le bas, puis le haut.
:::

:::carte ref=K19/1 kp=MATH-204.C5:second titre="Faire apparaître le bon nombre"
Le haut n'est pas tout à fait celui qu'il faudrait.
:::

:::exemple ref=K21/1 kp=MATH-204.C5:second pourquoi_apres=3 titre="Un ressort lâché avec élan"
Exemple : $y'' + 4y = 0$, avec $y(0) = 3$ et $y'(0) = 8$. À toi ensuite.
--- etape but="Traduire" ---
$s^2Y - 3s - 8 + 4Y = 0$, donc $Y = \frac{3s + 8}{s^2 + 4}$.
--- etape but="Séparer le haut" ---
$Y = 3 \times \frac{s}{s^2 + 4} + 4 \times \frac{2}{s^2 + 4}$.
--- etape but="Revenir" ---
$y = 3\cos 2t + 4\sin 2t$.
:::

:::carte ref=K20/1 kp=MATH-204.C5:second titre="Deux facteurs en bas"
Deux racines réelles : on coupe comme avant.
:::

:::recap refs=P5,K19/2,K28/1 titre="Second ordre"
:::

## L'interrupteur {#S7}

:::predire ref=K25 kp=MATH-204.C5:echelon titre="Avant d'allumer"
Une lampe, un mur, un capteur.
--- apres ---
Voilà pourquoi on aime cet outil : il commence à compter **au bon moment**, sans qu'on ait à recoller des morceaux.
:::

:::classer ref=K22 kp=MATH-204.C5:echelon titre="Ouvert ou fermé"
$u$ est une fonction très simple : elle ne connaît que deux nombres.
:::

:::carte ref=K24/1 kp=MATH-204.C5:echelon figure=retard lire=prop-retard titre="La même courbe, plus tard"
Rien de neuf à calculer : seulement une horloge à décaler.
:::

:::carte ref=K23/1 kp=MATH-204.C5:echelon titre="La retraite dans dix ans"
Le premier euro arrive tard. Il vaut donc moins.
:::

:::carte ref=K30/1 kp=MATH-204.C5:echelon titre="Tout d'un coup"
Cette fois, on ne laisse pas allumé : on donne un coup, et c'est fini.
:::

:::recap refs=P6,K24/2 kp=MATH-204.C5:echelon titre="Avant, pendant, après"
:::

## Comme en examen {#S8}

:::carte ref=K29/2 kp=MATH-204.C5:derivee titre="Une valeur, sans résoudre"
On ne te demande pas la fonction. Seulement un point de sa transformée.
:::

:::carte ref=K20/2 kp=MATH-204.C5:second titre="Au repos, mais lancé"
Choisis bien la valeur de $s$.
:::

:::carte ref=K16/3 kp=MATH-204.C5:resoudre titre="Sans aide"
Traduis, coupe, reviens, calcule.
:::

:::carte ref=K23/2 kp=MATH-204.C5:echelon titre="Un loyer différé"
Deux gestes : un prix, puis un retard.
:::

:::recap refs=K21/2,K28/2,K06/2 kp=MATH-204.C5:second titre="Trois calculs d'examen"
:::

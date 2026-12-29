## La machine se trompe {#S1}

:::mission ref=K01 kp=MATH-303.C1:binaire retour=S7 titre="0,1 + 0,2"
La plus simple des additions, posée à une machine.
--- apres ---
Une machine range les nombres dans des cases trop petites. Elle arrondit, presque à chaque calcul.
:::

:::predire ref=K02 kp=MATH-303.C1:binaire figure=dixieme titre="Un dixième sur cette règle"
Les graduations sont des moitiés de moitiés.
--- apres ---
On peut couper en deux aussi longtemps que l'on veut : la marque tombe entre deux graduations, chaque fois.
:::

## Compter avec des moitiés {#S2}

:::carte ref=K03/1 kp=MATH-303.C1:binaire lire=def-binaire titre="Lire en base 2"
Deux chiffres seulement : 0 et 1.
:::

:::classer ref=K04 kp=MATH-303.C1:binaire titre="Fini, ou sans fin ?"
Regarde le dénominateur.
:::

:::estompe ref=K05 kp=MATH-303.C1:binaire montrer=0 titre="Retirer les morceaux"
**L'idée** : prendre un demi si l'on peut, puis un quart, puis un huitième.
--- etape but="Le demi" ---
$0{,}8125 - 0{,}5 = 0{,}3125$.
--- etape but="Le quart" ---
$0{,}3125 - 0{,}25 = 0{,}0625$.
--- etape but="Le seizième" ---
$0{,}0625 = \frac{1}{16}$ : il ne reste rien.
:::

:::carte ref=K06 kp=MATH-303.C1:binaire titre="Cette fois, c'est vrai"
La même question, avec d'autres nombres.
:::

:::recap refs=P1,K03/2 kp=MATH-303.C1:binaire titre="De la base 2 à la base 10"
:::

## Seize chiffres, pas un de plus {#S3}

:::exemple ref=K07/1 kp=MATH-303.C1:flottant pourquoi_apres=1 titre="Garder trois chiffres"
Une petite machine range 0,020468.
--- etape but="Trouver le premier chiffre non nul" ---
C'est le 2, deux rangs après la virgule.
--- etape but="Compter trois chiffres, arrondir" ---
2, 0, 4, puis 6 : on range $0{,}0205$.
:::

:::carte ref=K10 kp=MATH-303.C1:flottant lire=def-flottant figure=regle-flottante titre="Des marches de plus en plus hautes"
Les nombres qu'une toute petite machine sait ranger.
:::

:::carte ref=K09/1 kp=MATH-303.C1:flottant titre="Un géant et un nain"
Un grand nombre, plus un tout petit.
:::

:::piege ref=K08 kp=MATH-303.C1:flottant confiance=oui titre="Plus un"
Même un enfant sait ajouter 1.
--- apres ---
On parle d'**absorption**. Pour additionner une longue liste, on commence donc par les plus petits nombres.
:::

:::carte ref=K12 kp=MATH-303.C1:flottant titre="Égaux, ou proches ?"
Voici le test que tu écriras toute ta vie.
:::

:::recap refs=P2,K07/2,K11/1 kp=MATH-303.C1:flottant titre="Ce que garde la machine"
:::

## La soustraction dangereuse {#S4}

:::predire ref=K13 kp=MATH-303.C1:annulation titre="Deux mesures très proches"
Quatre chiffres chacune, toutes les deux soignées.
--- apres ---
On parle d'**annulation**. Elle ne crée pas l'erreur : elle efface les chiffres justes, et laisse les faux.
:::

:::carte ref=K14/1 kp=MATH-303.C1:annulation lire=def-erreurs titre="Mesurer l'erreur"
Un écart de 2, est-ce beaucoup ? Cela dépend.
:::

:::carte ref=K15 kp=MATH-303.C1:annulation titre="Deux racines justes, une réponse fausse"
Fais le travail de la machine.
:::

:::carte ref=K16 kp=MATH-303.C1:annulation lire=met-reecrire titre="La même chose, autrement"
On multiplie en haut et en bas par la somme des deux racines.
:::

:::estompe ref=K17 kp=MATH-303.C1:annulation montrer=0 titre="Même machine, bonne formule"
**L'idée** : une somme, puis un inverse.
--- etape but="La somme" ---
$31{,}64 + 31{,}62 = 63{,}26$.
--- etape but="L'inverse" ---
$1 \div 63{,}26 \approx 0{,}01581$.
:::

:::piege ref=K18 kp=MATH-303.C1:annulation confiance=oui titre="Zéro ?"
Python n'a affiché aucune erreur.
--- apres ---
On s'en sort avec Taylor : pour un angle minuscule, on calcule directement $\frac{x^2}{2}$.
:::

:::recap refs=P3,K14/2 kp=MATH-303.C1:annulation titre="Erreur relative"
:::

## S'arrêter trop tôt {#S5}

:::carte ref=K23 kp=MATH-303.C1:troncature lire=def-troncature titre="Une autre erreur"
Celle-ci existerait même avec une infinité de chiffres.
:::

:::exemple ref=K20/1 kp=MATH-303.C1:troncature pourquoi_apres=1 titre="Une dérivée, sans limite"
$f(x) = x^2$, en $x = 2$, avec $h = 0{,}4$.
--- etape but="Les deux valeurs" ---
$f(2{,}4) = 5{,}76$ et $f(2) = 4$.
--- etape but="Le quotient" ---
$1{,}76 \div 0{,}4 = 4{,}4$, au lieu de 4.
:::

:::carte ref=K21 kp=MATH-303.C1:troncature titre="Un pas dix fois plus petit"
Suis l'erreur, pas la réponse.
:::

:::carte ref=K22/1 kp=MATH-303.C1:troncature lire=prop-ordre titre="L'ordre d'une méthode"
Dix fois moins de pas ne veut pas dire dix fois moins d'erreur.
:::

:::carte ref=K24 kp=MATH-303.C1:troncature titre="Regarder des deux côtés"
Avant et après, au lieu de seulement après.
:::

:::recap refs=P4,K25/1 kp=MATH-303.C1:troncature titre="Trouver l'ordre"
:::

## Le meilleur pas {#S6}

:::predire ref=K26 kp=MATH-303.C1:pas titre="Un pas minuscule"
Mieux vaut un pas petit. Mais jusqu'où ?
--- apres ---
Un pas trop petit disparaît dans l'arrondi. Il faut un équilibre entre les deux erreurs.
:::

:::manipuler modele=fonction famille=affine m=1 p=0 x=-2 x_min=-16 x_max=0 x_pas=1 y_min=-18 y_max=2 compare=affine compare_m=-1 compare_p=-16 nom_a="troncature" nom_b="arrondi" sans=formule,racines ref=K27 kp=MATH-303.C1:pas nom_x="exposant du pas" nom_y="exposant erreur" titre="Deux erreurs qui se croisent"
Rapetisse le pas, un zéro à la fois.
--- apres ---
C'est le point le plus bas du V formé par les deux lignes, là où la pire des deux erreurs est la plus petite.
:::

:::carte ref=K28/1 kp=MATH-303.C1:pas lire=prop-pas titre="L'arrondi grossit"
On divise une erreur minuscule par un nombre minuscule.
:::

:::classer ref=K30 kp=MATH-303.C1:pas titre="Qui est coupable ?"
Trois pas, trois diagnostics.
:::

:::piege ref=K32 kp=MATH-303.C1:pas confiance=oui titre="Pour gagner en précision"
Il a l'air très sûr de lui.
--- apres ---
Un bon réflexe : essayer trois pas différents, et garder celui autour duquel la réponse bouge le moins.
:::

:::recap refs=P5,K28/2 kp=MATH-303.C1:pas titre="L'exposant de l'arrondi"
:::

## Comme un quant {#S7}

:::carte ref=K34 kp=MATH-303.C1:flottant titre="1 230 centimes"
Regarde dans le coffre des informaticiens.
:::

:::carte ref=K19 kp=MATH-303.C1:annulation titre="La formule qui résiste"
Elle doit tenir jusqu'à $10^{15}$.
:::

:::carte ref=K29 kp=MATH-303.C1:pas titre="Pas minuscule, grosse erreur"
Tout le chapitre, en trois exposants.
:::

:::carte ref=K31 kp=MATH-303.C1:pas titre="Une autre formule, un autre pas"
Refais le raisonnement de l'équilibre.
:::

:::recap refs=K33/1,K11/2 kp=MATH-303.C1:flottant titre="Un million d'additions"
:::

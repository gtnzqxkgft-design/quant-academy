## Un taux tenu par un ressort {#S1}

:::mission ref=K01 kp=MATH-301.C5:retour retour=S6 titre="Un taux tenu par un ressort"
Loin de sa moyenne, il est rappelé. Jusqu'où, et à quelle vitesse ?
--- apres ---
Les taux, les écarts entre deux actions et la température d'un café suivent la même équation. Une seule vitesse suffit à la décrire.
:::

:::predire ref=K02 kp=MATH-301.C5:retour titre="Le ressort le plus tendu"
Même moyenne, même force, deux départs.
--- apres ---
C'est ce que dit l'équation $r' = a(b - r)$ : la vitesse est proportionnelle à l'écart.
:::

## Revenir vers la moyenne {#S2}

:::manipuler modele=fonction famille=exponentielle u0=4 taux=-0.3 x=0 x_min=0 x_max=8 x_pas=1 y_min=0 y_max=4.6 nom_x="années" nom_y="écart, en points" sans=formule ref=K05 kp=MATH-301.C5:retour titre="L'écart qui fond"
Avance d'année en année.
--- apres ---
La baisse est rapide, puis de plus en plus lente. C'est la signature d'un retour vers une moyenne.
:::

:::estompe ref=K03 kp=MATH-301.C5:retour montrer=0 titre="De 6 % vers 2 %"
**L'idée** : la vitesse au départ, l'arrivée, puis un point du trajet.
--- etape but="La vitesse au départ" ---
$0{,}5 \times (2 - 6) = -2$ points par an.
--- etape but="L'arrivée" ---
$r' = 0$ quand $r = 2$.
--- etape but="Après deux ans" ---
$2 + 4e^{-1} \approx 3{,}47$.
:::

:::carte ref=K08 kp=MATH-301.C5:retour lire=prop-retour titre="Pourquoi cette formule ?"
Cinq lignes, et une vieille connaissance : l'exponentielle.
:::

:::classer ref=K06 kp=MATH-301.C5:retour titre="Trois boutons de réglage"
La courbe a changé. Quel bouton a-t-on tourné ?
:::

:::carte ref=K04/1 kp=MATH-301.C5:retour titre="La demi-vie"
Le nombre que retiennent les professionnels.
:::

:::recap refs=P1,K28/1 kp=MATH-301.C5:retour titre="Un écart, une vitesse"
:::

## Deux racines, un destin {#S3}

:::estompe ref=K09 kp=MATH-301.C5:second montrer=0 titre="Deux exponentielles à doser"
**L'idée** : trouver les deux vitesses possibles, puis le bon mélange.
--- etape but="Les racines" ---
$(r - 3)(r + 2) = 0$ : 3 et −2.
--- etape but="Celle qui explose" ---
$e^{3t}$.
--- etape but="Le mélange" ---
$A + B = 5$ et $3A - 2B = 0$ : $(2 \,; 3)$.
:::

:::classer ref=K10 kp=MATH-301.C5:second titre="S'éteindre, osciller, exploser"
Regarde les racines, sans résoudre.
:::

:::piege ref=K11 kp=MATH-301.C5:second confiance=oui titre="Pas de racine, pas de solution ?"
Le discriminant est négatif.
--- apres ---
Les nombres complexes ne ferment pas la porte. Ils disent que la solution tourne.
:::

:::exemple ref=K12/1 kp=MATH-301.C5:second pourquoi_apres=1 titre="Laquelle dure le plus ?"
$y'' + 12y' + 20y = 0$. Que reste-t-il après longtemps ?
--- etape but="Les racines" ---
$(r + 2)(r + 10) = 0$ : −2 et −10.
--- etape but="Comparer en t = 1" ---
$e^{-2} \approx 0{,}135$ et $e^{-10} \approx 0{,}00005$.
--- etape but="Conclure" ---
Il ne reste que le terme en $e^{-2t}$.
:::

:::recap refs=P2,K12/2 kp=MATH-301.C5:second titre="Racines"
:::

## Deux grandeurs qui se tirent {#S4}

:::predire ref=K13 kp=MATH-301.C5:systeme titre="Cinq et un"
Chacun attire l'autre.
--- apres ---
Ensemble, ils semblent compliqués. Leur somme et leur différence, elles, sont simples.
:::

:::estompe ref=K14 kp=MATH-301.C5:systeme montrer=0 titre="Somme et différence"
**L'idée** : remplacer deux équations mêlées par deux équations séparées.
--- etape but="La somme" ---
$u' + v' = 0$ : elle reste à 6.
--- etape but="La différence" ---
$u' - v' = -2u + 2v = -2(u - v)$.
--- etape but="À la fin" ---
Différence nulle, somme 6 : 3 et 3.
:::

:::carte ref=K15 kp=MATH-301.C5:systeme lire=prop-systeme titre="Chaque direction a sa vitesse"
Une matrice, deux directions propres.
:::

:::piege ref=K16 kp=MATH-301.C5:systeme confiance=oui titre="Un petit 0,1"
Une grande valeur négative, une petite positive.
--- apres ---
La stabilité est une affaire de signe, pas de taille.
:::

:::recap refs=P3,K17/1 kp=MATH-301.C5:systeme titre="Démêler"
:::

## La chaleur et les options {#S5}

:::predire ref=K18 kp=MATH-301.C5:chaleur figure=barre-chaude titre="On attend"
Une barre, un pic de chaleur au milieu.
--- apres ---
La vitesse de chaque point dépend de la courbure à cet endroit. C'est l'équation $u_t = u_{xx}$.
:::

:::carte ref=K19 kp=MATH-301.C5:chaleur lire=def-chaleur titre="Vérifier une solution"
Dérive à gauche, dérive à droite, compare.
:::

:::piege ref=K21 kp=MATH-301.C5:chaleur confiance=oui titre="Une drôle de solution"
Ni exponentielle, ni sinus.
--- apres ---
Une équation accepte tout ce qui la vérifie, même ce qui ne lui ressemble pas.
:::

:::carte ref=K22 kp=MATH-301.C5:chaleur titre="Et la finance ?"
La formule la plus célèbre des marchés vient de là.
:::

:::recap refs=P4,K20/1 kp=MATH-301.C5:chaleur titre="Vagues et rides"
:::

## Comme un quant {#S6}

:::carte ref=K23 kp=MATH-301.C5:retour titre="Régler le modèle"
Deux observations, une moyenne, une prévision.
:::

:::carte ref=K24 kp=MATH-301.C5:retour titre="Deux actions qui se suivent"
L'écart est grand. Quand sortir ?
:::

:::carte ref=K25 kp=MATH-301.C5:retour titre="Cinq ans de demi-vie"
Le signal est bon. Et la stratégie ?
:::

:::piege ref=K26 kp=MATH-301.C5:retour confiance=oui titre="« Forcément »"
Un mot dangereux, en finance.
--- apres ---
L'équation décrit un monde où la moyenne ne bouge pas. À toi de vérifier que ce monde existe encore.
:::

:::recap refs=K27/1,K07/1 kp=MATH-301.C5:retour titre="Prévoir, équilibrer"
:::

## Devine mon nombre {#S1}

:::mission ref=K01 kp=MATH-303.C2:dichotomie retour=S7 titre="Entre 1 et 1 000"
Tu connais ce jeu. Combien d'essais, au pire ?
--- apres ---
Une équation se résout comme ce jeu : on coupe en deux, et on regarde de quel côté continuer.
:::

:::predire ref=K02 kp=MATH-303.C2:dichotomie titre="De −2 à 5, sans saut"
Personne ne te donne la formule.
--- apres ---
Un simple changement de signe suffit pour savoir où chercher.
:::

## Couper en deux {#S2}

:::manipuler modele=fonction famille=trinome a=1 b=0 c=-7 x=1 x_min=0 x_max=4 x_pas=0.1 y_min=-8 y_max=9 sans=formule,delta,sommet masquer=racines ref=K35 kp=MATH-303.C2:dichotomie nom_x="x" nom_y="x² − 7" titre="Où le signe change"
Avance dixième par dixième.
--- apres ---
Trente essais, un par un. On peut faire beaucoup mieux.
:::

:::carte ref=K03 kp=MATH-303.C2:dichotomie lire=def-dichotomie titre="Racine de 2, à la main"
La **dichotomie** : tester le milieu, garder la bonne moitié.
:::

:::carte ref=K04 kp=MATH-303.C2:dichotomie titre="Encore un coup"
Il reste deux moitiés. Laquelle garder ?
:::

:::exemple ref=K05/1 kp=MATH-303.C2:dichotomie pourquoi_apres=1 titre="La longueur qui fond"
Un intervalle de longueur 10, coupé deux fois.
--- etape but="Premier coup" ---
Il reste 5.
--- etape but="Second coup" ---
Il reste 2,5, soit $10 \div 2^2$.
:::

:::carte ref=K06/1 kp=MATH-303.C2:dichotomie lire=prop-longueur titre="Trois décimales"
Combien de coups faut-il prévoir ?
:::

:::piege ref=K07 kp=MATH-303.C2:dichotomie confiance=oui titre="Même signe aux deux bouts"
Un programme répond : « aucune solution ».
--- apres ---
Avant de lancer la méthode, on teste plusieurs points de l'intervalle, pas seulement les bouts.
:::

:::recap refs=P1,K05/2 kp=MATH-303.C2:dichotomie titre="Combien reste-t-il ?"
:::

## Dix lignes de Python {#S3}

:::carte ref=K09 kp=MATH-303.C2:programme titre="Lire le test"
La ligne la plus importante du programme.
:::

:::carte ref=K08 kp=MATH-303.C2:programme lire=met-dichotomie titre="La bonne moitié"
Le programme garde deux bouts, `a` et `b`.
:::

:::carte ref=K10 kp=MATH-303.C2:programme titre="Quand s'arrêter ?"
Ici, on ne connaît pas le nombre de tours à l'avance.
:::

:::carte ref=K11 kp=MATH-303.C2:programme titre="La boucle sans fin"
Le programme tourne depuis dix minutes.
:::

:::recap refs=P2,K34/1 kp=MATH-303.C2:programme titre="Prévoir la précision"
:::

## Suivre la tangente {#S4}

:::predire ref=K13 kp=MATH-303.C2:newton figure=newton titre="Le pas suivant"
On connaît la valeur au départ, et la pente.
--- apres ---
Une courbe est difficile. Une droite se résout de tête.
:::

:::exemple ref=K12/1 kp=MATH-303.C2:newton pourquoi_apres=1 titre="Un pas vers racine de 3"
$f(x) = x^2 - 3$, depuis $x = 1$.
--- etape but="Valeur et pente" ---
$f(1) = -2$ et $f'(1) = 2$.
--- etape but="Le pas" ---
$1 - \frac{-2}{2} = 2$.
:::

:::estompe ref=K14 kp=MATH-303.C2:newton montrer=0 titre="Une équation du troisième degré"
**L'idée** : valeur, pente, puis on retire le quotient.
--- etape but="La valeur" ---
$8 - 4 - 5 = -1$.
--- etape but="La pente" ---
$3 \times 4 - 2 = 10$.
--- etape but="Le pas" ---
$2 - \frac{-1}{10} = 2{,}1$.
:::

:::carte ref=K15 kp=MATH-303.C2:newton lire=prop-newton titre="Une seule ligne"
Deux fonctions sont déjà écrites : `f` et sa dérivée `df`.
:::

:::carte ref=K16/1 kp=MATH-303.C2:newton titre="Diviser sans diviser"
Une machine qui ne sait que multiplier.
:::

:::recap refs=P3,K12/2 kp=MATH-303.C2:newton titre="Un pas, deux fois"
:::

## Qui va le plus vite ? {#S5}

:::predire ref=K17 kp=MATH-303.C2:vitesse titre="Compte les décimales"
En gras, le premier chiffre faux.
--- apres ---
On parle de convergence **quadratique**.
:::

:::classer ref=K21 kp=MATH-303.C2:vitesse titre="Trois traces de pas"
Regarde comment l'erreur change d'un pas au suivant.
:::

:::manipuler modele=fonction famille=exponentielle u0=1 taux=1 x=0 x_min=0 x_max=5 x_pas=1 y_min=0 y_max=34 niveau=16 sans=formule masquer=antecedent ref=K19 kp=MATH-303.C2:vitesse nom_x="pas" nom_y="décimales justes" titre="Remplir la machine"
La hauteur donne le nombre de décimales justes.
--- apres ---
Un pas de plus ne servirait à rien : la machine n'a pas la place.
:::

:::carte ref=K20/1 kp=MATH-303.C2:vitesse lire=def-ordre titre="Mesurer l'ordre"
Trois erreurs suffisent.
:::

:::carte ref=K22 kp=MATH-303.C2:vitesse lire=prop-quadratique titre="D'où vient le carré ?"
Souviens-toi de la formule de Taylor.
:::

:::recap refs=P4,K18/2 kp=MATH-303.C2:vitesse titre="L'erreur d'après"
:::

## Quand Newton se perd {#S6}

:::predire ref=K23 kp=MATH-303.C2:pannes figure=plate titre="Près du sommet"
Prolonge la tangente en pensée.
--- apres ---
Une méthode rapide demande un bon départ.
:::

:::carte ref=K24 kp=MATH-303.C2:pannes titre="Deux pas, et puis ?"
Fais tourner la méthode à la main.
:::

:::piege ref=K25/1 kp=MATH-303.C2:pannes confiance=oui titre="La courbe qui effleure l'axe"
Tu connais déjà la solution. La méthode, elle, l'ignore.
--- apres ---
C'est une racine **double** : la pente y devient nulle, elle aussi.
:::

:::carte ref=K27 kp=MATH-303.C2:pannes lire=def-secante titre="Sans dérivée"
La fonction est cachée dans le programme d'un autre.
:::

:::exemple ref=K28/1 kp=MATH-303.C2:pannes pourquoi_apres=1 titre="Un pas de sécante"
$f(0) = -4$ et $f(2) = 4$.
--- etape but="La pente" ---
$\frac{4 - (-4)}{2 - 0} = 4$.
--- etape but="Le pas" ---
$2 - \frac{4}{4} = 1$.
:::

:::carte ref=K26 kp=MATH-303.C2:pannes titre="Rapide et sûr"
Et si l'on prenait le meilleur des deux ?
:::

:::piege ref=K29 kp=MATH-303.C2:pannes confiance=oui titre="Il ne bouge plus"
L'écran affiche le même nombre depuis trois pas.
--- apres ---
Un voyageur arrêté n'est pas forcément arrivé.
:::

:::recap refs=P5,K28/2 kp=MATH-303.C2:pannes titre="Pas à pas"
:::

## Comme un quant {#S7}

:::estompe ref=K30 kp=MATH-303.C2:newton montrer=0 titre="Le taux caché dans un prix"
**L'idée** : essayer un taux, mesurer l'écart, corriger.
--- etape but="Essayer" ---
$100 \div 1{,}05^2 \approx 90{,}70$ €.
--- etape but="Mesurer" ---
$90{,}70 - 90 = 0{,}70$ €.
--- etape but="Corriger" ---
$0{,}05 - \frac{0{,}703}{-172{,}8} \approx 0{,}0541$.
:::

:::carte ref=K31 kp=MATH-303.C2:programme titre="Le même taux, en Python"
Une calculatrice de taux actuariel, en douze lignes.
:::

:::carte ref=K32 kp=MATH-303.C2:programme titre="La volatilité implicite"
Aucune formule ne la donne.
:::

:::carte ref=K33 kp=MATH-303.C2:pannes titre="Un million par minute"
Le marché ouvre dans cinq minutes.
:::

:::recap refs=K06/2,K05/3 kp=MATH-303.C2:dichotomie titre="Prévoir avant de lancer"
:::

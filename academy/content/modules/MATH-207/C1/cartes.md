## Quelle précision acheter ? {#S1}

:::mission ref=K01 kp=MATH-207.C1:delta retour=S6 titre="La machine à découper"
Une petite erreur sur le côté devient une erreur sur l'aire. Reste à savoir laquelle.
--- apres ---
Un autre client voudra une aire à 0,001 m² près. Il existe encore une machine pour lui, plus précise. Pouvoir répondre à **chaque** tolérance par un réglage : c'est cela, être continue en un point.
:::

:::predire ref=K02 kp=MATH-207.C1:delta titre="Le colis de deux kilos"
Cette fois, la sortie est un prix.
--- apres ---
Pour l'aire, chaque tolérance avait sa réponse. Ici, une tolérance de 1 € n'en a aucune : le tarif a un saut en 2.
:::

## Répondre à une tolérance {#S2}

:::carte ref=K03/1 kp=MATH-207.C1:delta titre="Un réglage pour une droite"
On note $\varepsilon$ (epsilon) l'écart accepté en sortie, et $\delta$ (delta) l'écart permis en entrée.
:::

:::predire ref=K05 kp=MATH-207.C1:delta titre="Un jeu à deux"
Le client peut choisir une tolérance aussi petite qu'il veut, mais pas nulle.
--- apres ---
$f$ est **continue en $a$** si, pour chaque $\varepsilon > 0$, il existe un $\delta > 0$ tel que : $x$ à moins de $\delta$ de $a$ donne $f(x)$ à moins de $\varepsilon$ de $f(a)$.
:::

:::exemple ref=K04/3 kp=MATH-207.C1:delta pourquoi_apres=1 titre="Le carré, au point 1"
On veut $x^2$ à moins de 0,3 de 1.
--- etape but="Faire apparaître l'écart" ---
$\lvert x^2 - 1 \rvert = \lvert x - 1 \rvert \times \lvert x + 1 \rvert$.
--- etape but="Borner l'autre facteur" ---
Si $x$ est à moins de 1 de 1, alors $0 < x < 2$, donc $\lvert x + 1 \rvert < 3$.
--- etape but="Choisir" ---
$\delta = 0{,}3 \div 3 = 0{,}1$, bien plus petit que 1.
:::

:::estompe ref=K06 kp=MATH-207.C1:delta montrer=0 titre="Le carré, au point 3"
**L'idée** : $\lvert x^2 - 9 \rvert = \lvert x - 3 \rvert \times \lvert x + 3 \rvert$, et l'on borne le second facteur.
--- etape but="Borner" ---
$x < 4$, donc $x + 3 < 7$.
--- etape but="Diviser" ---
$1{,}4 \div 7 = 0{,}2$.
--- etape but="Vérifier" ---
$3{,}2^2 - 9 = 1{,}24$.
:::

:::piege ref=K07 kp=MATH-207.C1:delta confiance=oui titre="Un réglage plus fin"
Dessine les deux zones autour de $a$.
--- apres ---
On ne cherche pas le meilleur $\delta$, seulement un $\delta$ qui marche. Une majoration un peu large suffit donc.
:::

:::manipuler ref=K08 kp=MATH-207.C1:delta modele=fonction famille=affine m=4 p=1 x=2 x_min=0 x_max=6 x_pas=0.5 y_min=0 y_max=25 niveau=15 nom_x="x" nom_y="f(x)" sans=formule masquer=antecedent titre="Sortir de la bande"
Pars de 2 et avance jusqu'au bord de la bande.
:::

:::carte ref=K09 kp=MATH-207.C1:delta lire=def-continue titre="La preuve entière"
La même méthode, pour un $\varepsilon$ quelconque.
:::

:::recap refs=P1,K03/2 kp=MATH-207.C1:delta titre="Tolérance et réglage"
:::

## Des suites qui testent {#S3}

:::predire ref=K10/1 kp=MATH-207.C1:suites titre="Arriver par la droite"
Une suite s'approche d'un point sans le toucher.
--- apres ---
La suite va au bon endroit, mais pas son image. Une seule suite suffit à montrer un saut.
:::

:::carte ref=K11 kp=MATH-207.C1:suites titre="Dire le contraire"
Reviens au jeu à deux : quand le client gagne-t-il ?
:::

:::carte ref=K12/1 kp=MATH-207.C1:suites titre="La taille du saut"
Cherche les tolérances auxquelles tu ne peux pas répondre.
:::

:::estompe ref=K13 kp=MATH-207.C1:suites montrer=0 titre="Une courbe qui tremble"
**L'idée** : deux chemins vers le même point. On compare leurs arrivées.
--- etape but="Le premier chemin" ---
$\sin(2\pi n) = 0$.
--- etape but="Le deuxième chemin" ---
$\sin\left(2\pi n - \frac{\pi}{2}\right) = -1$.
--- etape but="La conclusion" ---
Une limite ne peut pas valoir à la fois 0 et $-1$.
:::

:::piege ref=K14 kp=MATH-207.C1:suites confiance=oui titre="Une suite qui se passe bien"
Repense à la courbe qui tremble.
--- apres ---
Une suite peut **réfuter** la continuité. Pour la **démontrer**, on part d'une suite quelconque, sans rien supposer d'autre que sa limite.
:::

:::carte ref=K15 kp=MATH-207.C1:suites lire=prop-suites titre="Fabriquer la mauvaise suite"
$f$ est continue en $a$ exactement quand toute suite $x_n \to a$ donne $f(x_n) \to f(a)$. Voici la moitié la moins évidente.
:::

:::recap refs=P2,K12/2 kp=MATH-207.C1:suites titre="Suites et sauts"
:::

## Assembler sans casser {#S4}

:::carte ref=K17/1 kp=MATH-207.C1:operations titre="Partager une tolérance"
Deux fonctions s'ajoutent, et leurs erreurs aussi.
:::

:::estompe ref=K18 kp=MATH-207.C1:operations montrer=0 titre="L'erreur d'un produit"
**L'idée** : ne faire bouger qu'un facteur à la fois.
--- etape but="La taille de f" ---
$2 + 0{,}1 = 2{,}1$.
--- etape but="Le premier morceau" ---
$2{,}1 \times 0{,}2 = 0{,}42$.
--- etape but="Le total" ---
$0{,}42 + 3 \times 0{,}1 = 0{,}72$.
:::

:::carte ref=K22/1 kp=MATH-207.C1:operations titre="Rester loin de zéro"
Avant de diviser par $g(x)$, on veut savoir jusqu'où il peut descendre.
:::

:::piege ref=K21 kp=MATH-207.C1:operations confiance=oui titre="Un quotient trop vite écrit"
Essaie avec $f(x) = 1$ et $g(x) = x$.
--- apres ---
En 0, aucune valeur ne répare $\frac{1}{x}$ : pour $x_n = \frac{1}{n}$, l'image vaut $n$ et n'a pas de limite finie.
:::

:::carte ref=K20/1 kp=MATH-207.C1:operations titre="Deux machines à la suite"
La sortie de la première entre dans la seconde.
:::

:::carte ref=K19 kp=MATH-207.C1:operations lire=prop-composee titre="Enchaîner deux réglages"
Le calcul précédent, pour deux fonctions continues quelconques.
:::

:::recap refs=P3,K20/2 kp=MATH-207.C1:operations titre="Combiner"
:::

## Un seul point qui tient {#S5}

:::predire ref=K24 kp=MATH-207.C1:unpoint titre="Rationnel ou non ?"
Entre deux nombres réels différents, il y a un rationnel et un irrationnel.
--- apres ---
Impossible de tracer cette courbe. Voyons ce qui arrive quand on remplace les valeurs 1 et 0 par deux formules.
:::

:::estompe ref=K25 kp=MATH-207.C1:unpoint montrer=0 titre="Deux formules mélangées"
**L'idée** : comparer deux suites.
--- etape but="Par les rationnels" ---
$2 \times 3 = 6$.
--- etape but="Par les irrationnels" ---
$-3$.
--- etape but="Au point 0" ---
$2\lvert x \rvert < 0{,}5$ dès que $\lvert x \rvert < 0{,}25$.
:::

:::piege ref=K26 kp=MATH-207.C1:unpoint confiance=oui titre="Une preuve en trois lignes"
Teste chaque ligne au point 1.
--- apres ---
Une fonction peut être faite de deux formules continues sans être continue. Tout dépend de la façon dont elles sont mélangées.
:::

:::carte ref=K27 kp=MATH-207.C1:unpoint lire=prop-unpoint titre="Partout sauf en 0"
En 0, $\lvert f(x) \rvert \le \lvert x \rvert$ règle la question. Reste à traiter tous les autres points.
:::

:::carte ref=K28/1 kp=MATH-207.C1:unpoint titre="Choisir l'endroit"
On peut placer le point de continuité où l'on veut.
:::

:::recap refs=P4,K28/2 kp=MATH-207.C1:unpoint titre="Deux formules, un point"
:::

## Comme en entretien {#S6}

:::carte ref=K23 kp=MATH-207.C1:operations titre="Lire un théorème à l'envers"
Cherche un exemple.
:::

:::carte ref=K16/1 kp=MATH-207.C1:suites titre="Une suite de racines"
Quel théorème permet le calcul ?
:::

:::carte ref=K30/1 kp=MATH-207.C1:delta titre="Un réglage près d'un mur"
Regarde des deux côtés du point.
:::

:::carte ref=K29 kp=MATH-207.C1:unpoint titre="Deux points, pas un de plus"
Un exemple, puis la raison.
:::

:::recap refs=K16/2,K04/2 kp=MATH-207.C1:suites titre="Limite et majoration"
:::

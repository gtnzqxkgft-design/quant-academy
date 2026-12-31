## Un polynôme sans fin {#S1}

:::mission ref=K01 kp=MATH-207.C6:rayon retour=S6 titre="Dix termes, ou mille ?"
Une calculatrice inventée ne sait qu'additionner, multiplier et diviser. Pour le logarithme, elle utilise un polynôme très long.
--- apres ---
Hors du rayon, les sommes partielles n'ont pas de limite finie. En $x = 3$, l'erreur finit même par dépasser tout nombre. On change donc le point : $\ln 4 = -\ln(1 - 0{,}75)$, et 0,75 est dans le rayon.
:::

:::predire ref=K02 kp=MATH-207.C6:series titre="Des termes de plus en plus petits"
Regroupe les termes par paquets avant de répondre.
--- apres ---
Des termes qui tendent vers 0 ne suffisent pas. Il faut regarder le total.
:::

## Additionner sans fin {#S2}

:::estompe ref=K03 kp=MATH-207.C6:series montrer=0 titre="S'arrêter, puis aller plus loin"
**L'idée** : une somme infinie est une limite de sommes finies.
--- etape but="Quatre termes" ---
$1 + 0{,}5 + 0{,}25 + 0{,}125 = 1{,}875$.
--- etape but="Ce qui manque" ---
$2 - 1{,}875 = 0{,}125$.
--- etape but="La limite" ---
L'écart $\frac{1}{2^N}$ tend vers 0.
:::

:::exemple ref=K04/3 kp=MATH-207.C6:series pourquoi_apres=1 titre="La série géométrique"
La raison est 0,8.
--- etape but="Multiplier par 1 − q" ---
$S_N \times (1 - 0{,}8) = 1 - 0{,}8^{N+1}$ : tout le reste s'annule.
--- etape but="Passer à la limite" ---
$0{,}8^{N+1}$ tend vers 0.
--- etape but="Conclure" ---
$\frac{1}{0{,}2} = 5$.
:::

:::piege ref=K05 kp=MATH-207.C6:series confiance=oui titre="Une condition, mais laquelle ?"
Essaie ta réponse sur deux suites différentes.
--- apres ---
Si une série converge, ses termes tendent vers 0. L'inverse est faux.
:::

:::carte ref=K06 kp=MATH-207.C6:series lire=prop-terme titre="Prouver la divergence"
On compare deux sommes partielles, l'une deux fois plus longue que l'autre.
:::

:::carte ref=K07/1 kp=MATH-207.C6:series lire=prop-comp titre="Se glisser sous une série connue"
Tu ne connais pas les $u_n$, seulement une borne pour chacun.
:::

:::carte ref=K08 kp=MATH-207.C6:series titre="L'hypothèse qui manque"
Cherche une suite qui respecte l'inégalité, mais pas la conclusion.
:::

:::carte ref=K09 kp=MATH-207.C6:series lire=prop-abs titre="Et avec des signes mélangés ?"
On dit alors que la série converge **absolument**.
:::

:::recap refs=P1,K04/1 kp=MATH-207.C6:series titre="Sommes géométriques"
:::

## Jusqu'où aller ? {#S3}

:::predire ref=K10 kp=MATH-207.C6:rayon titre="Chercher la frontière"
Une **série entière** s'écrit $\sum a_n x^n$. Ici, $a_n = \frac{1}{3^n}$.
--- apres ---
La frontière s'appelle le **rayon de convergence**, noté $R$. Il vaut aussi pour les $x$ négatifs : la série converge si $\lvert x \rvert < R$.
:::

:::manipuler ref=K11 kp=MATH-207.C6:rayon modele=fonction famille=affine m=0.2 p=0 x=0 x_min=0 x_max=10 x_pas=1 y_min=0 y_max=2 niveau=1 nom_x="x" nom_y="limite du quotient" sans=formule masquer=antecedent titre="Le moment où tout bascule"
Avance $x$ d'une unité à la fois.
--- apres ---
Un quotient limite inférieur à 1 donne la convergence. Supérieur à 1, il donne la divergence.
:::

:::carte ref=K12/1 kp=MATH-207.C6:rayon lire=prop-quotient titre="La règle du quotient"
Si $\left\lvert \frac{a_{n+1}}{a_n} \right\rvert$ tend vers $L > 0$, alors $R = \frac{1}{L}$.
:::

:::estompe ref=K13 kp=MATH-207.C6:rayon montrer=0 titre="Une borne qui en donne d'autres"
**L'idée** : comparer $x$ à un point plus éloigné.
--- etape but="Le rapport" ---
$1{,}5 \div 2 = 0{,}75$.
--- etape but="Un terme" ---
$6 \times 0{,}75^2 = 3{,}375$.
--- etape but="La somme" ---
$\frac{6}{1 - 0{,}75} = 24$.
:::

:::carte ref=K14 kp=MATH-207.C6:rayon lire=prop-rayon titre="La même preuve, avec des lettres"
Remplace 2 par $\rho$, et 6 par $M$.
:::

:::piege ref=K15 kp=MATH-207.C6:rayon confiance=oui titre="Exactement au bord"
Compare plusieurs séries de même rayon.
--- apres ---
Le rayon décide pour l'intérieur et pour l'extérieur. Chaque bord s'étudie séparément.
:::

:::carte ref=K16 kp=MATH-207.C6:rayon titre="Un terme à partir du précédent"
$n!$ est le produit des entiers de 1 à $n$.
:::

:::recap refs=P2,K12/2 kp=MATH-207.C6:rayon titre="Rayons"
:::

## Tous les points à la fois {#S4}

:::predire ref=K18 kp=MATH-207.C6:weierstrass titre="Un seul réglage pour tous"
Pense à des $x$ de plus en plus proches de 1.
--- apres ---
La série converge en chaque point, mais pas uniformément sur $[0 ; 1[$. Il faut s'écarter du bord.
:::

:::carte ref=K19/1 kp=MATH-207.C6:weierstrass lire=prop-segment titre="S'écarter du bord"
Sur ce segment, la valeur absolue de $x$ ne dépasse pas une borne fixe.
:::

:::carte ref=K20 kp=MATH-207.C6:weierstrass lire=prop-weierstrass titre="Un majorant pour tout l'intervalle"
Si ces nombres existent, la série converge uniformément sur $I$.
:::

:::piege ref=K21 kp=MATH-207.C6:weierstrass confiance=oui titre="Une preuve trop rapide"
Relis chaque ligne en demandant ce qu'elle utilise.
--- apres ---
Sur $[-\rho ; \rho]$, avec $0 < \rho < 1$, la preuve devient juste : on pose $M_n = \rho^n$.
:::

:::carte ref=K22/1 kp=MATH-207.C6:weierstrass titre="Une série de sinus"
Le critère ne sert pas qu'aux séries entières.
:::

:::recap refs=P3,K19/2 kp=MATH-207.C6:weierstrass titre="Restes et majorants"
:::

## Dériver chaque terme {#S5}

:::predire ref=K24 kp=MATH-207.C6:derivation titre="Une série cachée dans une autre"
Regarde comment passer de $x^3$ à $3x^2$.
--- apres ---
On a dérivé une infinité de termes, un par un. Pour une série entière, ce geste est permis à l'intérieur du rayon.
:::

:::carte ref=K25/1 kp=MATH-207.C6:derivation lire=prop-derive titre="Calculer avec la dérivée"
Le nombre donné est à l'intérieur du rayon 1.
:::

:::estompe ref=K26 kp=MATH-207.C6:derivation montrer=0 titre="Rayon, coefficient, valeur"
**L'idée** : $n a_n x^{n-1}$ remplace $a_n x^n$.
--- etape but="Le rayon" ---
$\frac{1}{0{,}25} = 4$.
--- etape but="Le coefficient" ---
$3 \times 0{,}25^3 = 0{,}046875$.
--- etape but="La valeur" ---
$\frac{4}{(4 - 2)^2} = 1$.
:::

:::carte ref=K27 kp=MATH-207.C6:derivation titre="Pourquoi c'est permis"
La preuve passe par une intégrale.
:::

:::piege ref=K28 kp=MATH-207.C6:derivation confiance=oui titre="Quand la série n'est pas entière"
Chaque terme est majoré par $\frac{1}{n^2}$, donc Weierstrass s'applique à la série de départ.
--- apres ---
La convergence uniforme des fonctions ne dit rien des dérivées. Il faut contrôler la série **dérivée**.
:::

:::recap refs=P4,K25/2 kp=MATH-207.C6:derivation titre="Séries dérivées"
:::

## Comme en entretien {#S6}

:::carte ref=K17/1 kp=MATH-207.C6:rayon titre="Un exposant sur deux"
Un coefficient sur deux est nul : la règle du quotient ne s'applique pas directement.
:::

:::carte ref=K23 kp=MATH-207.C6:weierstrass titre="La continuité, point par point"
On te demande une méthode, pas un calcul.
:::

:::estompe ref=K29 kp=MATH-207.C6:derivation montrer=0 titre="La durée d'une rente"
**L'idée** : deux séries, puis une division.
--- etape but="Le prix" ---
$\frac{0{,}8}{0{,}2} = 4$.
--- etape but="Les dates pondérées" ---
$0{,}8 \times 25 = 20$.
--- etape but="La moyenne" ---
$20 \div 4 = 5$.
:::

:::estompe ref=K30 kp=MATH-207.C6:rayon montrer=0 titre="Retour au logarithme"
**L'idée** : déplacer le point, puis borner l'erreur.
--- etape but="Le point" ---
$1 - \frac{1}{4} = 0{,}75$.
--- etape but="Trois termes" ---
$0{,}75 + 0{,}28125 + 0{,}140625 \approx 1{,}172$.
--- etape but="Le reste" ---
$\frac{1}{4} \times \frac{0{,}75^4}{0{,}25} \approx 0{,}316$.
:::

:::recap refs=K17/2,K07/2 kp=MATH-207.C6:rayon titre="Rayon et comparaison"
:::

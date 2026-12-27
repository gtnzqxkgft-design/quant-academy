## Nombres et priorités opératoires {#S1}

:::mission ref=K01 kp=MATH-101.C1:variations-successives retour=S5 titre="Plus 50 %, puis moins 50 %"
Avant de commencer, une estimation rapide, sans calculatrice. Indique aussi ta confiance. On ne corrige pas tout de suite : tu retrouveras cette question à la fin de la section sur les variations successives.
--- apres ---
Les deux variations ne se compensent pas. La hausse donne $100 \times 1{,}5 = 150$ millions d'euros ; la baisse de $50\,\%$ porte sur ces $150$ millions : $150 \times 0{,}5 = 75$. Des variations successives se combinent en multipliant leurs coefficients, pas en additionnant leurs taux.
:::

:::predire ref=K02 kp=MATH-101.C1:priorites confiance=oui titre="Deux machines, deux résultats"
On tape $2 + 3 \times 4$ sur une calculette de base, qui calcule au fur et à mesure, puis sur une calculatrice scientifique. L'une affiche $20$, l'autre $14$.
--- apres ---
La calculette de base a calculé dans l'ordre de frappe : $(2 + 3) \times 4 = 20$. La convention fait passer la multiplication avant l'addition : $2 + 12 = 14$. Python suit la même convention : `2 + 3 * 4` vaut `14`.
:::

:::carte kp=MATH-101.C1:priorites lire=def-priorites figure=echelle-priorites ref=K03 titre="L'échelle des priorités"
Quand une expression mélange plusieurs opérations, on descend toujours la même échelle : parenthèses, puissances, multiplications et divisions, additions et soustractions. Une barre de fraction compte comme des parenthèses.
:::

:::carte kp=MATH-101.C1:priorites ref=K04 titre="Marche par marche"
Applique l'échelle une marche à la fois, et écris chaque résultat intermédiaire sur ton brouillon.
:::

:::predire ref=K05 kp=MATH-101.C1:priorites confiance=oui titre="Deux opérations de même rang"
Multiplication et division sont sur la même marche de l'échelle. Laquelle fait-on d'abord ici ? Prédis la valeur.
--- apres ---
À un même rang, on calcule de gauche à droite : on divise d'abord, puis on multiplie le résultat. Commencer par la multiplication revient à ajouter des parenthèses qui ne sont pas écrites.
:::

:::piege ref=K06 kp=MATH-101.C1:priorites confiance=oui titre="Au dernier rang"
--- apres ---
Même règle au dernier rang : additions et soustractions se font de gauche à droite. Soustraire puis ajouter n'est pas soustraire la somme : $10 - 4 + 3 = 9$, alors que $10 - (4 + 3) = 3$.
:::

:::carte kp=MATH-101.C1:priorites ref=K07 titre="La barre de fraction"
La barre de fraction agit comme deux paires de parenthèses invisibles, l'une autour du numérateur, l'autre autour du dénominateur. On calcule chacun en entier, puis on divise.
:::

:::serie ref=K08 kp=MATH-101.C1:signes sinon=rappel-signes titre="Les signes, en trois calculs"
Un test rapide sur la règle des signes, vue au collège.
:::

:::carte id=rappel-signes kp=MATH-101.C1:signes ref=K09 titre="Rappel : la règle des signes"
Même signe : produit positif, $(-2) \times (-5) = 10$. Signes contraires : produit négatif, $(-2) \times 5 = -10$. Soustraire un nombre, c'est ajouter son opposé : $5 - (-3) = 5 + 3 = 8$.
:::

:::piege ref=K10 kp=MATH-101.C1:carre-du-negatif confiance=oui titre="Un signe moins devant une puissance"
--- apres ---
La puissance passe avant le signe moins : $-4^2 = -(4^2) = -16$. Pour élever $-4$ au carré, il faut des parenthèses : $(-4)^2 = (-4) \times (-4) = 16$.
:::

:::pont ref=K11 kp=MATH-101.C1:carre-du-negatif domaine=info titre="La même règle en Python"
Un langage de programmation applique lui aussi une échelle de priorités, avec ses propres symboles.
--- apres ---
Python suit la convention des mathématiques : `-2**4` se lit `-(2**4)` et vaut `-16`. Pour élever $-2$ à la puissance $4$, on écrit `(-2)**4`, qui vaut `16`. Dans un autre logiciel, des parenthèses lèvent toute ambiguïté.
:::

:::exemple kp=MATH-101.C1:priorites ref=K12 pourquoi_apres=2 titre="Un calcul complet, résolu"
Calcule $A = 7 - 2 \times (1 - 4)^2 + 18 \div 3 \times 2$. Pour chaque étape, repère la marche de l'échelle.
--- etape but="Parenthèses" ---
$1 - 4 = -3$, donc $A = 7 - 2 \times (-3)^2 + 18 \div 3 \times 2$.
--- etape but="Puissance" ---
$(-3)^2 = (-3) \times (-3) = 9$, donc $A = 7 - 2 \times 9 + 18 \div 3 \times 2$.
--- etape but="Multiplications et divisions" ---
De gauche à droite : $2 \times 9 = 18$, puis $18 \div 3 = 6$ et $6 \times 2 = 12$. Il reste $A = 7 - 18 + 12$.
--- etape but="Additions et soustractions" ---
De gauche à droite : $7 - 18 = -11$, puis $-11 + 12 = 1$. Donc $A = 1$.
:::

:::estompe ref=K13/1 kp=MATH-101.C1:priorites montrer=2 titre="À toi, avec de l'aide"
Même méthode sur $B = 10 - 24 \div (5 - 7)^2 \times 3 + 2$. Les deux premières étapes sont faites ; termine le calcul.
--- etape but="Parenthèses" ---
$5 - 7 = -2$.
--- etape but="Puissance" ---
$(-2)^2 = 4$, donc $B = 10 - 24 \div 4 \times 3 + 2$.
--- etape but="Multiplications et divisions" ---
De gauche à droite : $24 \div 4 = 6$, puis $6 \times 3 = 18$. Il reste $B = 10 - 18 + 2$.
--- etape but="Additions et soustractions" ---
De gauche à droite : $10 - 18 = -8$, puis $-8 + 2 = -6$. Donc $B = -6$.
:::

:::carte ref=K14 kp=MATH-101.C1:priorites titre="À toi, sans aide"
Sans aide cette fois. Avant de calculer, repère les trois pièges : un signe moins devant une puissance, des parenthèses, une multiplication.
:::

:::carte kp=MATH-101.C1:ensembles lire=def-ensembles figure=ensembles-emboites titre="Quatre familles de nombres"
$\mathbb{N}$ : les entiers naturels $0, 1, 2, \dots$ $\mathbb{Z}$ : les entiers relatifs, avec leur signe. $\mathbb{Q}$ : les quotients $\dfrac{a}{b}$ d'entiers, avec $b \neq 0$. $\mathbb{R}$ : tous les nombres de la droite graduée, y compris $\sqrt{2}$ ou $\pi$, qui ne sont pas des quotients d'entiers. Chaque ensemble contient le précédent.
:::

:::classer ref=K15 kp=MATH-101.C1:ensembles titre="Range ces nombres"
Simplifie d'abord ce qui peut l'être : une fraction peut cacher un entier.
:::

:::memo ref=K16 kp=MATH-101.C1:priorites titre="À retenir : l'ordre"
:::

:::memo ref=K17 kp=MATH-101.C1:carre-du-negatif titre="À retenir : le carré et le signe moins"
:::

:::recap refs=K04,K06,K14 titre="Sans regarder"
:::

## Fractions : définition et simplification {#S2}

:::carte kp=MATH-101.C1:quotient lire=def-quotient ref=K18 titre="Une seule définition"
Pour $b \neq 0$, $\dfrac{a}{b}$ est l'unique nombre $x$ tel que $b \times x = a$. Ainsi $\dfrac{3}{4}$ est le nombre qui, multiplié par $4$, donne $3$ : c'est $0{,}75$. Toutes les règles sur les fractions se démontrent à partir de cette définition.
:::

:::predire ref=K19 kp=MATH-101.C1:quotient confiance=oui titre="Et si le dénominateur est nul ?"
Applique la définition avec $b = 0$ : il faudrait un nombre $x$ tel que $0 \times x = 5$.
--- apres ---
$0 \times x = 0$ pour tout nombre $x$ : aucun ne donne $5$. Avec $0$ au numérateur, au contraire, tous les nombres conviendraient, et le quotient ne serait pas unique. Diviser par zéro n'a donc jamais de sens.
:::

:::pont ref=K20 kp=MATH-101.C1:quotient domaine=physique titre="Du Soleil à la Terre"
L'unité astronomique, notée ua, vaut exactement $149\,597\,870\,700$ m : c'est l'unité de longueur des astronomes, proche de la distance moyenne entre la Terre et le Soleil. La vitesse de la lumière dans le vide vaut exactement $299\,792\,458$ m/s. Les deux valeurs sont fixées par définition.
--- apres ---
$t = \dfrac{149\,597\,870\,700}{299\,792\,458} \approx 499$ s, soit environ $8$ min $19$ s. La lumière du Soleil met donc un peu plus de huit minutes à nous parvenir.
:::

:::carte kp=MATH-101.C1:simplification lire=prop-simplification ref=K21 titre="Multiplier en haut et en bas"
On peut multiplier ou diviser le numérateur et le dénominateur par un même nombre non nul sans changer la valeur : $\dfrac{k \times a}{k \times b} = \dfrac{a}{b}$. Par exemple $\dfrac{2}{3} = \dfrac{2 \times 5}{3 \times 5} = \dfrac{10}{15}$.
:::

:::exemple kp=MATH-101.C1:simplification ref=K22 pourquoi_apres=2 titre="Pourquoi cette règle est vraie"
On part de la définition du quotient, et l'unicité fait le reste.
--- etape but="Poser x" ---
Pose $x = \dfrac{a}{b}$. Par définition du quotient, $b \times x = a$.
--- etape but="Multiplier par k" ---
On multiplie les deux membres par $k$ et on regroupe les facteurs : $(k \times b) \times x = k \times a$.
--- etape but="Lire un quotient" ---
$k \times b$ n'est pas nul, car $k \neq 0$ et $b \neq 0$. L'égalité dit donc que $x = \dfrac{k \times a}{k \times b}$.
--- etape but="Conclure" ---
Comme $x = \dfrac{a}{b}$, on a bien $\dfrac{k \times a}{k \times b} = \dfrac{a}{b}$.
:::

:::carte kp=MATH-101.C1:simplification lire=def-irreductible ref=K23 titre="Fraction irréductible"
Le PGCD de deux entiers est leur plus grand diviseur commun. Une fraction est irréductible quand son numérateur et son dénominateur n'ont pas d'autre diviseur commun positif que $1$. Pour y arriver, on divise les deux par leur PGCD.
:::

:::exemple kp=MATH-101.C1:simplification ref=K24 pourquoi_apres=2 titre="Simplifier avec les facteurs premiers, résolu"
Rends irréductible la fraction $\dfrac{252}{360}$.
--- etape but="Décomposer" ---
$252 = 2^2 \times 3^2 \times 7$ et $360 = 2^3 \times 3^2 \times 5$.
--- etape but="Prendre le PGCD" ---
Facteurs communs : $2$ et $3$, chacun avec le plus petit exposant. $\text{PGCD} = 2^2 \times 3^2 = 36$.
--- etape but="Diviser" ---
$\dfrac{252}{360} = \dfrac{36 \times 7}{36 \times 10} = \dfrac{7}{10}$.
--- etape but="Vérifier" ---
$7$ et $10 = 2 \times 5$ n'ont aucun facteur premier commun : $\dfrac{7}{10}$ est irréductible.
:::

:::estompe ref=K25/1 kp=MATH-101.C1:simplification montrer=1 titre="À toi, avec de l'aide"
Même méthode sur $\dfrac{180}{315}$. La décomposition est faite ; trouve le PGCD, puis simplifie.
--- etape but="Décomposer" ---
$180 = 2^2 \times 3^2 \times 5$ et $315 = 3^2 \times 5 \times 7$.
--- etape but="Prendre le PGCD" ---
Facteurs communs : $3$ et $5$, chacun avec le plus petit exposant. $\text{PGCD} = 3^2 \times 5 = 45$.
--- etape but="Diviser" ---
$\dfrac{180}{315} = \dfrac{45 \times 4}{45 \times 7} = \dfrac{4}{7}$.
:::

:::carte ref=K26 kp=MATH-101.C1:simplification titre="À toi, sans aide"
Sans aide : décompose, prends le PGCD, divise, puis vérifie qu'il ne reste aucun facteur premier commun.
:::

:::piege ref=K27 kp=MATH-101.C1:simplification confiance=oui titre="Facteur ou terme ?"
--- apres ---
On ne simplifie que des facteurs, jamais des termes d'une somme. Le numérateur est ici une somme : on la calcule d'abord, puis on simplifie la fraction obtenue.
:::

:::memo ref=K28 kp=MATH-101.C1:simplification titre="À retenir : irréductible"
:::

:::recap refs=K21,K26,K27 titre="Sans regarder"
:::

## Opérations sur les fractions {#S3}

:::predire ref=K29 kp=MATH-101.C1:produit-quotient-fractions confiance=oui titre="Une fraction d'une fraction"
Avant toute règle, prédis : quelle part de la réserve totale a-t-on utilisée ?
--- apres ---
« Les $\dfrac{2}{3}$ de » se traduit par une multiplication : $\dfrac{2}{3} \times \dfrac{3}{4} = \dfrac{6}{12} = \dfrac{1}{2}$. On a utilisé la moitié de la réserve totale.
:::

:::carte kp=MATH-101.C1:produit-quotient-fractions lire=prop-produit-fractions ref=K30 titre="Produit de deux fractions"
Pour $b \neq 0$ et $d \neq 0$ : $\dfrac{a}{b} \times \dfrac{c}{d} = \dfrac{a c}{b d}$. On multiplie les numérateurs entre eux et les dénominateurs entre eux, puis on simplifie.
:::

:::exemple kp=MATH-101.C1:produit-quotient-fractions ref=K31 pourquoi_apres=2 titre="Pourquoi la règle du produit est vraie"
Pose $x = \dfrac{a}{b}$ et $y = \dfrac{c}{d}$. On vérifie que $x y$ satisfait la définition du quotient de $a c$ par $b d$.
--- etape but="Traduire" ---
Par définition du quotient, $b x = a$ et $d y = c$.
--- etape but="Regrouper" ---
$(b d)(x y) = (b x)(d y) = a c$.
--- etape but="Conclure" ---
$b d \neq 0$, donc, par définition du quotient, $x y = \dfrac{a c}{b d}$.
:::

:::pont ref=K32 kp=MATH-101.C1:produit-quotient-fractions domaine=physique titre="Une fusée en fractions"
Les ergols sont le carburant et le comburant qui brûlent dans les moteurs d'une fusée. Les fractions de masse s'enchaînent comme toutes les fractions d'une quantité.
--- apres ---
$\dfrac{5}{6} \times \dfrac{9}{10} = \dfrac{3}{4}$ de la masse au décollage. Il reste $\dfrac{9}{10} - \dfrac{3}{4} = \dfrac{3}{20}$ de cette masse en ergols pour la suite du vol.
:::

:::predire ref=K33 kp=MATH-101.C1:somme-fractions confiance=oui titre="Une moitié plus un quart"
Pense à une tarte : une moitié, puis un quart. Prédis la somme avant de lire la règle.
--- apres ---
On n'additionne directement que des parts de même taille. Une moitié vaut deux quarts : $\dfrac{2}{4} + \dfrac{1}{4} = \dfrac{3}{4}$. Additionner en haut et en bas donnerait $\dfrac{2}{6}$, moins qu'une moitié seule.
:::

:::carte kp=MATH-101.C1:somme-fractions lire=prop-somme-fractions ref=K34 titre="Somme de deux fractions"
On met les deux fractions au même dénominateur, puis on additionne les numérateurs : $\dfrac{a}{b} + \dfrac{c}{d} = \dfrac{a d + b c}{b d}$. Avec un dénominateur déjà commun : $\dfrac{a}{b} + \dfrac{c}{b} = \dfrac{a + c}{b}$.
:::

:::exemple kp=MATH-101.C1:somme-fractions ref=K35 pourquoi_apres=1 titre="Pourquoi la règle de la somme est vraie"
Pose $x = \dfrac{a}{b}$ et $y = \dfrac{c}{d}$, de sorte que $b x = a$ et $d y = c$.
--- etape but="Multiplier par le produit des dénominateurs" ---
$(b d)(x + y) = b d x + b d y$, par distributivité.
--- etape but="Regrouper et remplacer" ---
$b d x + b d y = d (b x) + b (d y) = d a + b c$.
--- etape but="Conclure" ---
$b d \neq 0$, donc $x + y = \dfrac{a d + b c}{b d}$.
:::

:::carte kp=MATH-101.C1:somme-fractions ref=K36 titre="Le plus petit dénominateur commun"
Le produit $b d$ convient toujours, mais il fabrique de grands nombres. Le plus petit multiple commun suffit : pour $6$ et $4$, c'est $12$, d'où $\dfrac{5}{6} + \dfrac{3}{4} = \dfrac{10}{12} + \dfrac{9}{12} = \dfrac{19}{12}$.
:::

:::predire ref=K37 kp=MATH-101.C1:produit-quotient-fractions confiance=oui titre="Diviser par une moitié"
Le résultat sera-t-il plus petit ou plus grand que $3$ ? Prédis avant de calculer.
--- apres ---
Diviser par $\dfrac{1}{2}$, c'est compter combien de moitiés tiennent dans le nombre : deux par unité. Donc $3 \div \dfrac{1}{2} = 3 \times 2 = 6$. Diviser par une fraction revient à multiplier par son inverse.
:::

:::carte kp=MATH-101.C1:produit-quotient-fractions lire=prop-quotient-fractions ref=K38 titre="Diviser par une fraction"
Pour $c \neq 0$ et $d \neq 0$ : $\dfrac{a}{b} \div \dfrac{c}{d} = \dfrac{a}{b} \times \dfrac{d}{c}$. On retourne seulement la fraction par laquelle on divise, puis on multiplie.
:::

:::exemple kp=MATH-101.C1:produit-quotient-fractions ref=K39 pourquoi_apres=1 titre="Enchaîner les opérations, résolu"
Calcule $B = \left(\dfrac{2}{3} - \dfrac{5}{4}\right) \div \dfrac{7}{6} + \dfrac{3}{4}$.
--- etape but="Parenthèses" ---
Dénominateur commun $12$ : $\dfrac{8}{12} - \dfrac{15}{12} = \dfrac{-7}{12}$.
--- etape but="Division" ---
On multiplie par l'inverse : $\dfrac{-7}{12} \times \dfrac{6}{7} = \dfrac{-6}{12} = -\dfrac{1}{2}$.
--- etape but="Addition" ---
$-\dfrac{1}{2} + \dfrac{3}{4} = -\dfrac{2}{4} + \dfrac{3}{4} = \dfrac{1}{4}$. Donc $B = \dfrac{1}{4}$.
:::

:::estompe ref=K40/1 kp=MATH-101.C1:produit-quotient-fractions montrer=1 titre="À toi, avec de l'aide"
Même méthode sur $C = \left(\dfrac{1}{2} + \dfrac{2}{3}\right) \div \dfrac{7}{4} - \dfrac{1}{3}$. Les parenthèses sont faites ; termine.
--- etape but="Parenthèses" ---
Dénominateur commun $6$ : $\dfrac{3}{6} + \dfrac{4}{6} = \dfrac{7}{6}$.
--- etape but="Division" ---
On multiplie par l'inverse : $\dfrac{7}{6} \times \dfrac{4}{7} = \dfrac{4}{6} = \dfrac{2}{3}$.
--- etape but="Soustraction" ---
$\dfrac{2}{3} - \dfrac{1}{3} = \dfrac{1}{3}$. Donc $C = \dfrac{1}{3}$.
:::

:::carte ref=K41 kp=MATH-101.C1:produit-quotient-fractions titre="À toi, sans aide"
Sans aide, et sans parenthèses cette fois : repère d'abord l'opération qui passe en premier.
:::

:::python kp=MATH-101.C1:somme-fractions
```python
# Le module fractions calcule exactement avec des fractions
from fractions import Fraction

print(Fraction(1, 6) + Fraction(1, 3))
```
```sortie
1/2
```
--- apres ---
$\dfrac{1}{6} + \dfrac{2}{6} = \dfrac{3}{6} = \dfrac{1}{2}$ : Python rend le résultat déjà simplifié. C'est un moyen sûr de vérifier un calcul fait à la main.
:::

:::memo ref=K42 kp=MATH-101.C1:produit-quotient-fractions titre="À retenir : diviser par une fraction"
:::

:::memo ref=K43 kp=MATH-101.C1:somme-fractions titre="À retenir : la somme"
:::

:::recap refs=K34,K38,K41 titre="Sans regarder"
:::

## Pourcentages et coefficient multiplicateur {#S4}

:::predire ref=K44 kp=MATH-101.C1:taux-de-variation confiance=oui titre="De 60 à 75 EUR"
Prédis d'abord, sans formule.
--- apres ---
Le prix a augmenté de $15$ EUR. Rapportée au prix de départ, cette hausse vaut $\dfrac{15}{60} = 0{,}25$, soit $25\,\%$. Un taux de variation se rapporte toujours à la valeur de départ.
:::

:::carte kp=MATH-101.C1:taux-de-variation lire=def-pourcentage ref=K45 titre="Pour cent, c'est sur cent"
$p\,\%$ désigne le nombre $\dfrac{p}{100}$. Ainsi $15\,\% = 0{,}15$ et $2{,}5\,\% = 0{,}025$. Prendre $p\,\%$ d'une quantité $Q$, c'est calculer $\dfrac{p}{100} \times Q$.
:::

:::carte kp=MATH-101.C1:taux-de-variation lire=def-taux-variation ref=K46 titre="Taux de variation"
Une grandeur passe de $V_0 > 0$ à $V_1$. La variation absolue $V_1 - V_0$ a une unité, par exemple l'euro. Le taux de variation $t = \dfrac{V_1 - V_0}{V_0}$ n'en a pas ; on l'écrit souvent en pourcentage. Un taux négatif indique une baisse.
:::

:::carte kp=MATH-101.C1:coefficient lire=prop-coefficient ref=K47 titre="Coefficient multiplicateur"
Varier de $t$, c'est multiplier par $c = 1 + t$ : $V_1 = (1 + t) \times V_0$. Une hausse de $p\,\%$ donne $c = 1 + \dfrac{p}{100}$, une baisse de $p\,\%$ donne $c = 1 - \dfrac{p}{100}$. Par exemple, une baisse de $12\,\%$ donne $c = 0{,}88$.
:::

:::exemple kp=MATH-101.C1:coefficient ref=K48 pourquoi_apres=3 titre="D'où vient le coefficient"
On part de la définition du taux de variation et on isole $V_1$.
--- etape but="Définition" ---
$t = \dfrac{V_1 - V_0}{V_0}$, donc $V_0 \times t = V_1 - V_0$.
--- etape but="Isoler la valeur d'arrivée" ---
On ajoute $V_0$ aux deux membres : $V_1 = V_0 + t V_0$.
--- etape but="Mettre en facteur" ---
$V_1 = (1 + t) V_0$, et donc $1 + t = \dfrac{V_1}{V_0}$.
:::

:::exemple kp=MATH-101.C1:coefficient ref=K49 pourquoi_apres=2 titre="Retrouver un cours de départ, résolu"
Exemple fictif. Après une baisse de $20\,\%$, une action cote $76$ EUR. Quel était son cours avant la baisse ?
--- etape but="Coefficient" ---
Une baisse de $20\,\%$ correspond à $c = 1 - 0{,}2 = 0{,}8$.
--- etape but="Diviser" ---
$0{,}8 \times V_0 = 76$, donc $V_0 = \dfrac{76}{0{,}8} = 95$ EUR.
--- etape but="Vérifier" ---
$95 \times 0{,}8 = 76$ : le compte est bon.
:::

:::estompe ref=K50/1 kp=MATH-101.C1:coefficient montrer=1 titre="À toi, avec de l'aide"
Même méthode. Le coefficient est donné ; trouve le prix de départ, puis la baisse en euros.
--- etape but="Coefficient" ---
Une baisse de $15\,\%$ correspond à $c = 1 - 0{,}15 = 0{,}85$.
--- etape but="Diviser" ---
$V_0 = \dfrac{34}{0{,}85} = 40$ EUR. Vérification : $40 \times 0{,}85 = 34$.
--- etape but="Écart" ---
$40 - 34 = 6$ EUR, soit $15\,\%$ de $40$ EUR.
:::

:::carte ref=K51 kp=MATH-101.C1:coefficient titre="À toi, sans aide"
Sans aide, dans l'autre sens : une hausse cette fois. Le pourcentage porte sur le salaire de départ, que tu cherches.
:::

:::piege ref=K52 kp=MATH-101.C1:taux-de-variation confiance=oui titre="Point ou pourcentage ?"
--- apres ---
Si un taux passe de $2\,\%$ à $3\,\%$, il gagne $1$ point de pourcentage, mais sa variation relative vaut $\dfrac{3 - 2}{2} = 50\,\%$. Le point mesure l'écart entre deux taux ; le pourcentage rapporte cet écart au taux de départ.
:::

:::memo ref=K53 kp=MATH-101.C1:coefficient titre="À retenir : la valeur de départ"
:::

:::memo ref=K54 kp=MATH-101.C1:taux-de-variation titre="À retenir : le taux"
:::

:::recap refs=K46,K47,K51 titre="Sans regarder"
:::

## Variations successives et variation réciproque {#S5}

:::predire ref=K55 kp=MATH-101.C1:variations-successives confiance=oui titre="Une hausse, puis une baisse"
Une hausse puis une baisse de même taux : revient-on au point de départ ? Prédis avant de calculer.
--- apres ---
$100 \times 1{,}1 = 110$, puis $110 \times 0{,}9 = 99$. La baisse porte sur $110$ EUR : elle retire $11$ EUR, plus que les $10$ EUR ajoutés par la hausse.
:::

:::carte kp=MATH-101.C1:variations-successives lire=prop-successives figure=variations-successives ref=K56 titre="Les coefficients se multiplient"
Chaque variation multiplie la valeur du moment par son coefficient. Deux taux $t_1$ puis $t_2$ donnent le coefficient global $(1 + t_1)(1 + t_2)$ et le taux global $T = (1 + t_1)(1 + t_2) - 1$. Les taux ne s'additionnent pas.
:::

:::exemple kp=MATH-101.C1:variations-successives ref=K57 pourquoi_apres=3 titre="Pourquoi les taux ne s'additionnent pas"
Note $V_0$, $V_1$ et $V_2$ les valeurs avant, entre et après les deux variations.
--- etape but="Deux multiplications" ---
$V_1 = (1 + t_1) V_0$ et $V_2 = (1 + t_2) V_1$.
--- etape but="Remplacer" ---
$V_2 = (1 + t_1)(1 + t_2) V_0$ : le coefficient global est le produit.
--- etape but="Développer" ---
$T = (1 + t_1)(1 + t_2) - 1 = t_1 + t_2 + t_1 t_2$.
:::

:::exemple kp=MATH-101.C1:variations-successives ref=K58 pourquoi_apres=3 titre="Trois variations, résolu"
Exemple fictif. Le prix d'une matière première monte de $20\,\%$, baisse de $25\,\%$, puis monte de $10\,\%$. Quelle est sa variation globale ?
--- etape but="Coefficients" ---
$1{,}2$, puis $0{,}75$, puis $1{,}1$.
--- etape but="Produit" ---
$1{,}2 \times 0{,}75 \times 1{,}1 = 0{,}99$.
--- etape but="Taux global" ---
$0{,}99 - 1 = -0{,}01$ : une baisse de $1\,\%$, et non une hausse de $20 - 25 + 10 = 5\,\%$.
:::

:::estompe ref=K59/1 kp=MATH-101.C1:variations-successives montrer=1 titre="À toi, avec de l'aide"
Même méthode sur trois mois. Les coefficients sont donnés ; termine.
--- etape but="Coefficients" ---
$1{,}3$, puis $0{,}8$, puis $1{,}05$.
--- etape but="Produit" ---
$1{,}3 \times 0{,}8 \times 1{,}05 = 1{,}092$.
--- etape but="Taux global" ---
$1{,}092 - 1 = 0{,}092$, soit une hausse de $9{,}2\,\%$, et non de $30 - 20 + 5 = 15\,\%$.
:::

:::carte ref=K60 kp=MATH-101.C1:variations-successives titre="À toi, sans aide"
Sans aide, sur trois ans. Garde toutes les décimales jusqu'au résultat final.
:::

:::python kp=MATH-101.C1:variations-successives
```python
# Trois hausses successives de 10 %
coefficient = 1.0
for t in [0.10, 0.10, 0.10]:
    coefficient = coefficient * (1 + t)
print(round(coefficient, 3))
```
```sortie
1.331
```
--- apres ---
Le coefficient global vaut $1{,}1 \times 1{,}1 \times 1{,}1 = 1{,}331$ : trois hausses de $10\,\%$ font une hausse de $33{,}1\,\%$, et non de $30\,\%$. Chaque hausse porte aussi sur les gains des précédentes.
:::

:::predire ref=K61 kp=MATH-101.C1:variation-reciproque confiance=oui titre="Effacer une chute"
Pour revenir au départ, faut-il une hausse de $60\,\%$, plus, ou moins ? Donne ton estimation.
--- apres ---
Il reste $0{,}4$ fois le cours de départ. Il faut $0{,}4 \times c' = 1$, donc $c' = 2{,}5$ : une hausse de $150\,\%$. La hausse porte sur une base plus petite ; elle doit être plus forte que la baisse.
:::

:::carte kp=MATH-101.C1:variation-reciproque lire=prop-reciproque ref=K62 titre="Variation réciproque"
Revenir au départ après un taux $t$, c'est obtenir un coefficient global égal à $1$ : $(1 + t)(1 + t') = 1$. Donc $t' = \dfrac{1}{1 + t} - 1 = \dfrac{-t}{1 + t}$. Après une baisse, la hausse nécessaire est toujours plus grande que la baisse.
:::

:::exemple kp=MATH-101.C1:variation-reciproque ref=K63 pourquoi_apres=3 titre="Effacer une perte, résolu"
Exemple fictif. Un portefeuille perd $25\,\%$. De combien doit-il progresser pour revenir à sa valeur de départ ?
--- etape but="Coefficient de la baisse" ---
$c = 1 - 0{,}25 = 0{,}75$.
--- etape but="Coefficient qui ramène au départ" ---
$0{,}75 \times c' = 1$, donc $c' = \dfrac{1}{0{,}75} = \dfrac{4}{3} \approx 1{,}3333$.
--- etape but="Taux" ---
$t' = \dfrac{4}{3} - 1 = \dfrac{1}{3}$, soit environ $33{,}33\,\%$. Vérification : $0{,}75 \times 1{,}25 = 0{,}9375$, donc $25\,\%$ de hausse ne suffisent pas.
:::

:::carte ref=K64 kp=MATH-101.C1:variation-reciproque titre="Un cas réel : le S&P 500"
Le S&P 500 est un indice de prix qui suit 500 grandes entreprises cotées aux États-Unis. Entre son plus haut de clôture du 9 octobre 2007 et son plus bas de clôture du 9 mars 2009, il a baissé de $56{,}78\,\%$.
--- apres ---
Calculée sur les niveaux de clôture exacts, la hausse nécessaire est de $131{,}35\,\%$ ; l'écart avec $131{,}37\,\%$ vient de l'arrondi de $56{,}78\,\%$. Une perte de plus de la moitié exige plus qu'un doublement pour être effacée. Ces chiffres décrivent le passé ; ils ne disent rien des variations futures.
:::

:::memo ref=K65 kp=MATH-101.C1:variations-successives titre="À retenir : variations successives"
:::

:::memo ref=K66 kp=MATH-101.C1:variation-reciproque titre="À retenir : effacer une baisse"
:::

:::recap refs=K56,K60,K62 titre="Sans regarder"
:::

## Ce qu'il faut retenir {#S6}

:::serie ref=K67 kp=MATH-101.C1:taux-de-variation titre="Quelle méthode ?"
Tout le travail sur les pourcentages, en quatre situations. Le calcul n'est pas demandé.
:::

:::recap refs=K14,K38,K51,K62 titre="Tout le chapitre, sans regarder"
Quatre questions à nouvelles valeurs, une par grande idée du chapitre : priorités, fractions, valeur de départ, variation réciproque.
:::

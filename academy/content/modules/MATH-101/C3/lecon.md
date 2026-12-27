## Expressions littérales {#S1}

:::presentation
Jusqu'ici, tu as calculé avec des nombres. Le calcul littéral calcule avec des lettres qui représentent des nombres quelconques : il permet d'énoncer une règle une fois pour toutes, de la démontrer, puis de l'appliquer à n'importe quelle valeur. Ce chapitre t'apprend deux gestes inverses l'un de l'autre : développer, c'est-à-dire transformer un produit en somme, et factoriser, c'est-à-dire transformer une somme en produit. Il établit aussi trois égalités que tu utiliseras pendant tout le cursus, les identités remarquables. En finance, ces outils expliquent pourquoi deux rendements successifs ne s'additionnent pas et ce que rapportent les « intérêts des intérêts » ; ils préparent aussi les équations du chapitre 4, comme le calcul d'un seuil de rentabilité.
:::

:::objectifs
- Reconnaître si une expression est une somme ou un produit, la réduire et calculer sa valeur pour une valeur donnée de la lettre.
- Développer un produit grâce à la distributivité, sans erreur de signe.
- Démontrer les trois identités remarquables et les utiliser dans les deux sens.
- Factoriser une expression par un facteur commun ou par une identité remarquable, puis contrôler le résultat en redéveloppant.
- Traduire une situation financière simple (rendements successifs, intérêts composés, marge unitaire) en calcul littéral.
:::

Une lettre placée dans un calcul désigne un nombre réel que l'on ne fixe pas : on l'appelle une variable. Écrire $x \times x$ plutôt que $3 \times 3$ ou $7 \times 7$, c'est parler de tous les nombres à la fois. Quelques conventions d'écriture, que tu dois lire sans hésiter :

- le signe $\times$ entre un nombre et une lettre, ou entre deux lettres, est sous-entendu : $3x$ signifie $3 \times x$, et $xy$ signifie $x \times y$ ;
- on écrit le nombre avant la lettre : $3x$ plutôt que $x \times 3$ ;
- $1x$ s'écrit $x$ et $-1x$ s'écrit $-x$ ;
- $x^2$ désigne $x \times x$ et $x^3$ désigne $x \times x \times x$, comme au chapitre 2.

:::definition id=def-expression titre="Expression littérale et valeur d'une expression"
Une expression littérale est une écriture qui combine des nombres et des lettres avec les opérations $+$, $-$, $\times$, $\div$ et les puissances, par exemple $A = 2x^2 - 3x + 1$. Chaque lettre représente un nombre réel quelconque.

Calculer la valeur de l'expression pour une valeur donnée de la lettre, c'est remplacer chaque occurrence de la lettre par ce nombre, placé entre parenthèses, puis calculer en respectant les priorités opératoires du chapitre 1.
:::

Par exemple, pour $x = -2$ : $A = 2 \times (-2)^2 - 3 \times (-2) + 1 = 2 \times 4 + 6 + 1 = 15$. Les parenthèses autour de $-2$ ne sont pas décoratives : elles indiquent que le carré porte sur $-2$ tout entier.

:::attention
$-x^2$ et $(-x)^2$ ne sont pas le même nombre. Pour $x = 3$ : $-x^2 = -(3^2) = -9$, car la puissance passe avant le signe moins, alors que $(-x)^2 = (-3)^2 = 9$. Quand tu remplaces une lettre par un nombre négatif, mets toujours ce nombre entre parenthèses.
:::

Avant de transformer une expression, il faut savoir lire sa structure. La question à se poser est toujours la même : quelle est la dernière opération que l'on effectuerait pour la calculer ?

:::definition id=def-somme-produit titre="Somme, produit, termes et facteurs"
On considère la dernière opération à effectuer pour calculer une expression, en respectant les priorités opératoires.

- Si c'est une addition ou une soustraction, l'expression est une somme ; les morceaux additionnés, chacun avec le signe qui le précède, sont ses termes. Ainsi $2x^2 - 3x + 1$ est une somme de trois termes : $2x^2$, $-3x$ et $1$.
- Si c'est une multiplication, l'expression est un produit ; les morceaux multipliés sont ses facteurs. Ainsi $3(x + 2)$ est un produit de deux facteurs : $3$ et $x + 2$.
:::

L'expression $(x + 1)(x - 4) + 3$ est une somme, même si elle contient un produit : pour la calculer, on effectue le produit, puis on ajoute $3$, et cette addition est la dernière opération. Cette distinction n'est pas un détail de vocabulaire. Au chapitre 1, tu as vu qu'on ne simplifie une fraction que par des facteurs ; au chapitre 4, tu verras qu'un produit est nul si et seulement si l'un de ses facteurs est nul, règle qui ne dit rien d'une somme.

Toutes les transformations de ce chapitre reposent sur quelques règles de départ, que tu utilises depuis le collège sans les nommer.

:::definition id=def-regles-calcul titre="Les règles de départ du calcul sur les réels"
Pour tous réels $a$, $b$ et $c$ :

- commutativité : $a + b = b + a$ et $ab = ba$ ;
- associativité : $(a + b) + c = a + (b + c)$ et $(ab)c = a(bc)$ ;
- distributivité de la multiplication sur l'addition : $a(b + c) = ab + ac$ ;
- éléments neutres : $a + 0 = a$ et $1 \times a = a$ ;
- opposé : chaque réel $a$ a un opposé, noté $-a$, tel que $a + (-a) = 0$ ; soustraire $b$, c'est ajouter son opposé : $a - b = a + (-b)$.

On admet ces règles : ce sont les axiomes, c'est-à-dire les règles de départ, du calcul sur les nombres réels. Toutes les règles de calcul de ce chapitre, y compris la règle des signes, s'en déduisent par des démonstrations. Les règles sur l'ordre, comme « le produit de deux nombres positifs est positif », sont admises de la même façon ; tu les étudieras au chapitre 5.
:::

Réduire une expression, c'est l'écrire avec le moins de termes possible. On ne peut regrouper que des termes de même nature.

:::definition id=def-reduire titre="Termes semblables et expression réduite"
Deux termes sont semblables quand ils ont la même partie littérale, c'est-à-dire les mêmes lettres avec les mêmes exposants : $5x^2$ et $-2x^2$ sont semblables, $5x^2$ et $5x$ ne le sont pas.

Réduire une somme, c'est regrouper ses termes semblables en un seul grâce à la distributivité lue de droite à gauche : $5x^2 - 2x^2 = (5 - 2)x^2 = 3x^2$. Une expression est réduite quand elle ne contient plus deux termes semblables ; on range alors ses termes par puissances décroissantes de la lettre, par exemple $3x^2 + 2x - 2$.
:::

:::attention
$3x + 2x = 5x$ mais $3x \times 2x = 6x^2$ ; de même $x + x = 2x$ mais $x \times x = x^2$. Et $2x + 3$ ne se réduit pas : $2x$ et $3$ ne sont pas semblables, donc $2x + 3$ n'est pas égal à $5x$ (pour $x = 0$, le premier vaut $3$ et le second $0$).
:::

:::exemple titre="Réduire, puis calculer une valeur"
Réduis $B = 4x^2 - 3x + 7 - x^2 + 5x - 9$, puis calcule $B$ pour $x = -3$. Donne un entier.

--- solution ---

1. Termes en $x^2$ : $4x^2 - x^2 = (4 - 1)x^2 = 3x^2$.
2. Termes en $x$ : $-3x + 5x = (-3 + 5)x = 2x$.
3. Constantes : $7 - 9 = -2$.

Donc $B = 3x^2 + 2x - 2$.

Pour $x = -3$ : $B = 3 \times (-3)^2 + 2 \times (-3) - 2 = 3 \times 9 - 6 - 2 = 27 - 8 = 19$.

Contrôle sur l'expression de départ : $4 \times 9 + 9 + 7 - 9 - 15 - 9 = 19$. Les deux calculs donnent la même valeur, ce qui est attendu puisque réduire ne change pas la valeur d'une expression.
:::

:::point id=P1 type=nombre reponse="21"
Calcule $2x^2 - 5x + 3$ pour $x = -2$. Donne un entier.
:::

:::point id=P2 type=nombre reponse="-4"
Réduis $5x^2 - 3x + 4 - 3x^2 - x - 3$. Quel est le coefficient de $x$ dans l'expression réduite ? Donne un entier, avec son signe.
:::

## Développer : la distributivité {#S2}

Développer un produit, c'est l'écrire sous la forme d'une somme. L'outil de base est la distributivité, $k(a + b) = ka + kb$, lue de gauche à droite : le facteur $k$ multiplie chacun des termes de la parenthèse. Avant de l'utiliser avec des signes moins, il faut savoir ce que valent $(-1) \times a$ ou $(-a) \times (-b)$. La règle « moins par moins donne plus » n'est pas une convention : c'est une conséquence des règles de départ, et voici pourquoi.

:::propriete id=prop-signes titre="Règle des signes et parenthèses précédées d'un signe moins"
Pour tous réels $a$, $b$ et $c$ :

1. $0 \times a = 0$ ;
2. $(-1) \times a = -a$ ;
3. $(-a) \times b = -(ab)$ et $(-a) \times (-b) = ab$ ;
4. $-(b + c) = -b - c$, donc $a - (b + c) = a - b - c$ et $a - (b - c) = a - b + c$.
:::

:::demonstration de=prop-signes
**Idée.** Pour montrer qu'un nombre $y$ est l'opposé de $a$, il suffit de vérifier que $a + y = 0$. En effet, l'opposé est unique : si $a + y = 0$, on ajoute $-a$ aux deux membres et, grâce à la commutativité et à l'associativité, on obtient $y = -a$. On fabrique donc chaque égalité à partir de la distributivité, puis on vérifie cette condition.

1. Comme $0 + 0 = 0$, la distributivité donne $0 \times a = (0 + 0) \times a = 0 \times a + 0 \times a$. On ajoute l'opposé de $0 \times a$ aux deux membres : il reste $0 = 0 \times a$.
2. On calcule $a + (-1) \times a = 1 \times a + (-1) \times a = (1 + (-1)) \times a = 0 \times a = 0$, d'après le point 1. Le nombre $(-1) \times a$ ajouté à $a$ donne $0$ : c'est l'opposé de $a$, donc $(-1) \times a = -a$.
3. Par le point 2 et l'associativité, $(-a) \times b = ((-1) \times a) \times b = (-1) \times (ab) = -(ab)$. Ensuite, $1 + (-1) = 0$ montre que $1$ est l'opposé de $-1$, et le point 2 appliqué au nombre $-1$ donne $(-1) \times (-1) = -(-1) = 1$. Donc $(-a) \times (-b) = (-1) \times a \times (-1) \times b = (-1) \times (-1) \times ab = 1 \times ab = ab$, en regroupant les facteurs grâce à la commutativité et à l'associativité.
4. Par le point 2 et la distributivité, $-(b + c) = (-1) \times (b + c) = (-1) \times b + (-1) \times c = -b + (-c) = -b - c$. Puis $a - (b + c) = a + (-(b + c)) = a - b - c$. Enfin, $b - c = b + (-c)$ et l'opposé de $-c$ est $c$, donc $a - (b - c) = a - b - (-c) = a - b + c$.
:::

En pratique, le point 4 se retient ainsi : un signe moins placé devant une parenthèse change le signe de tous les termes qu'elle contient. Passons maintenant au produit de deux sommes.

:::propriete id=prop-double-distributivite titre="Double distributivité"
Pour tous réels $a$, $b$, $c$ et $d$ :
$$(a + b)(c + d) = ac + ad + bc + bd.$$
Chaque terme du premier facteur multiplie chaque terme du second : on obtient $2 \times 2 = 4$ produits.
:::

:::demonstration de=prop-double-distributivite
**Idée.** On ne connaît que la distributivité simple, où un seul nombre multiplie une somme. On se ramène donc à elle en traitant $a + b$ comme un seul nombre.

1. Pose $k = a + b$. La distributivité donne $(a + b)(c + d) = k(c + d) = kc + kd$.
2. Par commutativité, puis distributivité, puis commutativité : $kc = (a + b)c = c(a + b) = ca + cb = ac + bc$.
3. De la même façon, $kd = (a + b)d = ad + bd$.
4. En remplaçant : $(a + b)(c + d) = ac + bc + ad + bd$, et la commutativité de l'addition permet de ranger les termes dans l'ordre $ac + ad + bc + bd$.
:::

Avec des signes moins, on applique la même règle en gardant le signe de chaque terme : par exemple $(a - b)(c + d) = (a + (-b))(c + d) = ac + ad - bc - bd$.

:::methode titre="Développer et réduire sans erreur de signe"
1. Repère le signe placé devant chaque produit à développer.
2. Développe chaque produit en écrivant tous les produits « chaque terme par chaque terme », signes compris.
3. Si un produit est précédé d'un signe moins, écris d'abord son développement entre parenthèses, puis change le signe de chacun de ses termes.
4. Réduis : regroupe les termes semblables.
5. Contrôle : remplace la lettre par une valeur simple, par exemple $x = 1$ ou $x = 0$, dans l'expression de départ et dans ton résultat. Les deux valeurs doivent être égales ; si elles diffèrent, il y a une erreur.
:::

Attention à la portée du contrôle de l'étape 5 : une valeur qui donne deux résultats différents prouve qu'il y a une erreur, mais une valeur qui donne deux résultats égaux ne prouve pas que le calcul est juste. C'est un filet de sécurité, pas une démonstration.

:::exemple titre="Développer une différence de deux produits"
Développe et réduis $C = (2x - 3)(x + 4) - (x - 5)(3x + 1)$.

--- solution ---

1. Premier produit : $(2x - 3)(x + 4) = 2x \times x + 2x \times 4 - 3 \times x - 3 \times 4 = 2x^2 + 8x - 3x - 12 = 2x^2 + 5x - 12$.
2. Second produit : $(x - 5)(3x + 1) = x \times 3x + x \times 1 - 5 \times 3x - 5 \times 1 = 3x^2 + x - 15x - 5 = 3x^2 - 14x - 5$.
3. Le second produit est précédé d'un signe moins : on garde son développement entre parenthèses, puis on change le signe de chaque terme. $C = (2x^2 + 5x - 12) - (3x^2 - 14x - 5) = 2x^2 + 5x - 12 - 3x^2 + 14x + 5$.
4. On réduit : $2x^2 - 3x^2 = -x^2$, $5x + 14x = 19x$ et $-12 + 5 = -7$. Donc $C = -x^2 + 19x - 7$.
5. Contrôle avec $x = 1$ : l'expression de départ vaut $(2 - 3)(1 + 4) - (1 - 5)(3 + 1) = (-1) \times 5 - (-4) \times 4 = -5 + 16 = 11$, et le résultat vaut $-1 + 19 - 7 = 11$.
:::

:::attention
Le signe moins devant une parenthèse change le signe de tous ses termes : $-(3x^2 - 14x - 5) = -3x^2 + 14x + 5$, et non $-3x^2 - 14x - 5$. L'erreur classique consiste à ne changer que le signe du premier terme.
:::

:::point id=P3 type=expression reponse="x^2+3x-10" forme=reduite
Développe et réduis $(x - 2)(x + 5)$. Tape le résultat sous forme réduite, par exemple `4x^2 - x + 6` (le symbole `^` sert à écrire l'exposant).
:::

## Les identités remarquables {#S3}

Certains produits reviennent si souvent qu'on retient leur développement une fois pour toutes. Pour $a$ et $b$ positifs, la première identité a une image simple : un carré de côté $a + b$ se découpe en un carré de côté $a$, d'aire $a^2$, un carré de côté $b$, d'aire $b^2$, et deux rectangles de côtés $a$ et $b$, d'aire $ab$ chacun. Son aire totale vaut donc $a^2 + 2ab + b^2$. Cette image donne l'idée, mais elle ne vaut que pour des longueurs positives ; la démonstration qui suit vaut pour tous les réels, négatifs compris.

:::propriete id=prop-identites titre="Les trois identités remarquables"
Pour tous réels $a$ et $b$ :
$$(a + b)^2 = a^2 + 2ab + b^2,$$
$$(a - b)^2 = a^2 - 2ab + b^2,$$
$$(a + b)(a - b) = a^2 - b^2.$$
Le terme $2ab$ s'appelle le double produit. Lues de gauche à droite, ces égalités servent à développer ; lues de droite à gauche, elles servent à factoriser.
:::

:::demonstration de=prop-identites
**Idée.** Un carré est le produit d'un nombre par lui-même. On applique donc la double distributivité, puis on regarde les deux produits croisés $ab$ et $ba$ : ils sont égaux dans les deux premières identités, opposés dans la troisième.

1. Par définition du carré, $(a + b)^2 = (a + b)(a + b)$.
2. Par double distributivité, $(a + b)(a + b) = a \times a + a \times b + b \times a + b \times b = a^2 + ab + ba + b^2$.
3. Par commutativité, $ba = ab$, donc $ab + ba = 2ab$. On obtient $(a + b)^2 = a^2 + 2ab + b^2$.
4. Pour la deuxième identité, on applique la première au nombre $-b$ à la place de $b$ : $(a - b)^2 = (a + (-b))^2 = a^2 + 2a(-b) + (-b)^2$.
5. Par la règle des signes, $2a(-b) = -2ab$ et $(-b)^2 = (-b) \times (-b) = b^2$. Donc $(a - b)^2 = a^2 - 2ab + b^2$.
6. Pour la troisième, la double distributivité donne $(a + b)(a - b) = a \times a - a \times b + b \times a - b \times b = a^2 - ab + ba - b^2$.
7. Les produits croisés $-ab$ et $ba = ab$ sont opposés : leur somme est nulle. Il reste $(a + b)(a - b) = a^2 - b^2$.
:::

:::attention
- $(a + b)^2$ n'est pas égal à $a^2 + b^2$ en général. Un contre-exemple suffit : avec $a = b = 1$, $(1 + 1)^2 = 4$ alors que $1^2 + 1^2 = 2$. Il manque le double produit $2ab$.
- Dans $(3x - 5)^2$, le premier terme est $a = 3x$, donc $a^2 = (3x)^2 = 9x^2$, et non $3x^2$ : le carré porte sur le coefficient et sur la lettre.
- Dans $(a - b)^2$, le dernier terme $b^2$ est toujours positif ou nul : $(x - 4)^2 = x^2 - 8x + 16$, et non $x^2 - 8x - 16$.
:::

:::exemple titre="Développer avec les identités"
Développe et réduis $D = (3x - 5)^2$ et $E = (2x + 7)(2x - 7)$.

--- solution ---

Pour $D$, on reconnaît le carré d'une différence, avec $a = 3x$ et $b = 5$ :
$D = (3x)^2 - 2 \times 3x \times 5 + 5^2 = 9x^2 - 30x + 25$.

Pour $E$, on reconnaît le produit d'une somme par une différence des deux mêmes nombres, avec $a = 2x$ et $b = 7$ :
$E = (2x)^2 - 7^2 = 4x^2 - 49$.

Contrôle avec $x = 1$ : $(3 - 5)^2 = 4$ et $9 - 30 + 25 = 4$ ; $(2 + 7)(2 - 7) = -45$ et $4 - 49 = -45$.
:::

:::exemple titre="Calculer de tête"
Calcule sans calculatrice $99^2$ et $52 \times 48$.

--- solution ---

On écrit $99 = 100 - 1$ et on utilise le carré d'une différence :
$99^2 = (100 - 1)^2 = 100^2 - 2 \times 100 \times 1 + 1^2 = 10\,000 - 200 + 1 = 9\,801$.

On écrit $52 = 50 + 2$ et $48 = 50 - 2$, puis on utilise le produit d'une somme par une différence :
$52 \times 48 = (50 + 2)(50 - 2) = 50^2 - 2^2 = 2\,500 - 4 = 2\,496$.
:::

:::point id=P4 type=expression reponse="4x^2+20x+25" forme=reduite
Développe et réduis $(2x + 5)^2$. Tape le résultat sous forme réduite, par exemple `9x^2 - 3x + 1`.
:::

:::point id=P5 type=nombre reponse="9999"
Sans calculatrice, à l'aide d'une identité remarquable : que vaut $101 \times 99$ ? Donne un entier.
:::

## Factoriser {#S4}

:::definition id=def-factoriser titre="Factoriser"
Factoriser une expression, c'est l'écrire sous la forme d'un produit. Une forme factorisée et une forme développée d'une même expression sont égales pour toutes les valeurs des lettres : ce sont deux écritures du même nombre, chacune utile pour un usage différent.
:::

Pourquoi factoriser ? Parce qu'un produit se prête à des raisonnements qu'une somme ne permet pas. Au chapitre 4, tu résoudras $A = 0$ en utilisant le fait qu'un produit est nul si et seulement si l'un de ses facteurs est nul. Une forme factorisée permet aussi de simplifier une fraction : pour $x \neq 3$, $\dfrac{x^2 - 9}{x - 3} = \dfrac{(x - 3)(x + 3)}{x - 3} = x + 3$. Enfin, en finance, elle fait apparaître ce qui varie avec une quantité, comme tu le verras dans la section *Applications financières*.

On dispose de deux outils, qui sont les règles des sections précédentes lues de droite à gauche :

- le facteur commun : $ka + kb = k(a + b)$, où $k$ peut être un nombre, une lettre ou une parenthèse entière ;
- les identités remarquables : $a^2 + 2ab + b^2 = (a + b)^2$, $a^2 - 2ab + b^2 = (a - b)^2$ et $a^2 - b^2 = (a - b)(a + b)$.

:::methode titre="Choisir une méthode de factorisation"
1. Cherche un facteur commun à tous les termes : un nombre, une lettre ou une parenthèse entière. S'il existe, mets-le en facteur, puis regarde si le facteur restant se factorise encore.
2. Sinon, compte les termes. Deux carrés séparés par un signe moins : utilise $a^2 - b^2 = (a - b)(a + b)$.
3. Trois termes dont deux sont des carrés $a^2$ et $b^2$ : teste si le troisième vaut $2ab$ ou $-2ab$. Si oui, l'expression vaut $(a + b)^2$ ou $(a - b)^2$.
4. Contrôle toujours en redéveloppant ton résultat.
:::

:::exemple titre="Mettre en facteur"
Factorise $F = 6x^2 - 15x$ et $G = (x + 1)(2x - 3) - (x + 1)(x + 4)$.

--- solution ---

Pour $F$ : $6x^2 = 3x \times 2x$ et $15x = 3x \times 5$. Le facteur commun est $3x$, donc $F = 3x \times 2x - 3x \times 5 = 3x(2x - 5)$. Contrôle : $3x(2x - 5) = 6x^2 - 15x$.

Pour $G$ : les deux termes ont le facteur commun $(x + 1)$. On le met en facteur en gardant entières les deux autres parenthèses :
$G = (x + 1)\left[(2x - 3) - (x + 4)\right]$.
Dans le crochet, le signe moins change le signe des deux termes de $(x + 4)$ : $(2x - 3) - (x + 4) = 2x - 3 - x - 4 = x - 7$. Donc $G = (x + 1)(x - 7)$.

Contrôle avec $x = 0$ : $G = 1 \times (-3) - 1 \times 4 = -7$ et $(0 + 1)(0 - 7) = -7$.
:::

:::exemple titre="Factoriser avec une identité"
Factorise $H = 9x^2 - 12x + 4$ et $K = (2x + 1)^2 - 16$.

--- solution ---

Pour $H$ : trois termes, dont deux carrés, $9x^2 = (3x)^2$ et $4 = 2^2$. Avec $a = 3x$ et $b = 2$, le double produit vaut $2ab = 2 \times 3x \times 2 = 12x$, et le terme du milieu est $-12x$. C'est le développement de $(a - b)^2$ : $H = (3x)^2 - 2 \times 3x \times 2 + 2^2 = (3x - 2)^2$.

Pour $K$ : une différence de deux carrés, avec $a = 2x + 1$ et $b = 4$, car $16 = 4^2$. Donc $K = (2x + 1 - 4)(2x + 1 + 4) = (2x - 3)(2x + 5)$.

Contrôle pour $K$ : $(2x - 3)(2x + 5) = 4x^2 + 10x - 6x - 15 = 4x^2 + 4x - 15$ et $(2x + 1)^2 - 16 = 4x^2 + 4x + 1 - 16 = 4x^2 + 4x - 15$.
:::

:::attention
Quand l'un des carrés est celui d'une parenthèse, garde cette parenthèse entière dans chaque facteur :
$(2x + 1)^2 - (x - 3)^2 = \left[(2x + 1) - (x - 3)\right]\left[(2x + 1) + (x - 3)\right] = (x + 4)(3x - 2)$.
Écrire $2x + 1 - x - 3$ dans le premier crochet serait une erreur de signe : on soustrait tout le nombre $x - 3$, donc $-3$ devient $+3$.
:::

Toutes les sommes ne se factorisent pas avec ces outils. La somme de deux carrés, par exemple $x^2 + 9$, ne se factorise pas en un produit de deux facteurs du premier degré, et on peut le démontrer.

:::propriete id=prop-somme-carres titre="Une somme de deux carrés ne se factorise pas"
Soit $c$ un réel strictement positif. Il n'existe pas de réels $a$, $b$, $a'$, $b'$, avec $a \neq 0$ et $a' \neq 0$, tels que $x^2 + c = (ax + b)(a'x + b')$ pour tout réel $x$.
:::

:::demonstration de=prop-somme-carres
**Idée.** On raisonne par l'absurde : on suppose qu'une telle écriture existe et on en déduit une impossibilité. Un produit peut s'annuler, alors que $x^2 + c$ ne s'annule jamais.

1. Supposons qu'il existe de tels réels, avec $x^2 + c = (ax + b)(a'x + b')$ pour tout réel $x$.
2. Comme $a \neq 0$, on peut poser $x_0 = -\dfrac{b}{a}$. Alors $a x_0 + b = -b + b = 0$.
3. Pour $x = x_0$, le membre de droite vaut $0 \times (a' x_0 + b') = 0$, d'après le point 1 de la règle des signes.
4. Le membre de gauche vaut $x_0^2 + c$. Un carré est positif ou nul, car c'est le produit de deux nombres de même signe, donc $x_0^2 + c \geq c > 0$.
5. L'égalité du point 1 donnerait $0 = x_0^2 + c > 0$, ce qui est impossible. L'écriture supposée n'existe donc pas.
:::

:::point id=P6 type=expression reponse="(2x-5)(2x+5)" forme=factorisee
Factorise $4x^2 - 25$. Tape un produit, par exemple `(x+3)(4x-1)`.
:::

:::point id=P7 type=expression reponse="(x-5)^2" forme=factorisee
Factorise $x^2 - 10x + 25$. Tape un produit ou une puissance, par exemple `(x+3)(4x-1)`.
:::

## Applications financières {#S5}

En finance, les lettres représentent des taux, des prix ou des quantités. Écrire un calcul avec des lettres avant de remplacer par des nombres fait apparaître sa structure : on voit ce qui compte, et pourquoi.

:::finance faits="sp500_var_2022_pct,sp500_var_2023_pct,sp500_var_2022_2023_pct"
Le S&P 500 est un indice de prix qui suit 500 grandes entreprises cotées aux États-Unis. Il a varié de -19,44 % en 2022 (de la clôture du 31 décembre 2021 à celle du 30 décembre 2022), puis de +24,23 % en 2023 (jusqu'à la clôture du 29 décembre 2023). Notons $t_1 = -0{,}1944$ et $t_2 = 0{,}2423$ ces deux taux de variation, écrits en décimal. D'après le chapitre 1, le taux de variation global sur les deux ans vaut $(1 + t_1)(1 + t_2) - 1$, et la double distributivité donne
$$(1 + t_1)(1 + t_2) - 1 = 1 + t_2 + t_1 + t_1 t_2 - 1 = t_1 + t_2 + t_1 t_2.$$
La somme des taux, $t_1 + t_2 = 0{,}0479$, suggérerait un gain de presque $5\,\%$. Mais le produit croisé $t_1 t_2 = -0{,}1944 \times 0{,}2423 \approx -0{,}0471$ l'efface presque entièrement : $t_1 + t_2 + t_1 t_2 \approx 0{,}0008$, soit environ +0,08 % sur les deux ans, ce que confirment les clôtures de l'indice du 31 décembre 2021 et du 29 décembre 2023. Le produit croisé $t_1 t_2$ est négatif chaque fois qu'une baisse et une hausse se succèdent, dans un ordre ou dans l'autre : dans ce cas, additionner les taux surestime toujours la performance réelle. Ces chiffres décrivent le passé ; ils ne disent rien des variations futures.
:::

:::finance sans_donnees="exemple fictif : capital et taux choisis pour illustrer le développement du carré d'une somme"
Exemple fictif. Tu places un capital $C$, en euros, au taux annuel $t$, écrit en décimal, pendant deux ans et à intérêts composés : à la fin de chaque année, les intérêts s'ajoutent au capital et rapportent à leur tour. Chaque année multiplie la valeur par $1 + t$, donc la valeur acquise au bout de deux ans est $C(1 + t)^2$. La première identité remarquable la décompose :
$$C(1 + t)^2 = C(1 + 2t + t^2) = C + 2Ct + Ct^2.$$
Chaque terme a un sens. $C$ est le capital de départ. $2Ct$ représente les intérêts que le capital seul rapporterait en deux ans, $Ct$ par an : ce sont les intérêts simples. $Ct^2$ représente les intérêts de la deuxième année produits par les intérêts $Ct$ de la première : ce sont les intérêts des intérêts.

Avec $C = 10\,000$ EUR et $t = 0{,}05$, soit $5\,\%$ : $2Ct = 1\,000$ EUR et $Ct^2 = 10\,000 \times 0{,}0025 = 25$ EUR, d'où une valeur acquise de $11\,025$ EUR. Sur deux ans, le terme $Ct^2$ est petit ; sur $n$ années, le développement de $(1 + t)^n$ contient de plus en plus de ces termes, et ils finissent par dominer : c'est l'effet boule de neige de la capitalisation, que tu retrouveras dans tous les modules de finance.
:::

:::exemple titre="Une hausse puis une baisse de même taux"
Exemple fictif. Un cours monte de $t$, puis baisse de $t$, où $t$ est un taux écrit en décimal, avec $0 < t < 1$. Montre que le cours finit toujours en dessous de sa valeur de départ, et calcule la variation globale pour une hausse de $20\,\%$ suivie d'une baisse de $20\,\%$.

--- solution ---

Les coefficients multiplicateurs sont $1 + t$ puis $1 - t$. Le coefficient global est leur produit, et la troisième identité remarquable donne
$(1 + t)(1 - t) = 1^2 - t^2 = 1 - t^2$.

Comme $t \neq 0$, $t^2 > 0$, donc $1 - t^2 < 1$ : le cours finit en dessous de sa valeur de départ. La variation globale vaut $(1 - t^2) - 1 = -t^2$, quel que soit l'ordre de la hausse et de la baisse, puisque le produit ne dépend pas de l'ordre des facteurs.

Pour $t = 0{,}2$ : $-t^2 = -0{,}04$, soit une baisse de $4\,\%$. Vérification : $1{,}2 \times 0{,}8 = 0{,}96$.
:::

:::exemple titre="Factoriser un bénéfice"
Exemple fictif. Une entreprise vend $q$ unités d'un produit au prix unitaire de 45 EUR. Chaque unité lui coûte 30 EUR à fabriquer, et elle paie en plus 10 500 EUR de coûts fixes, qui ne dépendent pas de $q$. Écris son bénéfice $B$ en fonction de $q$, factorise la partie qui dépend de $q$, puis interprète.

--- solution ---

1. Le chiffre d'affaires vaut $45q$, les coûts variables valent $30q$ et les coûts fixes valent $10\,500$. Donc $B = 45q - 30q - 10\,500$.
2. Les deux premiers termes ont le facteur commun $q$ : $45q - 30q = (45 - 30)q = 15q$. Donc $B = 15q - 10\,500$.
3. Interprétation : le nombre $45 - 30 = 15$ est la marge unitaire, ce que rapporte chaque unité vendue une fois son propre coût payé. Chaque unité supplémentaire augmente le bénéfice de 15 EUR.
4. Le bénéfice est nul quand $15q = 10\,500$, c'est-à-dire pour $q = 700$ unités, car $15 \times 700 = 10\,500$ : c'est le seuil de rentabilité. Tu apprendras au chapitre 4 à résoudre ce type d'équation de façon systématique.
:::

Le programme suivant vérifie la première identité sur quelques valeurs exactes, avec le module `fractions` vu au chapitre 1, puis calcule l'écart entre $(1 + t)^2$ et $1 + 2t$ pour plusieurs taux. Garde en tête la limite de l'exercice : des valeurs bien choisies peuvent révéler qu'une égalité est fausse, comme $a^2 + b^2$ ici, mais aucun nombre fini de valeurs ne démontre une identité. Seule la démonstration de la section *Les identités remarquables* le fait.

:::python
```python
from fractions import Fraction

# (a + b)^2 comparé à a^2 + 2ab + b^2 et à a^2 + b^2
for a, b in [(3, 5), (Fraction(1, 2), Fraction(-2, 3)), (-7, 4)]:
    carre = (a + b) ** 2
    identite = a ** 2 + 2 * a * b + b ** 2
    oubli = a ** 2 + b ** 2
    print(f"a = {a}, b = {b} : {carre}, {identite}, {oubli}")

# Intérêts des intérêts : écart entre (1 + t)^2 et 1 + 2t
for pct in [1, 5, 10, 20]:
    t = Fraction(pct, 100)
    ecart = (1 + t) ** 2 - (1 + 2 * t)
    print(f"t = {pct} % : écart = {ecart} = {float(ecart)}")
```
```sortie
a = 3, b = 5 : 64, 64, 34
a = 1/2, b = -2/3 : 1/36, 1/36, 25/36
a = -7, b = 4 : 9, 9, 65
t = 1 % : écart = 1/10000 = 0.0001
t = 5 % : écart = 1/400 = 0.0025
t = 10 % : écart = 1/100 = 0.01
t = 20 % : écart = 1/25 = 0.04
```
:::

L'écart vaut toujours $t^2$ : il est négligeable pour un taux de $1\,\%$, mais il atteint $4$ points de pourcentage pour un taux de $20\,\%$.

:::point id=P8 type=nombre reponse="18" unite="EUR"
Exemple fictif : 20 000 EUR sont placés deux ans au taux annuel de 3 %, à intérêts composés. Combien d'euros représentent les intérêts des intérêts, c'est-à-dire le terme $Ct^2$ ? Donne un nombre d'euros.
:::

## Ce qu'il faut retenir {#S6}

:::resume
- Une expression est une somme ou un produit selon la dernière opération à effectuer ; on ne simplifie que des facteurs.
- Réduire, c'est regrouper les termes semblables : $5x^2 - 2x^2 = 3x^2$, mais $2x + 3$ ne se réduit pas.
- Règle des signes, démontrée à partir de la distributivité : $(-a)(-b) = ab$ ; un signe moins devant une parenthèse change le signe de tous ses termes.
- Double distributivité : $(a + b)(c + d) = ac + ad + bc + bd$.
- Identités remarquables : $(a + b)^2 = a^2 + 2ab + b^2$ ; $(a - b)^2 = a^2 - 2ab + b^2$ ; $(a + b)(a - b) = a^2 - b^2$.
- Factoriser : chercher d'abord un facteur commun, puis une identité lue de droite à gauche, et contrôler en redéveloppant. Une somme $x^2 + c$ avec $c > 0$ ne se factorise pas en facteurs du premier degré.
- En finance : $(1 + t_1)(1 + t_2) - 1 = t_1 + t_2 + t_1 t_2$ ; $C(1 + t)^2 = C + 2Ct + Ct^2$, où $Ct^2$ représente les intérêts des intérêts ; une hausse puis une baisse de même taux $t$ font perdre $t^2$.
:::

:::references
- [openstax-college-algebra] couvre : les polynômes, le développement de leurs produits (dont le carré d'un binôme et le produit d'une somme par une différence) et la factorisation (facteur commun, trinôme qui est le carré d'un binôme, différence de deux carrés), en anglais ; à lire après ce chapitre, pas à sa place.
- [openstax-finance] couvre : la valeur temps de l'argent et les intérêts composés, qui prolongent l'application financière de ce chapitre ; en anglais, à garder pour les modules de finance.
:::

## Ordre sur les réels et intervalles {#S1}

:::presentation
Une inégalité compare deux nombres ; une inéquation demande pour quelles valeurs d'une inconnue une comparaison est vraie. Les contraintes de la finance ont presque toutes cette forme : une perte qui ne doit pas dépasser une limite, un rendement minimal à atteindre, un prix qui doit rester dans une fourchette, un nombre de ventes suffisant pour dégager un bénéfice. Une équation du premier degré a en général une seule solution ; une inéquation en a le plus souvent une infinité, que l'on décrit par un intervalle. Ce chapitre fixe d'abord la notation des intervalles, puis démontre les règles de calcul sur les inégalités, en particulier celle qui piège le plus souvent : multiplier ou diviser par un nombre négatif renverse le sens de l'inégalité. Il les applique ensuite à la résolution des inéquations du premier degré, puis à la traduction de contraintes financières.
:::

:::objectifs
- Écrire l'ensemble des réels qui vérifient une ou deux inégalités sous forme d'intervalle, et déterminer l'intersection ou la réunion de deux intervalles.
- Énoncer et démontrer les règles qui conservent ou renversent le sens d'une inégalité, et s'en servir pour encadrer une expression.
- Résoudre une inéquation du premier degré, une inéquation double ou un système de deux inéquations, et écrire l'ensemble des solutions.
- Traduire une contrainte financière (perte maximale, fourchette de prix, quantité minimale, comparaison de frais) par une inéquation et interpréter la solution dans son contexte.
:::

Sur une droite graduée, les réels sont rangés de gauche à droite dans l'ordre croissant. L'écriture $a < b$, qui se lit « $a$ est strictement inférieur à $b$ », signifie que $a$ est placé à gauche de $b$ ; $a > b$ se lit « $a$ est strictement supérieur à $b$ ». L'écriture $a \leq b$ se lit « $a$ est inférieur ou égal à $b$ » et signifie : $a < b$ ou $a = b$ ; de même, $a \geq b$ signifie $a > b$ ou $a = b$. Les inégalités avec $<$ et $>$ sont dites strictes, celles avec $\leq$ et $\geq$ sont dites larges. Ainsi $3 \leq 3$ est vraie, mais $3 < 3$ est fausse.

Pour les nombres négatifs, l'ordre surprend souvent : $-5 < -2$, car $-5$ est plus à gauche que $-2$ sur la droite graduée, bien que $5 > 2$. Perdre $5$ EUR est pire que perdre $2$ EUR : un rendement de $-5\,\%$ est inférieur à un rendement de $-2\,\%$.

Un point de vocabulaire, propre au français : « positif » signifie « supérieur ou égal à $0$ », et « négatif » signifie « inférieur ou égal à $0$ » ; le nombre $0$ est donc à la fois positif et négatif. Pour exclure $0$, on dit « strictement positif » ($x > 0$) ou « strictement négatif » ($x < 0$). Ce chapitre suit cette convention à la lettre.

:::definition id=def-ordre titre="Comparer deux réels"
Pour deux réels $a$ et $b$ :

- $a < b$ signifie que la différence $b - a$ est strictement positive : $b - a > 0$ ;
- $a \leq b$ signifie que la différence $b - a$ est positive : $b - a \geq 0$.

Comparer deux réels revient donc à étudier le signe de leur différence.
:::

Par exemple, pour comparer $\dfrac{3}{7}$ et $\dfrac{2}{5}$, on calcule leur différence : $\dfrac{3}{7} - \dfrac{2}{5} = \dfrac{15}{35} - \dfrac{14}{35} = \dfrac{1}{35}$. Cette différence est strictement positive, donc $\dfrac{2}{5} < \dfrac{3}{7}$.

Toutes les règles de ce chapitre se déduisent de cette définition et de deux propriétés des réels que l'on admet, car elles font partie de la construction même des nombres réels :

1. la somme de deux réels positifs est positive ; elle est strictement positive si l'un des deux est strictement positif ;
2. le produit de deux réels positifs est positif ; avec la règle des signes démontrée au chapitre 3, le produit d'un réel positif et d'un réel négatif est négatif. Ces deux résultats restent vrais avec « strictement » lorsque les deux facteurs sont non nuls.

Une inégalité comme $x \geq 2$ est vérifiée par une infinité de réels : $2$, $2{,}5$, $3$, $100$, et ainsi de suite. On ne peut pas les énumérer. On décrit cet ensemble par un intervalle, c'est-à-dire une portion de la droite graduée sans trou.

:::definition id=def-intervalles titre="Intervalles de nombres réels"
Soit $a$ et $b$ deux réels avec $a < b$.

- $\left[a ; b\right]$ est l'ensemble des réels $x$ tels que $a \leq x \leq b$ : intervalle fermé, ses deux bornes sont incluses.
- $\left]a ; b\right[$ est l'ensemble des réels $x$ tels que $a < x < b$ : intervalle ouvert, ses deux bornes sont exclues.
- $\left[a ; b\right[$ est l'ensemble des réels $x$ tels que $a \leq x < b$, et $\left]a ; b\right]$ celui des réels $x$ tels que $a < x \leq b$ : intervalles semi-ouverts.
- $\left[a ; +\infty\right[$ est l'ensemble des réels $x$ tels que $x \geq a$, et $\left]a ; +\infty\right[$ celui des réels $x$ tels que $x > a$.
- $\left]-\infty ; b\right]$ est l'ensemble des réels $x$ tels que $x \leq b$, et $\left]-\infty ; b\right[$ celui des réels $x$ tels que $x < b$.
- $\left]-\infty ; +\infty\right[$ est l'ensemble $\mathbb{R}$ de tous les réels.

Les réels $a$ et $b$ sont les bornes de l'intervalle. Un crochet tourné vers l'intérieur de l'intervalle indique une borne incluse ; un crochet tourné vers l'extérieur indique une borne exclue. Les symboles $-\infty$ et $+\infty$, qui se lisent « moins l'infini » et « plus l'infini », ne sont pas des nombres : ils indiquent que l'intervalle n'a pas de borne de ce côté, et le crochet y est toujours ouvert.
:::

On écrit $x \in I$ pour « $x$ appartient à l'intervalle $I$ » et $x \notin I$ pour « $x$ n'appartient pas à $I$ ». Par exemple, $3 \in \left[3 ; 5\right[$ mais $5 \notin \left[3 ; 5\right[$.

Dans l'application, tu tapes un intervalle avec les crochets du clavier et un point-virgule entre les bornes : `[3 ; 5[`, `]-inf ; 2]`, `[1.5 ; +inf[`. Les décimaux s'écrivent avec un point ou une virgule, `1.5` ou `1,5`, et les fractions avec une barre, comme `7/3`. `R` désigne $\mathbb{R}$, `vide` désigne l'ensemble vide $\varnothing$, et `U` désigne la réunion de deux intervalles, définie ci-dessous.

:::definition id=def-intersection-reunion titre="Intersection et réunion"
Soit $I$ et $J$ deux ensembles de réels.

- L'intersection $I \cap J$, qui se lit « $I$ inter $J$ », est l'ensemble des réels qui appartiennent à la fois à $I$ et à $J$.
- La réunion $I \cup J$, qui se lit « $I$ union $J$ », est l'ensemble des réels qui appartiennent à $I$ ou à $J$, c'est-à-dire à l'un au moins des deux.

Quand deux conditions doivent être vérifiées ensemble (« et »), l'ensemble des réels qui les vérifient est une intersection ; quand il suffit que l'une des deux le soit (« ou »), c'est une réunion.
:::

:::exemple titre="Lire, écrire et combiner des intervalles"
1. Écris sous forme d'intervalle l'ensemble des réels $x$ tels que $-2 < x \leq 7$, puis l'ensemble des réels $x$ tels que $x \geq 1{,}5$.
2. Soit $I = \left[-3 ; 4\right[$ et $J = \left]1 ; 6\right]$. Détermine $I \cap J$ et $I \cup J$.
3. Soit $K = \left]-\infty ; -1\right[ \cup \left[2 ; +\infty\right[$. Les nombres $-1$, $0$ et $2$ appartiennent-ils à $K$ ?

--- solution ---

1. La borne $-2$ est exclue, car l'inégalité $-2 < x$ est stricte, et la borne $7$ est incluse, car l'inégalité $x \leq 7$ est large : on obtient $\left]-2 ; 7\right]$. Le second ensemble n'a pas de borne à droite : c'est $\left[1{,}5 ; +\infty\right[$, avec un crochet fermé en $1{,}5$ car l'inégalité $x \geq 1{,}5$ est large.
2. Place les deux intervalles sur une même droite graduée. Un réel appartient à $I \cap J$ s'il vérifie à la fois $-3 \leq x < 4$ et $1 < x \leq 6$, c'est-à-dire $1 < x < 4$ : on garde la plus grande des deux bornes de gauche et la plus petite des deux bornes de droite, chacune avec son crochet. Donc $I \cap J = \left]1 ; 4\right[$. Les deux intervalles se chevauchent sur $\left]1 ; 4\right[$, donc leur réunion n'a pas de trou : elle va de la plus petite borne de gauche à la plus grande borne de droite, et $I \cup J = \left[-3 ; 6\right]$. La borne $-3$ est incluse car elle appartient à $I$ ; la borne $6$ est incluse car elle appartient à $J$.
3. Le nombre $-1$ n'appartient pas à $\left]-\infty ; -1\right[$, dont la borne $-1$ est exclue, ni à $\left[2 ; +\infty\right[$ : donc $-1 \notin K$. Le nombre $0$ est strictement compris entre $-1$ et $2$, dans le « trou » de $K$ : $0 \notin K$. Enfin $2 \in K$, car la borne $2$ est incluse dans $\left[2 ; +\infty\right[$. Cet ensemble ne peut pas s'écrire comme un seul intervalle.
:::

:::attention
- $\left]2 ; 5\right[$ et $\{2 ; 5\}$ sont deux objets très différents : le premier contient une infinité de réels, tous strictement compris entre $2$ et $5$ ; le second ne contient que les deux nombres $2$ et $5$.
- $x > 3$ s'écrit $\left]3 ; +\infty\right[$, et non $\left[3 ; +\infty\right[$ : le nombre $3$ ne vérifie pas $3 > 3$.
- La plus petite borne s'écrit toujours à gauche : on écrit $\left[-4 ; 1\right]$, jamais $\left[1 ; -4\right]$.
- Le crochet est toujours ouvert du côté de $-\infty$ ou de $+\infty$.
:::

:::point id=P1 type=ensemble reponse="]-4 ; 4.5]"
Écris sous forme d'intervalle l'ensemble des réels $x$ tels que $-4 < x \leq 4{,}5$. Tape ta réponse comme `[1 ; 2[`.
:::

:::point id=P2 type=ensemble reponse="]2 ; 6["
Soit $I = \left[-1 ; 6\right[$ et $J = \left]2 ; 9\right]$. Écris l'intersection $I \cap J$ sous forme d'intervalle.
:::

## Règles de calcul sur les inégalités {#S2}

Pour résoudre une inéquation, on la transforme pas à pas, comme une équation. Il faut donc savoir quelles opérations conservent une inégalité. L'idée de toutes les démonstrations de cette section est la même : une inégalité est une affirmation sur le signe d'une différence ; on regarde ce que l'opération fait à cette différence.

:::propriete id=prop-addition titre="Ajouter un même nombre aux deux membres"
Pour tous réels $a$, $b$ et $c$ :
$$a \leq b \iff a + c \leq b + c.$$
Il en va de même avec $<$, $\geq$ et $>$. Comme soustraire $c$, c'est ajouter $-c$, on peut aussi soustraire un même nombre aux deux membres. Dans les deux cas, le sens de l'inégalité ne change pas, que $c$ soit positif ou négatif.
:::

:::demonstration de=prop-addition
**Idée.** Ajouter le même nombre aux deux membres ne change pas leur différence, donc pas son signe.

1. On calcule la différence des nouveaux membres : $(b + c) - (a + c) = b + c - a - c = b - a$.
2. Par définition, $a \leq b$ signifie $b - a \geq 0$.
3. D'après l'étape 1, $b - a \geq 0$ équivaut à $(b + c) - (a + c) \geq 0$, c'est-à-dire, toujours par définition, à $a + c \leq b + c$.
4. Le même raisonnement, avec « $> 0$ » au lieu de « $\geq 0$ », donne la version stricte ; les cas $\geq$ et $>$ s'obtiennent en échangeant les rôles de $a$ et $b$.
:::

:::propriete id=prop-multiplication titre="Multiplier les deux membres par un même nombre non nul"
Soit $a$, $b$ et $c$ trois réels.

1. Si $c > 0$ : $a \leq b \iff ac \leq bc$. Multiplier les deux membres par un nombre strictement positif conserve le sens de l'inégalité.
2. Si $c < 0$ : $a \leq b \iff ac \geq bc$. Multiplier les deux membres par un nombre strictement négatif renverse le sens de l'inégalité.

Il en va de même avec des inégalités strictes. Diviser par $c \neq 0$, c'est multiplier par $\dfrac{1}{c}$, qui a le même signe que $c$ : diviser par un nombre strictement positif conserve le sens, diviser par un nombre strictement négatif le renverse.
:::

:::demonstration de=prop-multiplication
**Idée.** On compare encore les deux membres par leur différence. Cette fois, la différence est multipliée par $c$ : $bc - ac = c\,(b - a)$. Son signe dépend donc du signe de $c$, et la règle des signes permet de conclure.

1. Par distributivité, $bc - ac = (b - a)\,c$.
2. Cas $c > 0$, sens direct. Si $a \leq b$, alors $b - a \geq 0$. Le produit du réel positif $b - a$ par le réel strictement positif $c$ est positif : $(b - a)\,c \geq 0$, donc $bc - ac \geq 0$, c'est-à-dire $ac \leq bc$.
3. Cas $c < 0$, sens direct. Si $a \leq b$, alors $b - a \geq 0$. Le produit d'un réel positif par un réel strictement négatif est négatif : $(b - a)\,c \leq 0$, donc $bc - ac \leq 0$, c'est-à-dire $bc \leq ac$, ou encore $ac \geq bc$.
4. Le réel $\dfrac{1}{c}$ a le même signe que $c$. En effet, $c \times \dfrac{1}{c} = 1 > 0$ ; si $c$ et $\dfrac{1}{c}$ étaient de signes contraires, ce produit serait négatif.
5. Réciproques. Si $c > 0$ et $ac \leq bc$, on applique l'étape 2 avec le nombre $\dfrac{1}{c}$, strictement positif : $ac \times \dfrac{1}{c} \leq bc \times \dfrac{1}{c}$, c'est-à-dire $a \leq b$. Si $c < 0$ et $ac \geq bc$, autrement dit $bc \leq ac$, on applique l'étape 3 avec le nombre $\dfrac{1}{c}$, strictement négatif : $bc \times \dfrac{1}{c} \geq ac \times \dfrac{1}{c}$, c'est-à-dire $b \geq a$, soit $a \leq b$.
6. Versions strictes : si $a < b$, alors $b - a > 0$, et le produit de $b - a$ par $c$ est strictement positif si $c > 0$, strictement négatif si $c < 0$ ; on conclut comme aux étapes 2 et 3.
:::

Sur la droite graduée, multiplier par $-1$ revient à prendre le symétrique par rapport à $0$ : la gauche et la droite sont échangées. Ainsi $2 < 5$, mais $-2 > -5$. C'est la raison géométrique du changement de sens. Le cas $c = 0$ est exclu : $0 \times a = 0 \times b$ quels que soient $a$ et $b$, et l'on perdrait toute l'information.

:::propriete id=prop-somme titre="Ajouter membre à membre deux inégalités de même sens"
Pour tous réels $a$, $b$, $c$ et $d$ : si $a \leq b$ et $c \leq d$, alors $a + c \leq b + d$. Si de plus l'une des deux inégalités est stricte, l'inégalité obtenue est stricte.
:::

:::demonstration de=prop-somme
**Idée.** La différence entre les deux nouveaux membres est la somme des deux différences de départ, qui sont toutes deux positives.

1. En regroupant les termes : $(b + d) - (a + c) = (b - a) + (d - c)$.
2. Par hypothèse, $b - a \geq 0$ et $d - c \geq 0$.
3. La somme de deux réels positifs est positive, donc $(b + d) - (a + c) \geq 0$, c'est-à-dire $a + c \leq b + d$.
4. Si l'une des deux différences est strictement positive, leur somme l'est aussi, et l'inégalité obtenue est stricte.
:::

En finance, cette propriété sert à additionner des bornes. Exemple fictif : si, sur une journée, le gain d'une première position est supérieur ou égal à $-300$ EUR et celui d'une seconde supérieur ou égal à $-200$ EUR, le gain total des deux est supérieur ou égal à $-500$ EUR. Autrement dit, les deux positions ensemble perdent au plus $500$ EUR.

:::attention
Trois gestes sont interdits :

- multiplier ou diviser par un nombre strictement négatif sans renverser le sens : de $-2x < 6$, on tire $x > -3$, et non $x < -3$ ;
- soustraire membre à membre deux inégalités : $1 \leq 3$ et $0 \leq 3$ sont vraies, mais $1 - 0 \leq 3 - 3$, soit $1 \leq 0$, est fausse ;
- multiplier les deux membres par une expression dont on ne connaît pas le signe, comme $x$ : selon que $x$ est positif ou négatif, il faudrait conserver ou renverser le sens.

En revanche, ajouter ou soustraire un nombre négatif aux deux membres ne change jamais le sens : de $x + 7 > 3$, on tire $x > -4$ en ajoutant le nombre négatif $-7$ aux deux membres.
:::

:::methode titre="Encadrer une expression"
Pour encadrer une expression construite à partir de $x$ quand on connaît un encadrement de $x$, refais les opérations qui construisent l'expression, dans l'ordre des priorités, en les appliquant aux trois membres de l'encadrement :

1. multiplie les trois membres par le coefficient de $x$, en renversant les deux inégalités s'il est strictement négatif, puis réécris l'encadrement dans l'ordre croissant ;
2. ajoute ou soustrais la constante aux trois membres ;
3. contrôle avec les valeurs extrêmes de $x$.
:::

:::exemple titre="Encadrer une expression affine"
On sait que $-1 \leq x < 3$. Encadre $4 - 2x$, puis écris l'ensemble des valeurs possibles de $4 - 2x$ sous forme d'intervalle.

--- solution ---

1. On multiplie les trois membres par $-2$, qui est strictement négatif : les deux inégalités changent de sens. De $-1 \leq x < 3$ on tire $(-2) \times (-1) \geq -2x > (-2) \times 3$, c'est-à-dire $2 \geq -2x > -6$.
2. On réécrit dans l'ordre croissant : $-6 < -2x \leq 2$. L'inégalité stricte est restée attachée à la borne qui vient de $3$, devenue $-6$.
3. On ajoute $4$ aux trois membres, ce qui ne change pas le sens : $-2 < 4 - 2x \leq 6$.
4. Contrôle : pour $x = -1$, $4 - 2x = 6$, valeur atteinte ; quand $x$ s'approche de $3$, $4 - 2x$ s'approche de $-2$ sans l'atteindre, puisque $x = 3$ est exclu.
5. Chaque étape est une équivalence : $-1 \leq x < 3 \iff -2 < 4 - 2x \leq 6$. Comme tout réel $y$ s'écrit $4 - 2x$ avec $x = \dfrac{4 - y}{2}$, chaque réel $y$ de $\left]-2 ; 6\right]$ est atteint par un $x$ de $\left[-1 ; 3\right[$.

L'ensemble des valeurs de $4 - 2x$ est $\left]-2 ; 6\right]$.
:::

:::point id=P3 type=ensemble reponse="[-8 ; 1]"
On sait que $2 \leq x \leq 5$. Écris sous forme d'intervalle l'ensemble des valeurs prises par $7 - 3x$.
:::

## Inéquations du premier degré {#S3}

:::definition id=def-inequation titre="Inéquation, solution, ensemble des solutions"
Une inéquation d'inconnue $x$ est une inégalité entre deux expressions qui dépendent de $x$, avec l'un des symboles $<$, $\leq$, $>$ ou $\geq$.

- Un réel $s$ est une solution de l'inéquation si l'inégalité obtenue en remplaçant $x$ par $s$ est vraie.
- Résoudre l'inéquation dans $\mathbb{R}$, c'est déterminer l'ensemble $S$ de toutes ses solutions réelles.
- Deux inéquations sont équivalentes si elles ont le même ensemble de solutions.
:::

Par exemple, $2$ est solution de $3x - 1 \geq x + 2$ : pour $x = 2$, le membre de gauche vaut $5$, celui de droite $4$, et $5 \geq 4$ est vraie. En revanche, $1$ n'en est pas solution : on obtient $2$ et $3$, et $2 \geq 3$ est fausse.

Les règles de la section *Règles de calcul sur les inégalités*, appliquées aux nombres obtenus en remplaçant $x$ par un réel quelconque, donnent les transformations qui conservent l'ensemble des solutions, exactement comme pour les équations au chapitre 4 :

- ajouter ou soustraire aux deux membres un même réel, ou une même expression de $x$ définie pour tout réel $x$ : le sens ne change pas ;
- multiplier ou diviser les deux membres par un même réel strictement positif : le sens ne change pas ;
- multiplier ou diviser les deux membres par un même réel strictement négatif : le sens est renversé.

:::definition id=def-premier-degre titre="Inéquation du premier degré"
Une inéquation du premier degré d'inconnue $x$ est une inéquation qui, après développement, réduction et regroupement de tous les termes dans le membre de gauche, s'écrit $ax + b > 0$, $ax + b \geq 0$, $ax + b < 0$ ou $ax + b \leq 0$, où $a$ et $b$ sont des réels fixés avec $a \neq 0$. Le réel $a$ est le coefficient de $x$ et $b$ le terme constant.
:::

:::propriete id=prop-signe-affine titre="Signe d'une expression du premier degré"
Soit $a$ et $b$ deux réels avec $a \neq 0$, et $x_0 = -\dfrac{b}{a}$ la solution de l'équation $ax + b = 0$.

1. Si $a > 0$ : $ax + b > 0 \iff x > x_0$, donc l'inéquation $ax + b > 0$ a pour ensemble de solutions $\left]x_0 ; +\infty\right[$.
2. Si $a < 0$ : $ax + b > 0 \iff x < x_0$, donc l'inéquation $ax + b > 0$ a pour ensemble de solutions $\left]-\infty ; x_0\right[$.

Par conséquent, $ax + b$ s'annule en $x_0$, a le signe de $a$ pour $x > x_0$, et le signe contraire de celui de $a$ pour $x < x_0$.
:::

:::demonstration de=prop-signe-affine
**Idée.** On isole $x$ comme pour une équation ; la seule différence est l'étape où l'on divise par $a$, dont le signe décide du sens de l'inégalité.

1. On soustrait $b$ aux deux membres, ce qui ne change pas le sens : $ax + b > 0 \iff ax > -b$.
2. Si $a > 0$, on divise les deux membres par $a$, strictement positif, ce qui conserve le sens : $ax > -b \iff x > -\dfrac{b}{a}$, c'est-à-dire $x > x_0$.
3. Si $a < 0$, on divise les deux membres par $a$, strictement négatif, ce qui renverse le sens : $ax > -b \iff x < -\dfrac{b}{a}$, c'est-à-dire $x < x_0$.
4. Le même calcul avec $<$ au lieu de $>$ donne : si $a > 0$, $ax + b < 0 \iff x < x_0$ ; si $a < 0$, $ax + b < 0 \iff x > x_0$. Enfin, $ax + b = 0 \iff x = x_0$ (chapitre 4).
5. Lecture du signe. Si $a > 0$, $ax + b$ est strictement négatif pour $x < x_0$ et strictement positif pour $x > x_0$. Si $a < 0$, $ax + b$ est strictement positif pour $x < x_0$ et strictement négatif pour $x > x_0$. Dans les deux cas, $ax + b$ a le signe de $a$ à droite de $x_0$ et le signe contraire à gauche.
:::

:::methode titre="Résoudre une inéquation du premier degré"
1. S'il y a des fractions, multiplie les deux membres par un dénominateur commun strictement positif : le sens ne change pas, et chaque terme de chaque membre est multiplié.
2. Développe et réduis chaque membre.
3. Regroupe les termes en $x$ dans un membre et les constantes dans l'autre, en ajoutant ou en soustrayant la même quantité aux deux membres. Astuce : regroupe les termes en $x$ du côté où leur coefficient sera strictement positif, tu n'auras pas à diviser par un nombre négatif.
4. Divise par le coefficient de $x$ en écrivant son signe : s'il est strictement positif, le sens est conservé ; s'il est strictement négatif, le sens est renversé. S'il est nul, l'inégalité restante ne dépend plus de $x$ : $S = \mathbb{R}$ si elle est vraie, $S = \varnothing$ si elle est fausse.
5. Écris $S$ sous forme d'intervalle : crochet fermé pour une inégalité large, ouvert pour une inégalité stricte.
6. Contrôle avec la borne, qui doit rendre les deux membres égaux, et avec une valeur de chaque côté de la borne.
:::

:::exemple titre="Une inéquation avec des parenthèses"
Résous dans $\mathbb{R}$ l'inéquation $3(2x - 1) - 4 \geq 8x + 5$.

--- solution ---

1. On développe le membre de gauche : $3(2x - 1) - 4 = 6x - 3 - 4 = 6x - 7$. L'inéquation devient $6x - 7 \geq 8x + 5$.
2. On soustrait $8x$ aux deux membres : $-2x - 7 \geq 5$. On ajoute $7$ aux deux membres : $-2x \geq 12$.
3. On divise les deux membres par $-2$, qui est strictement négatif : le sens est renversé, $x \leq \dfrac{12}{-2}$, c'est-à-dire $x \leq -6$.
4. Contrôle. Pour $x = -6$ : à gauche $3 \times (-13) - 4 = -43$, à droite $8 \times (-6) + 5 = -43$ ; les deux membres sont égaux, et $-6$ est solution car l'inégalité est large. Pour $x = -7$ : à gauche $3 \times (-15) - 4 = -49$, à droite $-51$, et $-49 \geq -51$ est vraie. Pour $x = 0$ : $-7 \geq 5$ est fausse.

Donc $S = \left]-\infty ; -6\right]$. Avec l'astuce de la méthode, on aurait soustrait $6x$ et $5$ aux deux membres : $-12 \geq 2x$, puis divisé par $2$, strictement positif : $-6 \geq x$. Même résultat, sans changement de sens.
:::

:::exemple titre="Une inéquation avec des fractions"
Résous dans $\mathbb{R}$ l'inéquation $\dfrac{x + 2}{3} < \dfrac{x}{2} - 1$.

--- solution ---

1. Le plus petit dénominateur commun de $3$ et $2$ est $6$. On multiplie les deux membres par $6$, strictement positif, donc le sens est conservé ; chaque terme est multiplié : $2(x + 2) < 3x - 6$.
2. On développe : $2x + 4 < 3x - 6$.
3. On soustrait $2x$ et on ajoute $6$ aux deux membres : $10 < x$, c'est-à-dire $x > 10$.
4. Contrôle. Pour $x = 10$ : $\dfrac{12}{3} = 4$ et $\dfrac{10}{2} - 1 = 4$ ; les deux membres sont égaux, donc $10$ n'est pas solution, car l'inégalité est stricte. Pour $x = 16$ : $\dfrac{18}{3} = 6$ et $8 - 1 = 7$, et $6 < 7$ est vraie.

Donc $S = \left]10 ; +\infty\right[$.
:::

Quand les termes en $x$ s'éliminent, le coefficient de $x$ est nul et l'on ne peut pas diviser. L'inégalité restante ne dépend plus de $x$. Par exemple, $2(x + 1) \leq 2x + 5 \iff 2x + 2 \leq 2x + 5 \iff 2 \leq 5$ : c'est vrai pour tout $x$, donc $S = \mathbb{R}$. En revanche, $2(x + 3) < 2x + 1 \iff 6 < 1$ : c'est faux pour tout $x$, donc $S = \varnothing$. Dans l'application, tu tapes `R` ou `vide`.

Une inéquation double, comme $-5 < 3 - 2x \leq 7$, réunit deux inéquations qui doivent être vraies en même temps : $-5 < 3 - 2x$ et $3 - 2x \leq 7$. Quand $x$ n'apparaît que dans le membre du milieu, on applique la même opération aux trois membres. Plus généralement, l'ensemble des solutions d'un système de deux inéquations reliées par « et » est l'intersection de leurs deux ensembles de solutions ; pour deux inéquations reliées par « ou », c'est leur réunion.

:::exemple titre="Une inéquation double"
Résous dans $\mathbb{R}$ l'inéquation double $-5 < 3 - 2x \leq 7$.

--- solution ---

1. On soustrait $3$ aux trois membres : $-8 < -2x \leq 4$.
2. On divise les trois membres par $-2$, strictement négatif : les deux inégalités changent de sens, $4 > x \geq -2$.
3. On réécrit dans l'ordre croissant : $-2 \leq x < 4$. L'inégalité large accompagne la borne $-2$, qui vient du $7$ ; l'inégalité stricte accompagne la borne $4$, qui vient du $-5$.
4. Contrôle. Pour $x = -2$ : $3 - 2x = 7$, et $-5 < 7 \leq 7$ est vraie. Pour $x = 4$ : $3 - 2x = -5$, et $-5 < -5$ est fausse.

Donc $S = \left[-2 ; 4\right[$.
:::

:::exemple titre="Deux inéquations reliées par « et », puis par « ou »"
1. Résous le système $\begin{cases} 2x - 1 > 3 \\ 5 - x \geq -1 \end{cases}$, dont les deux inéquations doivent être vraies en même temps.
2. Écris l'ensemble des réels $x$ tels que $x + 4 < 3$ ou $2x \geq 6$.

--- solution ---

1. Première inéquation : on ajoute $1$, puis on divise par $2$, strictement positif : $2x > 4$, donc $x > 2$, soit $S_1 = \left]2 ; +\infty\right[$. Seconde inéquation : on soustrait $5$, ce qui donne $-x \geq -6$ ; on multiplie par $-1$, strictement négatif, et le sens change : $x \leq 6$, soit $S_2 = \left]-\infty ; 6\right]$. Le système demande les deux à la fois : $S = S_1 \cap S_2 = \left]2 ; 6\right]$.
2. $x + 4 < 3 \iff x < -1$, et $2x \geq 6 \iff x \geq 3$. Il suffit que l'une des deux soit vraie : $S = \left]-\infty ; -1\right[ \cup \left[3 ; +\infty\right[$. Dans l'application, tu tapes `]-inf ; -1[ U [3 ; +inf[`.
:::

Python compare des nombres avec `<`, `<=`, `>` et `>=`, et accepte, comme en mathématiques, les comparaisons enchaînées : `-5 < 3 - 2 * x <= 7` vaut `True` exactement quand les deux inégalités sont vraies. Le programme suivant teste l'inéquation double précédente en quelques points, dont les deux bornes, avec des fractions exactes. Un tel tableau ne démontre rien, puisqu'il ne teste qu'un nombre fini de valeurs ; il sert à repérer une erreur, en particulier un crochet mal orienté.

:::python
```python
from fractions import Fraction

def verifie(x):
    return -5 < 3 - 2 * x <= 7

for x in [-3, -2, Fraction(-1, 2), 0, Fraction(7, 2), 4, 5]:
    print(f"x = {x} : {verifie(x)}")
```
```sortie
x = -3 : False
x = -2 : True
x = -1/2 : True
x = 0 : True
x = 7/2 : True
x = 4 : False
x = 5 : False
```
:::

:::attention
- Ajouter ou soustraire ne renverse jamais le sens, même quand le nombre ajouté est négatif ; seules la multiplication et la division par un nombre strictement négatif le renversent.
- Dans une inéquation double, quand tu divises par un nombre strictement négatif, les deux inégalités changent de sens et chaque inégalité, stricte ou large, reste attachée à sa borne : réécris l'encadrement dans l'ordre croissant avant de lire l'intervalle.
- Lis de quel côté se trouve $x$ dans l'inégalité finale : $x \leq -6$ donne $\left]-\infty ; -6\right]$, alors que $-6 \leq x$ donne $\left[-6 ; +\infty\right[$.
:::

:::point id=P4 type=ensemble reponse="]-2 ; +inf["
Résous dans $\mathbb{R}$ l'inéquation $4 - 3x < x + 12$. Donne l'ensemble des solutions sous forme d'intervalle, tapé comme `]-inf ; 3]`.
:::

:::point id=P5 type=ensemble reponse="[-2 ; 3["
Résous dans $\mathbb{R}$ l'inéquation double $-1 \leq 2x + 3 < 9$. Donne l'ensemble des solutions sous forme d'intervalle.
:::

La propriété du signe de $ax + b$ permet aussi de résoudre une inéquation qui compare à $0$ un produit de facteurs du premier degré. Comme pour la règle du produit nul du chapitre 4, il faut d'abord se ramener à une comparaison avec $0$. On étudie ensuite le signe de chaque facteur, puis celui du produit avec la règle des signes.

:::exemple titre="Prolongement : une inéquation produit"
Résous dans $\mathbb{R}$ l'inéquation $(x - 2)(3 - x) > 0$.

--- solution ---

1. Signe du facteur $x - 2$ : son coefficient $1$ est strictement positif et il s'annule en $2$ ; il est strictement négatif pour $x < 2$ et strictement positif pour $x > 2$.
2. Signe du facteur $3 - x$ : son coefficient $-1$ est strictement négatif et il s'annule en $3$ ; il est strictement positif pour $x < 3$ et strictement négatif pour $x > 3$.
3. Les nombres $2$ et $3$ découpent la droite en trois intervalles. Sur $\left]-\infty ; 2\right[$, les deux facteurs sont de signes contraires : le produit est strictement négatif. Sur $\left]2 ; 3\right[$, les deux facteurs sont strictement positifs : le produit aussi. Sur $\left]3 ; +\infty\right[$, les facteurs sont de nouveau de signes contraires : le produit est strictement négatif. En $2$ et en $3$, le produit est nul.
4. Le produit est donc strictement positif exactement sur $\left]2 ; 3\right[$.

Donc $S = \left]2 ; 3\right[$. Contrôle avec $x = 2{,}5$ : $0{,}5 \times 0{,}5 = 0{,}25 > 0$. Ne divise jamais les deux membres d'une inéquation par un facteur qui contient $x$ : son signe change selon la valeur de $x$.
:::

## Traduire une contrainte financière {#S4}

En finance, une inéquation naît presque toujours d'une phrase, et la traduction des mots est la vraie difficulté :

- « au moins », « au minimum », « pas moins de » se traduisent par $\geq$ ;
- « au plus », « au maximum », « ne dépasse pas » se traduisent par $\leq$ ;
- « plus de », « strictement supérieur à », « dégager un bénéfice » (résultat strictement positif) se traduisent par $>$ ;
- « moins de », « strictement inférieur à » se traduisent par $<$ ;
- « entre … et … » se traduit par une inéquation double : vérifie dans l'énoncé si les bornes sont incluses.

Une perte d'au plus $12\,\%$ correspond à une variation supérieure ou égale à $-12\,\%$ : « au plus » sur la perte devient $\geq$ sur la variation, car une perte est une variation négative.

:::methode titre="Mettre un problème en inéquation"
1. Choisis l'inconnue et écris ce qu'elle représente, avec son unité.
2. Exprime chaque grandeur de l'énoncé en fonction de l'inconnue.
3. Traduis la contrainte de l'énoncé par une inégalité, en choisissant le symbole d'après les mots.
4. Résous l'inéquation.
5. Tiens compte des contraintes du contexte (un prix est strictement positif, une quantité est un nombre entier) et réponds par une phrase, avec l'unité.
:::

:::exemple titre="Ordre stop : la perte maximale acceptée"
Exemple fictif. Tu achètes une action $64$ EUR. Tu acceptes de perdre au plus $15\,\%$ sur cette ligne ; au-delà, tu veux vendre automatiquement grâce à un ordre stop, c'est-à-dire un ordre de vente qui se déclenche quand le cours descend jusqu'à un prix fixé à l'avance. Pour quels prix $p$ la perte reste-t-elle dans ta limite ? À quel prix places-tu l'ordre stop ?

--- solution ---

1. Inconnue : $p$, le cours de l'action, en EUR, avec $p > 0$.
2. La variation par rapport au prix d'achat est $\dfrac{p - 64}{64}$ (chapitre 1).
3. Une perte d'au plus $15\,\%$ signifie une variation supérieure ou égale à $-15\,\%$ : $\dfrac{p - 64}{64} \geq -0{,}15$.
4. On multiplie les deux membres par $64$, strictement positif, ce qui conserve le sens : $p - 64 \geq -9{,}6$. On ajoute $64$ aux deux membres : $p \geq 54{,}4$.
5. La perte reste dans ta limite pour tout prix de $\left[54{,}40 ; +\infty\right[$. L'ordre stop se place à $54{,}40$ EUR, le plus petit prix acceptable.

Raccourci : un prix qui baisse d'au plus $15\,\%$ reste supérieur ou égal à $64 \times 0{,}85 = 54{,}40$ EUR, grâce au coefficient multiplicateur du chapitre 1. En pratique, l'ordre stop devient un ordre au marché quand ce prix est atteint, c'est-à-dire un ordre exécuté immédiatement au meilleur prix alors disponible : si le cours ouvre directement plus bas, la vente peut se faire sous $54{,}40$ EUR. L'inéquation fixe la limite ; elle ne garantit pas le prix d'exécution.
:::

:::exemple titre="Quantité minimale pour dégager un bénéfice"
Exemple fictif. Un atelier fabrique des sacs. Ses coûts fixes sont de $9\,000$ EUR par mois, chaque sac lui coûte $27$ EUR à produire et il le vend $45$ EUR. Combien de sacs doit-il vendre chaque mois pour dégager un bénéfice, c'est-à-dire un résultat strictement positif ?

--- solution ---

1. Inconnue : $q$, le nombre de sacs vendus dans le mois, un entier positif.
2. Résultat du mois : $45\,q - (9\,000 + 27\,q) = 18\,q - 9\,000$ EUR.
3. Dégager un bénéfice signifie : $18\,q - 9\,000 > 0$.
4. On ajoute $9\,000$ aux deux membres : $18\,q > 9\,000$. On divise par $18$, strictement positif : $q > 500$.
5. $q$ est un entier : le plus petit entier strictement supérieur à $500$ est $501$.

L'atelier doit vendre au moins $501$ sacs par mois. À $500$ sacs, le résultat est nul : c'est le seuil de rentabilité du chapitre 4, pas encore un bénéfice. Ici, la différence entre $>$ et $\geq$ change la réponse.
:::

:::finance faits="spy_2025_nb_rendements,spy_2025_min_pct,spy_2025_max_pct"
Un encadrement résume en deux nombres toute une série de données. SPY est un fonds indiciel coté qui réplique le S&P 500 ; on étudie ses rendements journaliers, calculés sur les cours de clôture ajustés des dividendes. En 2025, ses 250 rendements journaliers sont tous compris entre $-5{,}85\,\%$, rendement de la séance du 4 avril 2025, et $10{,}50\,\%$, rendement de la séance du 9 avril 2025, ces deux valeurs étant arrondies au centième de point de pourcentage. Pour toute séance de 2025, le rendement $r$ de SPY, arrondi de la même façon (quatre décimales en écriture décimale), vérifie donc
$$-0{,}0585 \leq r \leq 0{,}1050.$$
Pour les rendements non arrondis, cet encadrement n'est vrai qu'à l'arrondi près : une inégalité tirée de nombres arrondis hérite de leur imprécision.

Exemple fictif : si tu avais détenu, au début d'une séance de 2025, une position de $20\,000$ dollars en SPY, ton gain de la séance aurait été $G = 20\,000\,r$ dollars. On multiplie l'encadrement par $20\,000$, strictement positif, sans changer le sens : $-1\,170 \leq G \leq 2\,100$, à un dollar près à cause de l'arrondi de $r$, puisque $20\,000 \times 0{,}00005 = 1$. Sur une séance, la position aurait au pire perdu environ $1\,170$ dollars et au mieux gagné environ $2\,100$ dollars.

Cet encadrement décrit le passé et rien d'autre. Rien n'empêche une séance future de sortir de l'intervalle, et les deux extrêmes de 2025 sont survenus à cinq jours d'intervalle, en avril : les fortes variations arrivent souvent groupées. Un gestionnaire des risques ne prend donc jamais le pire jour observé pour la pire perte possible.
:::

:::finance sans_donnees="exemple fictif : comparer deux grilles de frais de courtage"
Exemple fictif. Deux courtiers facturent un ordre de bourse de montant $m$ EUR de deux façons :

- le courtier A prend $2$ EUR fixes plus $0{,}1\,\%$ du montant, soit $2 + 0{,}001\,m$ EUR ;
- le courtier B prend $0{,}5\,\%$ du montant, sans partie fixe, soit $0{,}005\,m$ EUR.

Le courtier A est strictement moins cher quand $2 + 0{,}001\,m < 0{,}005\,m$. On soustrait $0{,}001\,m$ aux deux membres : $2 < 0{,}004\,m$. On divise par $0{,}004$, strictement positif : $m > 500$. Pour un ordre de plus de $500$ EUR, A est moins cher ; pour un ordre de moins de $500$ EUR, B l'est ; pour un ordre de $500$ EUR exactement, les deux facturent $2{,}50$ EUR.

La structure « partie fixe plus proportion du montant » se retrouve partout en finance : frais de courtage, frais d'un fonds, coûts d'une société de gestion. La partie fixe pèse lourd sur les petits montants et devient négligeable sur les gros : un investisseur qui passe de petits ordres a intérêt à choisir un tarif sans partie fixe.
:::

Le programme suivant calcule les frais des deux courtiers pour quelques montants, avec des fractions exactes, et affiche si A est strictement moins cher.

:::python
```python
from fractions import Fraction

def frais_a(montant):
    return 2 + Fraction(1, 1000) * montant

def frais_b(montant):
    return Fraction(5, 1000) * montant

for montant in [250, 500, 1000, 2000]:
    a, b = frais_a(montant), frais_b(montant)
    print(f"{montant} EUR : A = {float(a):.2f} EUR, B = {float(b):.2f} EUR, A moins cher : {a < b}")
```
```sortie
250 EUR : A = 2.25 EUR, B = 1.25 EUR, A moins cher : False
500 EUR : A = 2.50 EUR, B = 2.50 EUR, A moins cher : False
1000 EUR : A = 3.00 EUR, B = 5.00 EUR, A moins cher : True
2000 EUR : A = 4.00 EUR, B = 10.00 EUR, A moins cher : True
```
:::

:::point id=P6 type=ensemble reponse="[48 ; 55]"
Exemple fictif. Une action vaut $50$ EUR. Un gérant veut que son prix reste dans une fourchette qui va d'une baisse de $4\,\%$ à une hausse de $10\,\%$, bornes incluses. Écris l'ensemble des prix acceptables, en EUR, sous forme d'intervalle.
:::

:::point id=P7 type=nombre reponse="351"
Exemple fictif. Une activité a $4\,200$ EUR de coûts fixes par mois ; elle vend chaque unité $30$ EUR, et chaque unité lui coûte $18$ EUR. Quel est le plus petit nombre d'unités à vendre dans le mois pour que le résultat soit strictement positif ? Donne un entier.
:::

## Ce qu'il faut retenir {#S5}

:::resume
- $a < b$ signifie $b - a > 0$ : comparer deux réels, c'est étudier le signe de leur différence.
- Un intervalle décrit tous les réels compris entre deux bornes : crochet fermé pour une borne incluse (inégalité large), crochet ouvert pour une borne exclue (inégalité stricte), et toujours ouvert du côté de $-\infty$ ou de $+\infty$.
- « et » correspond à l'intersection $\cap$, « ou » à la réunion $\cup$.
- Ajouter ou soustraire un même nombre conserve le sens d'une inégalité ; multiplier ou diviser par un nombre strictement positif le conserve ; multiplier ou diviser par un nombre strictement négatif le renverse.
- On peut ajouter membre à membre deux inégalités de même sens ; on ne peut pas les soustraire.
- Pour $a \neq 0$, $ax + b$ s'annule en $-\dfrac{b}{a}$, a le signe de $a$ à droite de cette valeur et le signe contraire à gauche.
- Résoudre une inéquation du premier degré : développer, regrouper, diviser en surveillant le signe du coefficient, écrire $S$ sous forme d'intervalle, contrôler à la borne.
- En finance : traduire les mots (« au moins », « au plus », « bénéfice ») en symboles, puis tenir compte du contexte (prix strictement positif, quantité entière) ; un encadrement tiré du passé ne garantit rien pour l'avenir.
:::

:::references
- [openstax-college-algebra] couvre : les inéquations du premier degré, la notation des intervalles, les inéquations doubles et les règles de calcul sur les inégalités, en anglais ; la notation anglo-saxonne écrit les intervalles avec des parenthèses, (a, b), là où l'on écrit ]a ; b[ en France. À lire après ce chapitre, pas à sa place.
:::

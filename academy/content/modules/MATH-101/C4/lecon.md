## Équations et transformations équivalentes {#S1}

:::presentation
Résoudre une équation, c'est trouver toutes les valeurs d'une inconnue qui rendent une égalité vraie. En finance, c'est le geste qui suit immédiatement le calcul : combien d'unités faut-il vendre pour couvrir ses coûts, à quel prix revendre une action pour ne pas perdre d'argent une fois les frais payés, quel taux annuel constant transforme un capital donné en un autre. Ce chapitre traite deux familles d'équations : les équations du premier degré, qui se ramènent à $ax + b = 0$, et les équations produit, qui se résolvent par la règle du produit nul. Tout repose sur deux règles de transformation et sur une propriété du nombre $0$, que ce chapitre démontre. Ainsi, chaque ligne de tes calculs sera justifiée, et tu sauras pourquoi certaines manipulations, comme diviser par $x$, font perdre des solutions.
:::

:::objectifs
- Vérifier si un nombre est solution d'une équation et transformer une équation en une équation équivalente.
- Résoudre une équation qui se ramène au premier degré, avec des parenthèses ou des fractions, et reconnaître les cas sans solution ou à une infinité de solutions.
- Énoncer, démontrer et appliquer la règle du produit nul, et se ramener à une équation produit en factorisant.
- Mettre en équation un problème financier simple (seuil de rentabilité, prix de revente après frais, taux annuel constant) et interpréter la solution dans son contexte.
:::

Une équation pose une question : pour quelles valeurs de l'inconnue cette égalité est-elle vraie ? La lettre $x$ ne désigne pas un nombre connu ; elle marque la place d'un nombre que l'on cherche. Avant d'apprendre à résoudre, il faut fixer le vocabulaire, car toute la suite en dépend.

:::definition id=def-equation titre="Équation, solution, ensemble des solutions"
Une équation d'inconnue $x$ est une égalité entre deux expressions qui dépendent de $x$, appelées ses membres. Dans $3x - 5 = x + 1$, le membre de gauche est $3x - 5$ et le membre de droite est $x + 1$.

- Un réel $s$ est une solution de l'équation si l'égalité obtenue en remplaçant $x$ par $s$ est vraie.
- Résoudre l'équation dans $\mathbb{R}$, c'est déterminer toutes ses solutions réelles. Leur ensemble est noté $S$.
:::

Pour savoir si un nombre est solution, on calcule séparément les deux membres. Pour $x = 3$ : $3 \times 3 - 5 = 4$ et $3 + 1 = 4$ ; les deux membres sont égaux, donc $3$ est solution. Pour $x = 2$ : $3 \times 2 - 5 = 1$ et $2 + 1 = 3$ ; comme $1 \neq 3$, le nombre $2$ n'est pas solution.

On écrit l'ensemble des solutions entre accolades, en séparant les éléments par un point-virgule et en les rangeant dans l'ordre croissant : $S = \{3\}$, $S = \{-5 ; 2\}$. Une équation peut n'avoir aucune solution : on écrit alors $S = \varnothing$, l'ensemble vide. Elle peut aussi être vraie pour tout réel : $S = \mathbb{R}$. Dans l'application, tu taperas ces réponses `{3}`, `{-5 ; 2}`, `vide` et `R`, avec un point pour un décimal seul (`{1.5}`) et une barre pour les fractions (`{2/3}`).

Résoudre une équation, c'est la remplacer par des équations de plus en plus simples, sans jamais changer l'ensemble des solutions, jusqu'à une équation dont on lit directement les solutions. Le mot clé est « équivalente ».

:::definition id=def-equivalentes titre="Équations équivalentes"
Deux équations sont équivalentes si elles ont exactement le même ensemble de solutions. On écrit le symbole $\iff$, qui se lit « équivaut à », entre deux équations équivalentes.
:::

:::propriete id=prop-transformations titre="Transformations qui conservent les solutions"
Soit une équation $A = B$, où $A$ et $B$ sont des expressions de $x$.

1. Si $C$ est un réel, ou une expression de $x$ définie pour tout réel $x$ : $A = B \iff A + C = B + C$. On peut ajouter ou soustraire une même quantité aux deux membres.
2. Si $k$ est un réel non nul : $A = B \iff k A = k B$. On peut multiplier ou diviser les deux membres par un même réel non nul.
:::

:::demonstration de=prop-transformations
**Idée.** Deux équations sont équivalentes si toute solution de l'une est solution de l'autre, et réciproquement. Il suffit donc de raisonner sur un réel $s$ quelconque : une fois $x$ remplacé par $s$, les membres deviennent de simples nombres. Chaque transformation se défait par une transformation du même type (ajouter $-C$ défait l'ajout de $C$ ; multiplier par $\dfrac{1}{k}$ défait la multiplication par $k$) : c'est pour cela qu'elle ne fait ni perdre ni gagner de solution.

1. Soit $s$ un réel. Note $a$, $b$ et $c$ les nombres obtenus en remplaçant $x$ par $s$ dans $A$, $B$ et $C$.
2. Règle 1, sens direct : si $a = b$, alors $a + c = b + c$, car on ajoute le même nombre à deux nombres égaux.
3. Règle 1, réciproque : si $a + c = b + c$, on ajoute $-c$ à ces deux nombres égaux : $a + c - c = b + c - c$, c'est-à-dire $a = b$.
4. Règle 2, sens direct : si $a = b$, alors $k a = k b$.
5. Règle 2, réciproque : si $k a = k b$, on multiplie par $\dfrac{1}{k}$, qui existe car $k \neq 0$ : $\dfrac{1}{k}(k a) = \dfrac{1}{k}(k b)$. Par associativité, $\dfrac{1}{k}(k a) = \left(\dfrac{1}{k} \times k\right) a = 1 \times a = a$, et de même à droite. Donc $a = b$.
6. Ainsi, pour tout réel $s$ : $s$ est solution de $A = B$ si et seulement si $s$ est solution de $A + C = B + C$, et si et seulement si $s$ est solution de $k A = k B$. Les ensembles de solutions sont égaux.
7. La condition $k \neq 0$ est indispensable, car l'étape 5 utilise l'inverse de $k$. Avec $k = 0$, l'équation $x = 1$, dont l'ensemble des solutions est $\{1\}$, deviendrait $0 \times x = 0 \times 1$, c'est-à-dire $0 = 0$, vraie pour tout réel : on aurait gagné une infinité de fausses solutions.
:::

La règle 1 justifie le geste que l'on décrit souvent par « faire passer un terme de l'autre côté en changeant son signe » : passer de $2x + 7 = 15$ à $2x = 15 - 7$, c'est soustraire $7$ aux deux membres. Pense plutôt « j'ajoute ou je retire la même chose des deux côtés » que « je fais passer » : la recette fait oublier les parenthèses et les signes, la règle non.

:::attention
La règle 2 ne parle que de multiplier par un réel non nul. Multiplier ou diviser les deux membres par une expression qui contient $x$ n'est pas une transformation équivalente en général, car cette expression peut valoir $0$ pour certaines valeurs de $x$. Par exemple, diviser les deux membres de $x^2 = 3x$ par $x$ donne $x = 3$ et fait perdre la solution $0$, puisque $0^2 = 0 = 3 \times 0$. La bonne méthode est donnée dans la section *Équations produit*.
:::

:::point id=P1 type=nombre reponse="5"
Pour quelle valeur du réel $c$ le nombre $2$ est-il solution de l'équation $3x + c = 11$ ? Donne un entier.
:::

## Équations du premier degré {#S2}

Les équations les plus fréquentes, en mathématiques comme en finance, ne contiennent l'inconnue qu'à la puissance $1$ : pas de $x^2$, pas de $x$ au dénominateur. Elles se résolvent toutes de la même façon.

:::definition id=def-premier-degre titre="Équation du premier degré"
Une équation du premier degré d'inconnue $x$ est une équation qui, après développement et réduction de ses membres, puis regroupement de tous les termes dans le membre de gauche, s'écrit
$$ax + b = 0,$$
où $a$ et $b$ sont des réels fixés, avec $a \neq 0$. Le réel $a$ est le coefficient de $x$ et $b$ est le terme constant.
:::

Par exemple, $3x - 5 = x + 1$ est du premier degré : en soustrayant $x + 1$ aux deux membres, elle devient $2x - 6 = 0$, avec $a = 2$ et $b = -6$. L'équation $x(x + 1) = x^2 + 5$ l'est aussi, ce qui ne se voit qu'après développement : $x^2 + x = x^2 + 5$, puis, en soustrayant $x^2 + 5$ aux deux membres, $x - 5 = 0$. En revanche, $x^2 = 4x$ ne l'est pas : le terme $x^2$ ne disparaît pas.

:::propriete id=prop-premier-degre titre="Solution d'une équation du premier degré"
Soit $a$ et $b$ deux réels avec $a \neq 0$. L'équation $ax + b = 0$ a une solution et une seule :
$$x = -\dfrac{b}{a}.$$
Autrement dit, $S = \left\{-\dfrac{b}{a}\right\}$.
:::

:::demonstration de=prop-premier-degre
**Idée.** On isole $x$ avec les deux règles de transformation. Comme chaque étape est une équivalence, on obtient à la fois l'existence de la solution (le nombre trouvé convient) et son unicité (aucun autre nombre ne convient).

1. On soustrait $b$ aux deux membres (règle 1) : $ax + b = 0 \iff ax = -b$.
2. Comme $a \neq 0$, on multiplie les deux membres par $\dfrac{1}{a}$ (règle 2) : $ax = -b \iff \dfrac{1}{a} \times ax = \dfrac{1}{a} \times (-b)$.
3. À gauche, $\dfrac{1}{a} \times ax = \left(\dfrac{1}{a} \times a\right) x = 1 \times x = x$. À droite, $\dfrac{1}{a} \times (-b) = -\dfrac{b}{a}$. Donc $ax + b = 0 \iff x = -\dfrac{b}{a}$.
4. Cette chaîne d'équivalences dit exactement ceci : un réel $s$ est solution si et seulement si $s = -\dfrac{b}{a}$. L'équation a donc une solution, $-\dfrac{b}{a}$, et aucune autre.
5. Contrôle direct : $a \times \left(-\dfrac{b}{a}\right) + b = -b + b = 0$.
:::

Le cas $a = 0$ est exclu de la définition, mais il apparaît souvent en cours de calcul, quand les termes en $x$ s'éliminent. L'équation devient alors $0 \times x + b = 0$, c'est-à-dire $b = 0$, une égalité qui ne dépend plus de $x$ :

- si $b \neq 0$, aucun réel ne la vérifie : $S = \varnothing$. Exemple : $2(x + 3) = 2x + 1 \iff 2x + 6 = 2x + 1 \iff 6 = 1$, ce qui est faux ; donc $S = \varnothing$ ;
- si $b = 0$, tout réel la vérifie : $S = \mathbb{R}$. Exemple : $2(x + 3) = 2x + 6 \iff 6 = 6$, ce qui est vrai quel que soit $x$ ; donc $S = \mathbb{R}$.

:::methode titre="Résoudre une équation qui se ramène au premier degré"
1. S'il y a des fractions, multiplie les deux membres par un dénominateur commun non nul : chaque terme de chaque membre est multiplié.
2. Développe et réduis chaque membre ; un signe $-$ devant une parenthèse change le signe de chacun des termes qu'elle contient.
3. Regroupe les termes en $x$ dans un membre et les constantes dans l'autre, en ajoutant ou en soustrayant la même quantité aux deux membres.
4. Si le coefficient de $x$ n'est pas nul, divise les deux membres par ce coefficient. S'il est nul, conclus $S = \varnothing$ ou $S = \mathbb{R}$ selon que l'égalité restante est fausse ou vraie.
5. Vérifie en remplaçant $x$ par la valeur trouvée dans l'équation de départ, puis écris $S$.
:::

:::exemple titre="Une équation avec des parenthèses"
Résous $4(2x - 3) - (x - 5) = 3x + 9$ et donne l'ensemble des solutions.

--- solution ---

1. On développe le membre de gauche. D'une part, $4(2x - 3) = 8x - 12$. D'autre part, le signe $-$ devant la parenthèse change le signe de chacun de ses termes : $-(x - 5) = -x + 5$. Le membre de gauche vaut donc $8x - 12 - x + 5 = 7x - 7$.
2. L'équation devient $7x - 7 = 3x + 9$.
3. On soustrait $3x$ aux deux membres : $4x - 7 = 9$. On ajoute $7$ aux deux membres : $4x = 16$.
4. On divise les deux membres par $4$, qui n'est pas nul : $x = 4$.
5. Vérification dans l'équation de départ : à gauche, $4(8 - 3) - (4 - 5) = 20 + 1 = 21$ ; à droite, $3 \times 4 + 9 = 21$.

Donc $S = \{4\}$.
:::

:::exemple titre="Une équation avec des fractions"
Résous $\dfrac{x - 1}{3} - \dfrac{2x + 1}{4} = \dfrac{1}{6}$. Donne la solution sous forme d'une fraction irréductible.

--- solution ---

1. Les dénominateurs sont $3$, $4$ et $6$ ; leur plus petit multiple commun est $12$. On multiplie les deux membres par $12$, qui n'est pas nul (règle 2), donc chacun des trois termes :
$$12 \times \dfrac{x - 1}{3} - 12 \times \dfrac{2x + 1}{4} = 12 \times \dfrac{1}{6}, \quad \text{soit} \quad 4(x - 1) - 3(2x + 1) = 2.$$
2. On développe, en distribuant le signe $-$ sur les deux termes de $2x + 1$ : $4x - 4 - 6x - 3 = 2$, soit $-2x - 7 = 2$.
3. On ajoute $7$ aux deux membres : $-2x = 9$.
4. On divise les deux membres par $-2$, qui n'est pas nul : $x = \dfrac{9}{-2} = -\dfrac{9}{2}$.
5. Vérification : $x - 1 = -\dfrac{11}{2}$, donc $\dfrac{x - 1}{3} = -\dfrac{11}{6}$ ; $2x + 1 = -8$, donc $\dfrac{2x + 1}{4} = -2$. Le membre de gauche vaut $-\dfrac{11}{6} + 2 = -\dfrac{11}{6} + \dfrac{12}{6} = \dfrac{1}{6}$.

Donc $S = \left\{-\dfrac{9}{2}\right\}$.
:::

:::attention
Trois erreurs reviennent sans cesse dans ce type de calcul :

- le signe $-$ placé devant une fraction porte sur tout son numérateur : $-3(2x + 1) = -6x - 3$, et non $-6x + 3$ ;
- multiplier les deux membres par $12$, c'est multiplier tous les termes, y compris celui du membre de droite : $12 \times \dfrac{1}{6} = 2$, et l'on ne garde pas $\dfrac{1}{6}$ ;
- pour passer de $-2x = 9$ à $x$, on divise par $-2$ ; ajouter $2$, ou diviser par $2$ en oubliant le signe, donne un résultat faux.
:::

Une calculatrice qui travaille avec des nombres décimaux arrondit $\dfrac{1}{6}$. Python peut au contraire calculer exactement avec des fractions, grâce au module `fractions` de la bibliothèque standard. Le programme suivant vérifie la solution de l'exemple précédent sans aucune erreur d'arrondi : tu pourras l'exécuter dès que Python sera installé (module INFO-101).

:::python
```python
from fractions import Fraction

x = Fraction(-9, 2)
gauche = (x - 1) / 3 - (2 * x + 1) / 4
print(f"Membre de gauche pour x = {x} : {gauche}")
print(f"Égal à 1/6 : {gauche == Fraction(1, 6)}")
```
```sortie
Membre de gauche pour x = -9/2 : 1/6
Égal à 1/6 : True
```
:::

:::point id=P2 type=fraction reponse="13/5"
Résous $3(x - 2) = 7 - 2x$. Donne la solution sous forme d'une fraction irréductible, écrite p/q.
:::

:::point id=P3 type=ensemble reponse="vide"
Résous $3(x + 2) = 3x + 5$. Donne l'ensemble des solutions : tape `vide` si l'équation n'en a aucune, `R` si tout réel est solution.
:::

## Équations produit {#S3}

La méthode de la section *Équations du premier degré* ne suffit plus dès que $x^2$ apparaît. Pour résoudre $x^2 = 5x$, on ne peut pas isoler $x$ en ajoutant des quantités et en multipliant par des constantes. L'idée est différente : on ramène tout dans un membre, on factorise, puis on utilise une propriété particulière du nombre $0$.

:::propriete id=prop-produit-nul titre="Règle du produit nul"
Pour tous réels $A$ et $B$ :
$$A \times B = 0 \iff A = 0 \text{ ou } B = 0.$$
Un produit de deux facteurs est nul si et seulement si l'un au moins des facteurs est nul. Le « ou » est inclusif : les deux facteurs peuvent être nuls en même temps.
:::

:::demonstration de=prop-produit-nul
**Idée.** Une équivalence se démontre dans les deux sens. Si un facteur est nul, le produit est nul : c'est une propriété du nombre $0$, que l'on tire de la distributivité. Réciproquement, si le produit est nul et que $A$ ne l'est pas, on peut multiplier par l'inverse de $A$ : cela force $B$ à être nul.

*Premier sens : si $A = 0$ ou $B = 0$, alors $A \times B = 0$.*

1. Montrons d'abord que $0 \times B = 0$ pour tout réel $B$. Comme $0 = 0 + 0$, la distributivité donne $0 \times B = (0 + 0) \times B = 0 \times B + 0 \times B$.
2. On soustrait $0 \times B$ aux deux membres de cette égalité : $0 = 0 \times B$.
3. Si $A = 0$, alors $A \times B = 0 \times B = 0$. Si $B = 0$, alors $A \times B = A \times 0 = 0 \times A = 0$, par commutativité.

*Second sens : si $A \times B = 0$, alors $A = 0$ ou $B = 0$.*

4. Supposons $A \times B = 0$. Ou bien $A = 0$, et la conclusion est vraie ; ou bien $A \neq 0$, et il reste à montrer que $B = 0$.
5. Si $A \neq 0$, le réel $A$ possède un inverse $\dfrac{1}{A}$ (chapitre 1). On multiplie les deux membres de $A \times B = 0$ par $\dfrac{1}{A}$ : $\dfrac{1}{A} \times (A \times B) = \dfrac{1}{A} \times 0$.
6. À gauche, par associativité, $\dfrac{1}{A} \times (A \times B) = \left(\dfrac{1}{A} \times A\right) \times B = 1 \times B = B$. À droite, $\dfrac{1}{A} \times 0 = 0$ d'après l'étape 1. Donc $B = 0$.
7. Dans tous les cas, $A = 0$ ou $B = 0$.
:::

En appliquant la règle deux fois, on l'étend à trois facteurs ou plus : $A \times B \times C = 0$ si et seulement si l'un au moins des facteurs $A$, $B$, $C$ est nul.

:::definition id=def-equation-produit titre="Équation produit"
Une équation produit est une équation de la forme $A \times B = 0$, où $A$ et $B$ sont des expressions de $x$. Lorsque $A$ et $B$ sont du premier degré, par exemple $(ax + b)(cx + d) = 0$ avec $a \neq 0$ et $c \neq 0$, la règle du produit nul la remplace par deux équations du premier degré : $ax + b = 0$ ou $cx + d = 0$.
:::

Les solutions d'une équation produit sont donc les solutions des équations obtenues avec chaque facteur, réunies dans un même ensemble : $S = \left\{-\dfrac{b}{a} ; -\dfrac{d}{c}\right\}$, qui ne contient qu'un élément si ces deux nombres sont égaux.

:::exemple titre="Lire les solutions d'une équation produit"
Résous $(2x - 3)(x + 5) = 0$.

--- solution ---

D'après la règle du produit nul, $(2x - 3)(x + 5) = 0 \iff 2x - 3 = 0$ ou $x + 5 = 0$.

- $2x - 3 = 0 \iff 2x = 3 \iff x = \dfrac{3}{2}$.
- $x + 5 = 0 \iff x = -5$.

Vérification : pour $x = \dfrac{3}{2}$, le premier facteur vaut $0$ ; pour $x = -5$, le second facteur vaut $0$. Dans les deux cas, le produit est nul.

Donc $S = \left\{-5 ; \dfrac{3}{2}\right\}$, les solutions étant rangées dans l'ordre croissant.
:::

:::methode titre="Se ramener à une équation produit"
1. Fais tout passer dans un membre pour obtenir une équation de la forme « expression $= 0$ » (règle 1).
2. Factorise cette expression : facteur commun, ou identité remarquable $a^2 - b^2 = (a - b)(a + b)$ du chapitre 3.
3. Applique la règle du produit nul et résous chaque équation du premier degré obtenue.
4. Écris $S$, avec les solutions dans l'ordre croissant.

Ne divise jamais les deux membres par une expression qui contient $x$ : elle peut être nulle, et tu perdrais la solution correspondante.
:::

:::exemple titre="Ne pas diviser par l'inconnue"
Résous $x^2 = 5x$.

--- solution ---

Erreur classique : diviser les deux membres par $x$, ce qui donne $x = 5$. Cette division suppose $x \neq 0$, ce que l'on ne sait pas ; elle fait perdre la solution $0$, puisque $0^2 = 0$ et $5 \times 0 = 0$.

Résolution correcte :

1. On soustrait $5x$ aux deux membres : $x^2 - 5x = 0$.
2. On factorise par le facteur commun $x$ : $x(x - 5) = 0$.
3. Règle du produit nul : $x = 0$ ou $x - 5 = 0$, c'est-à-dire $x = 0$ ou $x = 5$.

Donc $S = \{0 ; 5\}$.
:::

Au chapitre 2, tu as établi que l'équation $x^2 = k$ a deux solutions, $-\sqrt{k}$ et $\sqrt{k}$, si $k > 0$, une seule, $0$, si $k = 0$, et aucune si $k < 0$. La règle du produit nul permet de traiter de la même façon le carré d'une expression quelconque, ce qui sert dès qu'un taux s'applique deux fois.

:::propriete id=prop-carre-expression titre="Carré d'une expression égal à un nombre positif"
Soit $A$ une expression de $x$ et $k$ un réel strictement positif. Alors
$$A^2 = k \iff A = \sqrt{k} \text{ ou } A = -\sqrt{k}.$$
:::

:::demonstration de=prop-carre-expression
**Idée.** On écrit $k$ comme un carré pour faire apparaître une différence de deux carrés, que l'on factorise avec une identité remarquable ; la règle du produit nul conclut.

1. Par définition (chapitre 2), $\sqrt{k}$ est le réel positif dont le carré vaut $k$ : $k = \left(\sqrt{k}\right)^2$. Donc $A^2 = k \iff A^2 - \left(\sqrt{k}\right)^2 = 0$ (règle 1).
2. L'identité $a^2 - b^2 = (a - b)(a + b)$, appliquée à $a = A$ et $b = \sqrt{k}$, donne $A^2 - \left(\sqrt{k}\right)^2 = \left(A - \sqrt{k}\right)\left(A + \sqrt{k}\right)$.
3. Par la règle du produit nul, $\left(A - \sqrt{k}\right)\left(A + \sqrt{k}\right) = 0 \iff A - \sqrt{k} = 0$ ou $A + \sqrt{k} = 0$.
4. On ajoute $\sqrt{k}$ aux deux membres de la première équation et on soustrait $\sqrt{k}$ aux deux membres de la seconde : $A = \sqrt{k}$ ou $A = -\sqrt{k}$.
:::

:::exemple titre="Une identité remarquable pour factoriser"
Résous $(x + 1)^2 = 9$.

--- solution ---

1. On fait tout passer à gauche et on écrit $9 = 3^2$ : $(x + 1)^2 - 3^2 = 0$.
2. On factorise avec $a^2 - b^2 = (a - b)(a + b)$, où $a = x + 1$ et $b = 3$ : $\big((x + 1) - 3\big)\big((x + 1) + 3\big) = 0$, soit $(x - 2)(x + 4) = 0$.
3. Règle du produit nul : $x - 2 = 0$ ou $x + 4 = 0$, c'est-à-dire $x = 2$ ou $x = -4$.
4. Vérification : $(2 + 1)^2 = 9$ et $(-4 + 1)^2 = (-3)^2 = 9$.

Donc $S = \{-4 ; 2\}$. Écrire seulement $x + 1 = 3$ aurait fait perdre la solution $-4$, qui vient de $x + 1 = -3$. Développer le carré n'aide pas non plus : on obtiendrait $x^2 + 2x - 8 = 0$, qui n'est pas du premier degré.
:::

:::attention
La règle du produit nul ne vaut que pour $0$. De $(x - 1)(x - 2) = 2$, on ne peut pas déduire « $x - 1 = 2$ ou $x - 2 = 2$ » : pour $x = 4$, le produit vaut $3 \times 2 = 6$, et non $2$. Un produit peut valoir $2$ d'une infinité de façons ($1 \times 2$, $4 \times 0{,}5$, et ainsi de suite), alors qu'il ne vaut $0$ que si l'un de ses facteurs est nul. Il faut d'abord se ramener à une équation de la forme « expression $= 0$ » : $(x - 1)(x - 2) - 2 = x^2 - 3x = x(x - 3)$, donc l'équation équivaut à $x(x - 3) = 0$, et $S = \{0 ; 3\}$.
:::

:::point id=P4 type=ensemble reponse="{-7/2 ; 2}"
Résous $(3x - 6)(2x + 7) = 0$. Écris l'ensemble des solutions entre accolades, avec « ; » entre les éléments et une fraction écrite p/q.
:::

:::point id=P5 type=ensemble reponse="{0 ; 7}"
Résous $x^2 = 7x$. Écris l'ensemble des solutions entre accolades, avec « ; » entre les éléments.
:::

## Mettre un problème financier en équation {#S4}

Dans un problème réel, la difficulté n'est presque jamais la résolution : c'est la traduction de la situation en équation. Une méthode systématique évite les erreurs d'interprétation.

:::methode titre="Mettre un problème en équation"
1. Choisis l'inconnue et écris ce qu'elle représente, avec son unité : par exemple, « $q$ : nombre d'unités vendues par mois ».
2. Exprime chaque grandeur de l'énoncé en fonction de l'inconnue.
3. Écris l'égalité que l'énoncé impose.
4. Résous l'équation.
5. Vérifie que la solution a un sens dans le contexte (signe, nombre entier, ordre de grandeur) et réponds par une phrase, avec l'unité.
:::

:::definition id=def-seuil titre="Seuil de rentabilité"
Une activité supporte des coûts fixes $F$, qui ne dépendent pas de la quantité vendue (loyer, salaires), et un coût variable $v$ par unité vendue ; elle vend chaque unité au prix $p$. Pour une quantité vendue $q$ :

- les recettes, ou chiffre d'affaires, valent $p\,q$ ;
- les coûts totaux valent $F + v\,q$ ;
- le résultat vaut $p\,q - (F + v\,q)$.

Le seuil de rentabilité, appelé aussi point mort, est la quantité pour laquelle le résultat est nul, c'est-à-dire pour laquelle les recettes égalent exactement les coûts totaux.
:::

Si $p > v$, le seuil est la solution de l'équation du premier degré $p\,q = F + v\,q$. On soustrait $v\,q$ aux deux membres : $(p - v)\,q = F$. On divise par $p - v$, qui est strictement positif : $q = \dfrac{F}{p - v}$. La différence $p - v$ est ce que chaque unité vendue apporte pour couvrir les coûts fixes, la marge sur coût variable unitaire : le seuil est le nombre de fois qu'il faut encaisser cette marge pour couvrir $F$.

:::exemple titre="Seuil de rentabilité d'une activité"
Exemple fictif. Une petite société vend une formation en ligne $50$ EUR l'unité. Chaque vente lui coûte $35$ EUR (plateforme, paiement, assistance) et ses coûts fixes s'élèvent à $12\,000$ EUR par mois. Combien de formations doit-elle vendre chaque mois pour atteindre son seuil de rentabilité ?

--- solution ---

1. Inconnue : $q$, le nombre de formations vendues par mois.
2. Recettes : $50\,q$ EUR. Coûts totaux : $12\,000 + 35\,q$ EUR.
3. Au seuil, recettes et coûts sont égaux : $50\,q = 12\,000 + 35\,q$.
4. On soustrait $35\,q$ aux deux membres : $15\,q = 12\,000$. On divise par $15$ : $q = 800$.
5. Vérification : recettes $50 \times 800 = 40\,000$ EUR ; coûts $12\,000 + 35 \times 800 = 12\,000 + 28\,000 = 40\,000$ EUR.

La société doit vendre $800$ formations par mois. En dessous, elle perd de l'argent ; au-dessus, chaque formation supplémentaire augmente son résultat de $15$ EUR.
:::

Le programme suivant calcule ce seuil exactement, puis le résultat pour trois quantités : on voit le signe du résultat changer au seuil.

:::python
```python
from fractions import Fraction

prix, cout_variable, couts_fixes = Fraction(50), Fraction(35), Fraction(12000)
seuil = couts_fixes / (prix - cout_variable)
print(f"Seuil de rentabilité : {seuil} unités")
for q in [600, 800, 1000]:
    resultat = prix * q - (couts_fixes + cout_variable * q)
    print(f"q = {q} : résultat = {resultat} EUR")
```
```sortie
Seuil de rentabilité : 800 unités
q = 600 : résultat = -3000 EUR
q = 800 : résultat = 0 EUR
q = 1000 : résultat = 3000 EUR
```
:::

:::finance sans_donnees="exemple fictif : point mort d'une société de gestion"
Exemple fictif. Tu lances une société de gestion qui gère un fonds. Elle se rémunère par des frais de gestion égaux à $1{,}5\,\%$ par an des encours, c'est-à-dire des sommes que les investisseurs lui confient. Ses coûts fixes annuels (salaires, données de marché, conformité réglementaire, commissaire aux comptes) s'élèvent à $450\,000$ EUR ; on néglige les autres coûts.

Si $A$ désigne les encours en EUR, les frais rapportent $0{,}015\,A$ EUR par an. Le point mort vérifie donc l'équation du premier degré $0{,}015\,A = 450\,000$, d'où $A = \dfrac{450\,000}{0{,}015} = 30\,000\,000$ : il faut gérer $30$ millions d'euros pour couvrir les coûts fixes. Si la concurrence impose des frais de $1\,\%$, le point mort devient $\dfrac{450\,000}{0{,}01} = 45\,000\,000$, soit $45$ millions d'euros, $50\,\%$ de plus : à coûts fixes donnés, le point mort est inversement proportionnel au taux de frais.

C'est pour cette raison qu'un fonds qui démarre doit lever des capitaux rapidement : en dessous de son point mort, la société de gestion perd de l'argent chaque année, quelle que soit la qualité de sa gestion. Tu retrouveras ce calcul, avec la commission de performance, dans les modules consacrés aux hedge funds.
:::

:::exemple titre="Prix de revente qui couvre les frais"
Exemple fictif. Tu achètes $200$ actions au prix de $45$ EUR. Ton courtier facture $10$ EUR de frais fixes par ordre, à l'achat comme à la vente. À quel prix minimal par action dois-tu revendre pour ne pas perdre d'argent ?

--- solution ---

1. Inconnue : $p$, le prix de revente d'une action, en EUR.
2. L'achat te coûte $200 \times 45 + 10 = 9\,010$ EUR. La vente te rapporte $200\,p - 10$ EUR, une fois les frais de vente payés.
3. Tu ne perds pas d'argent dès que la vente rapporte au moins ce que l'achat a coûté. Le prix minimal vérifie donc $200\,p - 10 = 9\,010$.
4. On ajoute $10$ aux deux membres : $200\,p = 9\,020$. On divise par $200$ : $p = 45{,}10$.
5. Vérification : $200 \times 45{,}10 - 10 = 9\,020 - 10 = 9\,010$.

Il faut revendre au moins $45{,}10$ EUR par action : le cours doit monter de $0{,}10$ EUR, soit environ $0{,}22\,\%$, simplement pour payer les deux ordres. Compter les frais une seule fois donnerait $45{,}05$ EUR, un prix auquel tu perdrais encore $10$ EUR.
:::

Les mêmes règles permettent d'isoler une lettre dans une formule, à condition de ne diviser que par une quantité non nulle. Si une valeur $V_0 \neq 0$ devient $V_1$, le taux de variation $t$ vérifie $V_1 = V_0\,(1 + t)$. On divise par $V_0$ : $1 + t = \dfrac{V_1}{V_0}$, puis on soustrait $1$ : $t = \dfrac{V_1}{V_0} - 1$. C'est la formule du taux de variation du chapitre 1, retrouvée comme la solution d'une équation du premier degré d'inconnue $t$.

:::finance faits="sp500_fin_2024,sp500_fin_2025,sp500_var_2025_pct"
Le S&P 500, indice de prix de 500 grandes entreprises cotées aux États-Unis, a clôturé à 5 881,63 points le 31 décembre 2024 et à 6 845,50 points le 31 décembre 2025. Son taux de variation $t$ sur l'année 2025 est la solution de l'équation du premier degré
$$5\,881{,}63 \times (1 + t) = 6\,845{,}50.$$
On divise par $5\,881{,}63$, qui n'est pas nul : $1 + t = \dfrac{6\,845{,}50}{5\,881{,}63}$, donc $t = \dfrac{6\,845{,}50}{5\,881{,}63} - 1 \approx 0{,}1639$. L'indice a progressé de 16,39 % en 2025. Ce chiffre décrit le passé : il ne dit rien de l'évolution future de l'indice.
:::

Une équation produit apparaît dès qu'un même taux s'applique deux fois de suite.

:::exemple titre="Un taux annuel constant sur deux ans"
Exemple fictif. Un placement de $10\,000$ EUR vaut $11\,025$ EUR au bout de deux ans, avec le même taux de variation annuel $t$ chaque année. Calcule $t$.

--- solution ---

1. Inconnue : $t$, le taux annuel, en écriture décimale. Après un an, le placement vaut $10\,000\,(1 + t)$ EUR ; après deux ans, $10\,000\,(1 + t)^2$ EUR, car les coefficients multiplicateurs se multiplient (chapitre 1).
2. Équation : $10\,000\,(1 + t)^2 = 11\,025$. On divise par $10\,000$ : $(1 + t)^2 = 1{,}1025$.
3. Or $1{,}1025 = 1{,}05^2$. On se ramène à une équation produit : $(1 + t)^2 - 1{,}05^2 = 0 \iff (1 + t - 1{,}05)(1 + t + 1{,}05) = 0 \iff (t - 0{,}05)(t + 2{,}05) = 0$.
4. Règle du produit nul : $t = 0{,}05$ ou $t = -2{,}05$.
5. Sens dans le contexte : $t = -2{,}05$ donnerait un coefficient multiplicateur $1 + t = -1{,}05$, donc une valeur négative au bout d'un an, ce qui est impossible pour un placement. On rejette cette solution.

Le taux annuel est $t = 0{,}05$, soit $5\,\%$ par an. L'équation avait deux solutions, mais une seule a un sens financier : c'est l'étape 5 de la méthode qui permet de trancher.
:::

:::point id=P6 type=nombre reponse="700"
Exemple fictif. Une activité a $6\,300$ EUR de coûts fixes par mois ; elle vend chaque unité $30$ EUR, et chaque unité lui coûte $21$ EUR. Quel est son seuil de rentabilité, en nombre d'unités vendues par mois ?
:::

## Ce qu'il faut retenir {#S5}

:::resume
- Une solution d'une équation est un nombre qui rend l'égalité vraie ; résoudre, c'est trouver toutes les solutions et les réunir dans l'ensemble $S$.
- On obtient une équation équivalente en ajoutant une même quantité aux deux membres, ou en les multipliant par un même réel non nul ; jamais en divisant par une expression qui peut être nulle.
- Si $a \neq 0$, l'équation $ax + b = 0$ a une unique solution, $x = -\dfrac{b}{a}$. Si les termes en $x$ s'éliminent, $S = \varnothing$ ou $S = \mathbb{R}$.
- Règle du produit nul : $A \times B = 0 \iff A = 0 \text{ ou } B = 0$. Pour s'en servir : tout dans un membre, factoriser, puis résoudre l'équation donnée par chaque facteur.
- Pour $k > 0$ : $A^2 = k \iff A = \sqrt{k} \text{ ou } A = -\sqrt{k}$ ; on ne perd pas la solution négative.
- En finance : seuil de rentabilité $q = \dfrac{F}{p - v}$ ; une solution n'est retenue que si elle a un sens dans le contexte (quantité positive, coefficient multiplicateur $1 + t$ positif).
:::

:::references
- [openstax-college-algebra] couvre : les équations du premier degré à une inconnue, la mise en équation de problèmes concrets et la résolution d'équations par factorisation à l'aide de la propriété du produit nul, en anglais ; à lire après ce chapitre, pas à sa place.
- [vernimmen] couvre : le point mort d'une entreprise et son lien avec la répartition de ses coûts entre coûts fixes et coûts variables, en français ; à garder pour les modules d'analyse financière.
:::

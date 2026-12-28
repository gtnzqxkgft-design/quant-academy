## Le vote qui tourne en rond {#S1}

:::presentation
Tout ranger, tout classer : on croit que c'est une question de temps. C'est d'abord une question de mots. Certaines ressemblances permettent de faire des tiroirs, d'autres se contredisent. Certaines comparaisons donnent un meilleur, d'autres laissent plusieurs premiers, ou aucun. Dans ce chapitre, tu apprends à faire la différence, avec trois contrôles et quelques preuves courtes.
:::

:::objectifs
- Dire si une relation est réflexive, symétrique, transitive, et montrer le cas qui la casse.
- Prouver une relation d'équivalence et donner ses classes.
- Passer d'une relation d'équivalence à une partition, et d'une application à des tiroirs.
- Reconnaître un ordre, total ou partiel, et trier des projets avec deux critères.
- Trouver un plus grand élément, ou prouver qu'il n'y en a pas.
:::

La fondation, ses projets, ses fonds, la balance et le client de ce chapitre sont des exemples fictifs.

Trois administrateurs classent trois projets. Le premier : A, B, C. Le deuxième : B, C, A. Le troisième : C, A, B. En duel, A bat B par deux voix contre une, B bat C de même, et C bat A. Aucun projet ne bat les deux autres. Celui qui choisit le premier duel choisit donc le gagnant : il fait attendre son favori.

Pourtant, « plus grand que » ne fait jamais cela avec des nombres. La différence tient en un mot, et ce mot parle de **relations**.

:::definition id=def-proprietes titre="Relation, et trois contrôles"
Une **relation** $\mathcal{R}$ sur un ensemble $E$ dit, pour chaque couple $(x\,; y)$ d'éléments de $E$, si $x$ est en relation avec $y$. On écrit alors $x \, \mathcal{R} \, y$, et on dessine une flèche de $x$ vers $y$.

- $\mathcal{R}$ est **réflexive** si, pour tout $x \in E$, $x \, \mathcal{R} \, x$.
- $\mathcal{R}$ est **symétrique** si, pour tous $x, y \in E$, $x \, \mathcal{R} \, y$ entraîne $y \, \mathcal{R} \, x$.
- $\mathcal{R}$ est **transitive** si, pour tous $x, y, z \in E$, $x \, \mathcal{R} \, y$ et $y \, \mathcal{R} \, z$ entraînent $x \, \mathcal{R} \, z$.
:::

En flèches : chaque élément a sa boucle, chaque aller a son retour, deux flèches qui se suivent ont leur raccourci. « Battre à la majorité » n'est pas transitive. « Avoir une note proche, à un point près » non plus : $5$ est proche de $6$, $6$ de $7$, mais $5$ n'est pas proche de $7$.

Pour prouver qu'une propriété est **fausse**, un seul cas suffit : un élément sans boucle, un aller sans retour, un raccourci absent. Pour prouver qu'elle est vraie, il faut parler d'éléments quelconques.

:::exemple titre="Trois contrôles sur une relation"
Sur $\mathbb{Z}$, on note $x \, \mathcal{R} \, y$ quand $xy > 0$. Quelles propriétés a-t-elle ?

--- solution ---

1. Réflexive ? Il faudrait $x^2 > 0$ pour tout entier $x$. C'est faux pour $x = 0$ : la relation n'est pas réflexive.
2. Symétrique ? $xy = yx$. Oui.
3. Transitive ? Si $xy > 0$ et $yz > 0$, le produit $xy^2z$ est strictement positif. Comme $y^2 > 0$, on obtient $xz > 0$. Oui.
:::

En physique, une balance qui ne bouge pas sous $1$ g déclare égaux deux lingots voisins, puis deux autres, et ainsi de suite. De proche en proche, elle relie le plus léger au plus lourd. « Égal, d'après la balance » n'est pas transitif : on compare donc chaque pièce au même modèle.

:::point id=P1 type=ensemble forme=numeros reponse="{1 ; 3}"
Parmi ces relations sur $\mathbb{Z}$, lesquelles sont transitives ? Écris les numéros.

1. $x + y$ est pair
2. $x - y$ est impair
3. $x < y$
4. $x \neq y$
:::

## Des tiroirs sans hésiter {#S2}

Douze dossiers scellés sont rangés par pays, dans trois tiroirs. Un treizième arrive. Une machine sait seulement dire « même pays » ou « pays différents ». Faut-il le comparer aux douze ? Non : un dossier par tiroir suffit. S'il est du même pays que l'un, il est du même pays que tous ses voisins. Un occupant parle pour tout son tiroir.

:::definition id=def-equivalence titre="Relation d'équivalence, classe"
Une **relation d'équivalence** est une relation réflexive, symétrique et transitive. On la note souvent $x \sim y$. La **classe** de $x$ est l'ensemble de tous les éléments équivalents à $x$ : $\mathrm{cl}(x) = \{y \in E : y \sim x\}$.
:::

:::exemple titre="Prouver une équivalence"
Montre que, sur $\mathbb{Z}$, « $x - y$ est un multiple de $3$ » est une relation d'équivalence.

--- solution ---

1. Soit $x \in \mathbb{Z}$. $x - x = 3 \times 0$, donc $x \sim x$ : réflexive.
2. Si $x - y = 3k$, avec $k$ entier, alors $y - x = 3 \times (-k)$ : symétrique.
3. Si $x - y = 3k$ et $y - z = 3m$, avec $k$ et $m$ entiers, alors $x - z = 3(k + m)$ : transitive.
:::

La classe de $8$ contient $2$, $5$, $8$, $11$, et aussi $-1$. C'est le même ensemble que la classe de $2$. Une classe n'a pas de nom officiel : chacun de ses éléments peut la désigner. On a $\mathrm{cl}(x) = \mathrm{cl}(y)$ exactement quand $x \sim y$. Cette relation a trois classes : celles de $0$, de $1$ et de $2$.

:::definition id=def-partition titre="Partition"
Une **partition** de $E$ est une famille de parties de $E$ telles que : aucune n'est vide ; deux parties différentes n'ont aucun élément commun ; ensemble, elles contiennent tous les éléments de $E$.
:::

:::propriete id=prop-partition titre="Les classes forment une partition"
Soit $\sim$ une relation d'équivalence sur un ensemble non vide $E$. Ses classes forment une partition de $E$.
:::

:::demonstration de=prop-partition
**Idée.** Deux tiroirs qui ont un élément commun n'en font qu'un.

1. Soit $x \in E$. Par réflexivité, $x \in \mathrm{cl}(x)$. Donc aucune classe n'est vide, et chaque élément est dans une classe.
2. Supposons que $\mathrm{cl}(x)$ et $\mathrm{cl}(y)$ aient un élément commun $z$. Alors $z \sim x$ et $z \sim y$. Par symétrie puis transitivité, $x \sim y$.
3. Soit $t \in \mathrm{cl}(x)$. On a $t \sim x$ et $x \sim y$, donc $t \sim y$ : $t \in \mathrm{cl}(y)$. Ainsi $\mathrm{cl}(x) \subset \mathrm{cl}(y)$.
4. En échangeant $x$ et $y$, on obtient l'autre inclusion : $\mathrm{cl}(x) = \mathrm{cl}(y)$. Deux classes différentes n'ont donc aucun élément commun.
:::

Le chemin inverse existe : à partir d'une partition, « être dans la même partie » est une relation d'équivalence. Donner l'une, c'est donner l'autre.

:::attention
Symétrique et transitive n'entraîne pas réflexive. On lit parfois : « $x \, \mathcal{R} \, y$ donne $y \, \mathcal{R} \, x$, donc $x \, \mathcal{R} \, x$ ». Cette preuve suppose que $x$ est en relation avec quelqu'un. Sur $\{1 ; 2\}$, la relation réduite au couple $(1\,; 1)$ est symétrique et transitive, mais $2$ n'a pas sa boucle.
:::

:::point id=P2 type=ensemble reponse="{4 ; 9 ; 14 ; 19}"
Sur $E = \{1 ; 2 ; \dots ; 20\}$, on note $x \sim y$ quand $x - y$ est un multiple de $5$. Donne la classe de $14$, entre accolades.
:::

## Même étiquette, même tiroir {#S3}

Une machine remplace $x$ par $x^2 - 6x$. Elle donne $-5$ pour $1$ et pour $5$, $-8$ pour $2$ et pour $4$. Rangeons ensemble les nombres qui donnent le même résultat. Rien à vérifier, ou presque : l'égalité des résultats fait tout le travail.

:::propriete id=prop-meme-image titre="Même image : une équivalence, à chaque fois"
Soit $f$ une application de $E$ dans $F$. La relation « $f(x) = f(y)$ » est une relation d'équivalence sur $E$. La classe de $x$ est l'ensemble des antécédents de $f(x)$ : $\mathrm{cl}(x) = f^{-1}(\{f(x)\})$.
:::

:::demonstration de=prop-meme-image
**Idée.** L'égalité passe déjà les trois contrôles.

1. $f(x) = f(x)$ : réflexive.
2. Si $f(x) = f(y)$, alors $f(y) = f(x)$ : symétrique.
3. Si $f(x) = f(y)$ et $f(y) = f(z)$, alors $f(x) = f(z)$ : transitive.
4. $y \sim x$ veut dire $f(y) = f(x)$, c'est-à-dire que $y$ est un antécédent de $f(x)$.
:::

:::exemple titre="Trouver une classe par le calcul"
Sur $\mathbb{R}$, on note $x \sim y$ quand $x^2 - 6x = y^2 - 6y$. Trouve la classe de $10$, puis les classes à un seul élément.

--- solution ---

1. L'égalité s'écrit $x^2 - y^2 - 6(x - y) = 0$, c'est-à-dire $(x - y)(x + y - 6) = 0$.
2. Donc $y = x$ ou $y = 6 - x$. La classe de $x$ est $\{x ; 6 - x\}$.
3. La classe de $10$ est $\{-4 ; 10\}$.
4. $x$ et $6 - x$ sont le même nombre quand $x = 3$ : la classe de $3$ est $\{3\}$, et c'est la seule à un élément.
:::

Pour un informaticien, c'est l'opération « regrouper par ».

:::python
```python
# un tiroir par résultat, vide au début
tiroirs = {}
# x = 0, 1, 2, 3, 4, 5, 6
for x in range(7):
    etiquette = x * x - 6 * x
    # on ouvre ce tiroir s'il n'existe pas, puis on y range x
    tiroirs.setdefault(etiquette, []).append(x)
# le contenu de chaque tiroir, dans l'ordre où ils ont été ouverts
print(list(tiroirs.values()))
```
```sortie
[[0, 6], [1, 5], [2, 4], [3]]
```
:::

Les fractions sont déjà des tiroirs. Entre couples d'entiers strictement positifs, on note $(a\,; b) \sim (c\,; d)$ quand $ad = bc$. Les couples $(1\,; 2)$, $(3\,; 6)$ et $(5\,; 10)$ sont dans la même classe : on l'écrit $\dfrac{1}{2}$.

:::finance sans_donnees="exemple fictif : 400 € à 5 % par an, sans risque ni impôt"
L'argent rapporte $5$ % par an, et les intérêts s'ajoutent au capital. Alors $400$ € aujourd'hui, $420$ € dans un an et $441$ € dans deux ans sont trois promesses équivalentes : elles valent la même somme aujourd'hui. Cette somme, la **valeur actuelle**, est l'étiquette du tiroir.
:::

:::point id=P3 type=nombre reponse="7"
Sur $\mathbb{R}$, on note $x \sim y$ quand $\lvert x - 4 \rvert = \lvert y - 4 \rvert$. Quel autre nombre que $1$ est dans la classe de $1$ ?
:::

## Le meilleur, s'il existe {#S4}

Cinq projets, avec leur coût et le nombre de familles aidées : $2$ M€ et $300$ ; $3$ M€ et $500$ ; $4$ M€ et $450$ ; $5$ M€ et $800$ ; $5$ M€ et $700$. Le deuxième coûte moins que le troisième et aide plus de familles : on dit qu'il le **domine**. Le quatrième domine le cinquième. Les trois autres restent en course, et aucun calcul ne les départage.

:::definition id=def-ordre titre="Relation d'ordre"
Une relation $\mathcal{R}$ sur $E$ est **antisymétrique** si, pour tous $x, y \in E$, $x \, \mathcal{R} \, y$ et $y \, \mathcal{R} \, x$ entraînent $x = y$. Une **relation d'ordre** est une relation réflexive, antisymétrique et transitive.

L'ordre est **total** si, pour tous $x, y \in E$, on a $x \, \mathcal{R} \, y$ ou $y \, \mathcal{R} \, x$. Sinon, il est **partiel** : il existe deux éléments **incomparables**.
:::

$\leq$ est un ordre total sur $\mathbb{R}$. L'inclusion $\subset$ est un ordre sur les parties d'un ensemble $E$ : elle est réflexive, la double inclusion donne l'antisymétrie, et l'on suit un élément pour la transitivité. Dès que $E$ a deux éléments, cet ordre est partiel : $\{1\}$ et $\{2\}$ ne se comparent pas.

:::exemple titre="Dominer, est-ce un ordre ?"
$X$ domine $Y$ quand il coûte au plus autant et aide au moins autant de familles. Est-ce une relation d'ordre ?

--- solution ---

1. Un projet se domine lui-même : réflexive.
2. Si $X$ domine $Y$ et $Y$ domine $Z$, les coûts montent de $X$ à $Z$ et les familles baissent : transitive.
3. Si $X$ et $Y$ se dominent l'un l'autre, ils ont le même coût et aident autant de familles. Ce n'est le même projet que si aucun autre n'a exactement les mêmes données. La réponse est oui pour les cinq projets ci-dessus, et non dès qu'il y a deux projets jumeaux.
:::

:::attention
« Antisymétrique » n'est pas le contraire de « symétrique ». L'égalité est les deux à la fois. Et la relation formée des trois boucles sur $\{1 ; 2 ; 3\}$, plus $1 \to 2$, $2 \to 1$ et $1 \to 3$, n'est ni l'une ni l'autre.
:::

:::finance sans_donnees="exemple fictif : cinq fonds donnés par leur risque et leur gain espéré"
Entre deux placements, on préfère celui qui risque au plus autant et promet au moins autant. C'est la même relation « domine ». Les placements que personne ne domine forment la **frontière efficiente**. Elle dit ce qu'on peut écarter, pas ce qu'il faut choisir.
:::

:::point id=P4 type=ensemble forme=numeros reponse="{1 ; 5}"
On compare les parties de $\{1 ; 2 ; 3 ; 4\}$ avec l'inclusion. Lesquelles sont **incomparables** avec $\{1 ; 2\}$ ? Écris les numéros.

1. $\{1 ; 3\}$
2. $\varnothing$
3. $\{1 ; 2 ; 4\}$
4. $\{1\}$
5. $\{3 ; 4\}$
:::

## Le plus grand qui n'existe pas {#S5}

Un don doit être strictement inférieur à $3$ millions d'euros. Quel est le plus grand don permis ? $2{,}9$ ? Mais $2{,}95$ est permis aussi. À chaque proposition, on peut répondre par le milieu entre elle et $3$ : il est plus grand, et encore permis.

:::definition id=def-plus-grand titre="Majorant, plus grand élément"
Soit $A$ une partie de $\mathbb{R}$. Un nombre $M$ est un **majorant** de $A$ si $x \leq M$ pour tout $x \in A$. $M$ est le **plus grand élément** de $A$ si, de plus, $M \in A$. On définit de même les **minorants** et le **plus petit élément**.
:::

Un plus grand élément est unique, quand il existe : si $M$ et $M'$ conviennent, $M' \leq M$ et $M \leq M'$, donc $M = M'$ par antisymétrie. Mais il peut manquer, même quand il y a des majorants.

:::propriete id=prop-ouvert-en-haut titre="Un intervalle ouvert en haut"
$[0\,; 3[$ a des majorants, mais pas de plus grand élément.
:::

:::demonstration de=prop-ouvert-en-haut
**Idée.** Supposer qu'il existe, et le dépasser sans sortir de l'ensemble.

1. $3$ est un majorant : tout $x \in [0\,; 3[$ vérifie $x < 3$.
2. Supposons que $[0\,; 3[$ ait un plus grand élément $M$. Alors $0 \leq M < 3$.
3. Posons $m = \dfrac{M + 3}{2}$. C'est le milieu de $M$ et de $3$ : $M < m < 3$.
4. Donc $m \in [0\,; 3[$ et $m > M$ : contradiction avec le choix de $M$.
:::

Tout dépend de l'ensemble. En euros et en centimes, le plus gros don strictement inférieur à $3\,000\,000$ € existe : $2\,999\,999{,}99$ €. Un ensemble **fini** et non vide de nombres a un plus grand élément. Et un ensemble infini peut en avoir un : les nombres $\dfrac{1}{n}$, pour $n \geq 1$, ont $1$ pour plus grand élément.

:::point id=P5 type=nombre reponse="7"
Quel est le plus grand élément de l'ensemble des **entiers** $x$ tels que $2x < 15$ ?
:::

## Comme un quant {#S6}

**La pompe à argent.** Un client préfère A à B, B à C et C à A, et paie $1$ € par échange qui l'arrange. On lui propose C contre A, B contre C, A contre B : il a retrouvé A, et il a payé $3$ €. On recommence. Des préférences qui tournent en rond se vident. Sur les marchés de devises, une boucle de trois taux mal alignés permet le même genre de gain : c'est l'**arbitrage triangulaire**.

**Compter les équivalences.** Sur trois éléments, il y a $2^3 = 8$ relations réflexives et symétriques : une paire est reliée, ou non. Pour les équivalences, on compte les partitions : un tiroir de trois, trois façons d'isoler un élément, trois tiroirs. Cela fait $5$.

**Le premier et le deuxième.** Avec huit projets et un ordre total caché, il faut $7$ duels pour connaître le premier : chacun des sept autres doit perdre une fois. Le deuxième n'a perdu que contre le premier. Dans un tournoi à trois tours, il est donc parmi les trois projets battus par le premier : deux duels de plus, $9$ en tout. Tout cela suppose la transitivité.

**Un toit qu'on ne touche pas.** Les nombres $1 - \dfrac{1}{n}$, pour $n \geq 1$, montent vers $1$ sans l'atteindre. $1$ est un majorant, et aucun nombre plus petit n'en est un. Un ensemble majoré a-t-il toujours un plus petit majorant ? Parmi les fractions, non : celles dont le carré est inférieur à $2$ n'en ont pas. Parmi les réels, c'est la question qui ouvre un prochain module.

:::resume
- Réflexive : chaque élément a sa boucle. Symétrique : chaque aller a son retour. Transitive : deux flèches qui se suivent ont leur raccourci.
- Équivalence : les trois à la fois. La classe de $x$ réunit les éléments équivalents à $x$, et chacun d'eux peut la désigner.
- Les classes forment une partition. À l'inverse, une partition donne une équivalence.
- « Avoir la même image par $f$ » est une équivalence, quelle que soit l'application $f$.
- Ordre : réflexif, antisymétrique, transitif. Total si tout se compare, partiel sinon.
- Plus grand élément : un majorant qui est **dans** l'ensemble. Il peut ne pas exister.
:::

:::references
- [exo7-algebre] couvre : relations d'équivalence, classes et partitions ; en français.
- [lehman-mcs] couvre : relations, équivalences et ordres partiels, avec des exemples d'informatique ; en anglais.
:::

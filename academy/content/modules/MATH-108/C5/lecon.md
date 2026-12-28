## Une flèche par colis {#S1}

:::presentation
Un dépôt reçoit des colis, les range dans des casiers, puis les charge dans des camions. Un livreur veut raccourcir les numéros de suivi ; la responsable veut retrouver chaque colis sans ouvrir dix cartons. Derrière leurs disputes, une seule idée : suivre des flèches d'un ensemble vers un autre, puis savoir les remonter. C'est ce que fait toute base de données, tout code secret et tout changement d'unité.
:::

:::objectifs
- Dire si une règle est une application, en regardant son départ et son arrivée.
- Décider si une application est injective, surjective, bijective, et le prouver.
- Trouver l'image d'un ensemble, et son image réciproque.
- Savoir quelles images se croisent sans piège, et pourquoi.
- Composer deux applications dans le bon ordre.
- Trouver une application réciproque et la vérifier dans les deux sens.
:::

Le dépôt, ses colis, ses casiers et ses camions sont des exemples fictifs.

:::definition id=def-application titre="Application, image, antécédent"
Une **application** $f : E \to F$ associe à **chaque** élément $x$ de $E$ **un seul** élément de $F$, noté $f(x)$. $E$ est l'ensemble de **départ**, $F$ l'ensemble d'**arrivée**.

$f(x)$ est l'**image** de $x$. Si $f(x) = y$, on dit que $x$ est **un antécédent** de $y$.
:::

« Fonction » et « application » désignent ici la même chose. On écrit aussi $f : x \mapsto f(x)$, avec une flèche à talon pour les éléments et une flèche simple, $E \to F$, pour les ensembles.

La définition surveille seulement le **départ** : chaque élément de $E$ a une image, et une seule. À l'arrivée, tout est permis. Un élément de $F$ peut avoir un antécédent, plusieurs, ou aucun.

:::exemple titre="Trois règles à contrôler"
Lesquelles sont des applications : $x \mapsto \sqrt{x}$ de $\mathbb{R}$ vers $\mathbb{R}$ ; $n \mapsto n - 1$ de $\mathbb{N}$ vers $\mathbb{N}$ ; $n \mapsto n^2$ de $\mathbb{Z}$ vers $\mathbb{N}$ ?

--- solution ---

1. $-4$ n'a pas de racine carrée réelle : un élément du départ reste sans image. Ce n'est pas une application.
2. $0 - 1 = -1$ n'est pas dans $\mathbb{N}$ : l'image de $0$ sort de l'arrivée annoncée. Ce n'est pas une application.
3. Tout entier a un carré, un seul, et c'est un entier naturel. C'est une application. Que $-3$ et $3$ aient la même image ne la gêne pas.
:::

:::attention
**Une application, c'est trois choses** : un départ, une arrivée, une règle. Changer le départ ou l'arrivée change l'application, même si la formule reste la même.
:::

:::point id=P1 type=ensemble reponse="{-5 ; 5}"
Soit $f : \mathbb{Z} \to \mathbb{Z}$, $f(n) = n^2 - 4$. Quels sont les antécédents de $21$ ? Écris un ensemble, comme `{3 ; 8}`.
:::

## Deux flèches au même endroit, un casier oublié {#S2}

Deux plaintes différentes arrivent au dépôt. « Je ne sais pas quel colis est dans ce casier » : deux flèches arrivent au même endroit. « Ce casier ne sert à personne » : aucune flèche n'y arrive.

:::definition id=def-injective titre="Injective, surjective, bijective"
Soit $f : E \to F$ une application.

- $f$ est **injective** si deux éléments différents ont deux images différentes. Pour tous $x$ et $x'$ dans $E$ : si $f(x) = f(x')$, alors $x = x'$.
- $f$ est **surjective** si chaque élément de $F$ a au moins un antécédent. Pour tout $y \in F$, il existe $x \in E$ tel que $f(x) = y$.
- $f$ est **bijective** si elle est injective et surjective : chaque élément de $F$ a exactement un antécédent.
:::

« Deux éléments différents ont deux images différentes » et « si $f(x) = f(x')$, alors $x = x'$ » sont une phrase et sa contraposée. La seconde commence par une **égalité** : c'est elle qu'on utilise dans une preuve, parce qu'une égalité se calcule.

:::attention
**« Injective » ne veut pas dire « une seule image par élément ».** Cela, toute application le fait. L'injectivité regarde l'arrivée : jamais deux flèches sur le même élément.
:::

:::methode titre="Prouver, ou casser"
1. Prouver l'injectivité : « Soient $x$ et $x'$ dans $E$ tels que $f(x) = f(x')$ », puis arriver à $x = x'$.
2. La casser : donner **deux** éléments différents qui ont la même image.
3. Prouver la surjectivité : « Soit $y$ dans $F$ », puis fabriquer un $x$ **de $E$** tel que $f(x) = y$.
4. La casser : donner **un** élément de $F$ que personne n'atteint.
:::

:::exemple titre="Une même règle, deux verdicts"
$f(x) = 2x + 1$ est-elle bijective de $\mathbb{R}$ vers $\mathbb{R}$ ? Et de $\mathbb{Z}$ vers $\mathbb{Z}$ ?

--- solution ---

1. Injective. Soient $x$ et $x'$ tels que $2x + 1 = 2x' + 1$. Alors $2x = 2x'$, donc $x = x'$. Ce calcul vaut dans $\mathbb{R}$ comme dans $\mathbb{Z}$.
2. Surjective de $\mathbb{R}$ vers $\mathbb{R}$. Soit $y \in \mathbb{R}$. Posons $x = \dfrac{y - 1}{2}$ : c'est un réel, et $2x + 1 = y$.
3. De $\mathbb{Z}$ vers $\mathbb{Z}$, cette fabrication échoue : pour $y = 4$, on trouve $\dfrac{3}{2}$, qui n'est pas un entier. $4$ n'a pas d'antécédent.
4. Donc $f$ est bijective de $\mathbb{R}$ vers $\mathbb{R}$, mais seulement injective de $\mathbb{Z}$ vers $\mathbb{Z}$.
:::

Quand les ensembles sont finis, compter donne une réponse avant même de connaître la règle.

:::propriete id=prop-compter titre="Compter avant de chercher"
Soit $f : E \to F$ une application entre deux ensembles finis.

1. Si $f$ est injective, $F$ a au moins autant d'éléments que $E$.
2. Si $f$ est surjective, $F$ a au plus autant d'éléments que $E$.
3. Si $E$ et $F$ ont **le même nombre** d'éléments, alors $f$ est injective si et seulement si elle est surjective.
:::

:::demonstration de=prop-compter
Une flèche part de chaque élément de $E$ : il y a autant de flèches que d'éléments dans $E$.

1. Si $f$ est injective, ces flèches arrivent sur des éléments tous différents de $F$. Il y en a donc au moins autant que de flèches.
2. Si $f$ est surjective, chaque élément de $F$ reçoit au moins une flèche. Il y a donc au moins autant de flèches que d'éléments dans $F$.
3. Supposons $n$ éléments de chaque côté. Si $f$ est injective, les $n$ flèches touchent $n$ éléments différents : tout $F$ est atteint. Si $f$ est surjective et que deux flèches arrivaient au même endroit, les $n$ flèches toucheraient au plus $n - 1$ éléments : l'un serait oublié, ce qui est impossible. Donc $f$ est injective.
:::

Le premier point, lu à l'envers, tranche beaucoup de questions : s'il y a plus d'éléments au départ qu'à l'arrivée, deux d'entre eux ont forcément la même image. Aucune malchance là-dedans, aucune liste à regarder.

En informatique, une **clé unique** est exactement une injection : à chaque client, un numéro que personne d'autre n'a. Ce programme fabrique des codes courts et vérifie qu'aucun ne revient. `set` range les codes dans un ensemble, où un doublon ne compte qu'une fois.

:::python
```python
colis = ["60418", "71305", "22947", "85512", "39305", "10660"]
codes = [c[-3:] for c in colis]
print(len(codes), len(set(codes)))
print(len(set(codes)) == len(codes))
```
```sortie
6 5
False
```
:::

:::point id=P2 type=nombre reponse="5"
Soit $f : \mathbb{N} \to \mathbb{N}$, avec $f(n) = n$ si $n$ est pair, et $f(n) = n - 1$ si $n$ est impair. Parmi les entiers de $0$ à $9$, combien n'ont **aucun** antécédent ?
:::

## Images à l'aller, images au retour {#S3}

Jusqu'ici, on suivait un élément à la fois. On peut envoyer tout un groupe : quels casiers reçoivent les colis fragiles ? Et remonter tout un groupe : quels colis étaient dans les casiers mouillés ?

:::definition id=def-image-directe titre="Image d'une partie"
Soit $f : E \to F$ et $A \subset E$. L'**image** de $A$ est l'ensemble des images des éléments de $A$ :

$$f(A) = \{f(x)\,;\ x \in A\}.$$

Dire que $y \in f(A)$, c'est dire qu'il existe $x \in A$ tel que $y = f(x)$.
:::

$f(A)$ est une partie de l'**arrivée**. Si deux éléments de $A$ ont la même image, elle ne s'écrit qu'une fois : pour $f(x) = x^2$, $f(\{-3\,;3\,;5\}) = \{9\,;25\}$.

:::exemple titre="L'image d'un intervalle"
Soit $f(x) = x^2$. Prouver que l'image de $[-1\,;2]$ est $[0\,;4]$.

--- solution ---

1. Rien ne dépasse. Si $-1 \leq x \leq 2$, alors $x^2 \geq 0$. Si $x$ est entre $-1$ et $0$, $x^2 \leq 1$ ; s'il est entre $0$ et $2$, $x^2 \leq 4$. Donc $f([-1\,;2]) \subset [0\,;4]$.
2. Tout est atteint. Soit $y \in [0\,;4]$. Posons $x = \sqrt{y}$ : on a $0 \leq x \leq 2$, donc $x \in [-1\,;2]$, et $f(x) = y$. Donc $[0\,;4] \subset f([-1\,;2])$.
3. Les deux inclusions donnent l'égalité : $f([-1\,;2]) = [0\,;4]$.
:::

:::attention
**L'image d'un intervalle n'est pas l'intervalle des images des bornes.** $f(-1) = 1$ et $f(2) = 4$, mais l'image commence à $0$, atteint en chemin.
:::

:::definition id=def-image-reciproque titre="Image réciproque d'une partie"
Soit $f : E \to F$ et $B \subset F$. L'**image réciproque** de $B$ est l'ensemble des éléments de $E$ dont l'image est dans $B$ :

$$f^{-1}(B) = \{x \in E\,;\ f(x) \in B\}.$$

Dire que $x \in f^{-1}(B)$, c'est dire que $f(x) \in B$.
:::

$f^{-1}(B)$ est une partie du **départ**. Elle existe pour **toute** application et toute partie $B$ de l'arrivée, même si personne n'y arrive : elle est alors vide. Pour $f(x) = x^2$ de $\mathbb{R}$ vers $\mathbb{R}$ :

- $f^{-1}(\{4\}) = \{-2\,;2\}$ ;
- $f^{-1}(\{-1\}) = \varnothing$ ;
- $f^{-1}([1\,;4]) = [-2\,;-1] \cup [1\,;2]$.

:::finance sans_donnees="exemple fictif : huit scénarios et leurs résultats en pourcentage"
Une banque imagine huit scénarios pour demain et calcule le résultat d'un portefeuille dans chacun : $+2$, $-6$, $0$, $-5$, $+1$, $-9$, $-3$ et $-6$ %. « Dans quels cas perd-on plus de $5$ % ? » est une image réciproque : on part d'une zone de résultats, tout ce qui est sous $-5$ %, et on remonte aux scénarios. On trouve le deuxième, le sixième et le huitième. Mesurer un risque commence souvent ainsi : quels scénarios mènent à cette zone ?
:::

:::propriete id=prop-images-reciproques titre="Au retour, tout se croise bien"
Soit $f : E \to F$ une application, $C$ et $D$ deux parties de $F$. Alors

$$f^{-1}(C \cap D) = f^{-1}(C) \cap f^{-1}(D),$$

$$f^{-1}(C \cup D) = f^{-1}(C) \cup f^{-1}(D).$$
:::

:::demonstration de=prop-images-reciproques
Soit $x \in E$. On traduit, en gardant l'équivalence à chaque ligne.

1. $x \in f^{-1}(C \cap D)$ équivaut à $f(x) \in C \cap D$ (définition de l'image réciproque).
2. Cela équivaut à : $f(x) \in C$ et $f(x) \in D$ (définition de l'intersection).
3. Cela équivaut à : $x \in f^{-1}(C)$ et $x \in f^{-1}(D)$ (définition de l'image réciproque, deux fois).
4. Cela équivaut à : $x \in f^{-1}(C) \cap f^{-1}(D)$.

Les deux ensembles ont donc les mêmes éléments : ils sont égaux. Pour la réunion, on remplace « et » par « ou » à chaque ligne.
:::

À l'aller, il faut se méfier.

:::propriete id=prop-image-inter titre="À l'aller, une seule inclusion"
Soit $f : E \to F$ une application, $A$ et $B$ deux parties de $E$. Alors $f(A \cap B) \subset f(A) \cap f(B)$. L'égalité peut être fausse.
:::

:::demonstration de=prop-image-inter
1. Soit $y \in f(A \cap B)$. Il existe $x \in A \cap B$ tel que $y = f(x)$.
2. $x \in A$, donc $y \in f(A)$. Et $x \in B$, donc $y \in f(B)$.
3. Donc $y \in f(A) \cap f(B)$ : l'inclusion est prouvée.
4. L'égalité peut échouer. Avec $f(x) = x^2$, $A = \{-3\,;-2\,;1\}$ et $B = \{1\,;2\,;3\}$, on a $f(A \cap B) = f(\{1\}) = \{1\}$, mais $f(A) \cap f(B) = \{1\,;4\,;9\}$.
:::

Pourquoi le retour réussit-il là où l'aller échoue ? Au retour, **un même** $x$ sert du début à la fin. À l'aller, on part d'un $y$, qui peut venir d'un élément de $A$ et d'un **autre** élément de $B$. Si $f$ est injective, cet autre élément n'existe pas, et l'égalité revient.

:::point id=P3 type=ensemble reponse="[0 ; 9]"
Soit $f(x) = (x - 1)^2$. Quelle est l'image de l'intervalle $[0\,;4]$ ? Écris un intervalle, comme `[2 ; 5]`.
:::

## Enchaîner et revenir {#S4}

Du colis au casier, puis du casier au camion : deux flèches bout à bout font une seule flèche.

:::definition id=def-composee titre="Composée"
Soit $f : E \to F$ et $g : F \to G$. La **composée** $g \circ f : E \to G$ est définie par $(g \circ f)(x) = g(f(x))$. On lit « $g$ rond $f$ » : $f$ agit **d'abord**.
:::

L'ordre se lit de droite à gauche, à partir de $x$. Avec $f(x) = 2x + 1$ et $g(x) = x^2$ : $(g \circ f)(3) = 7^2 = 49$, alors que $(f \circ g)(3) = 2 \times 9 + 1 = 19$.

:::propriete id=prop-composee titre="Les qualités se transmettent"
Soit $f : E \to F$ et $g : F \to G$.

1. Si $f$ et $g$ sont injectives, alors $g \circ f$ est injective.
2. Si $f$ et $g$ sont surjectives, alors $g \circ f$ est surjective.
:::

:::demonstration de=prop-composee
**Injectives.** Soient $x$ et $x'$ dans $E$ tels que $g(f(x)) = g(f(x'))$. $g$ est injective, donc $f(x) = f(x')$. $f$ est injective, donc $x = x'$. Donc $g \circ f$ est injective.

**Surjectives.** Soit $z \in G$. $g$ est surjective : il existe $y \in F$ tel que $g(y) = z$. $f$ est surjective : il existe $x \in E$ tel que $f(x) = y$. Alors $g(f(x)) = g(y) = z$. Donc $g \circ f$ est surjective.
:::

Dans les deux preuves, on commence par $g$ : on remonte depuis la fin du trajet.

:::definition id=def-reciproque titre="Application réciproque"
Soit $f : E \to F$ une application **bijective**. Sa **réciproque** $f^{-1} : F \to E$ associe à chaque $y \in F$ son unique antécédent :

$$f^{-1}(y) = x \quad\text{équivaut à}\quad f(x) = y.$$
:::

Pour la trouver, on résout $f(x) = y$ en $x$. Avec $f(x) = 2x + 1$ de $\mathbb{R}$ vers $\mathbb{R}$ : $2x + 1 = y$ équivaut à $x = \dfrac{y - 1}{2}$. Donc $f^{-1}(y) = \dfrac{y - 1}{2}$. On défait la dernière opération en premier, comme on retire ses chaussures avant ses chaussettes.

:::attention
**Le même signe, deux usages.** $f^{-1}(B)$, avec un **ensemble** $B$, existe toujours. $f^{-1}(y)$, avec un **élément** $y$, demande que $f$ soit bijective. Et ce n'est pas un inverse : pour $f(x) = 2x + 1$, $f^{-1}(5) = 2$, alors que $\dfrac{1}{f(5)} = \dfrac{1}{11}$.
:::

On note $\mathrm{id}_E$ l'application **identité** de $E$, celle qui laisse chaque élément à sa place : $\mathrm{id}_E(x) = x$.

:::propriete id=prop-reciproque titre="Reconnaître une bijection par son retour"
Soit $f : E \to F$. Alors $f$ est bijective si et seulement s'il existe une application $g : F \to E$ telle que $g \circ f = \mathrm{id}_E$ **et** $f \circ g = \mathrm{id}_F$. Dans ce cas, $g = f^{-1}$.
:::

:::demonstration de=prop-reciproque
**Si $f$ est bijective**, prenons $g = f^{-1}$. L'antécédent de $f(x)$ est $x$, donc $g(f(x)) = x$. L'image de l'antécédent de $y$ est $y$, donc $f(g(y)) = y$.

**S'il existe une telle application $g$**, chaque égalité donne une moitié.

1. Soient $x$ et $x'$ dans $E$ tels que $f(x) = f(x')$. On applique $g$ : $g(f(x)) = g(f(x'))$, donc $x = x'$. $f$ est injective.
2. Soit $y \in F$. On a $f(g(y)) = y$ : $g(y)$ est un antécédent de $y$. $f$ est surjective.
3. Donc $f$ est bijective. Et $g(y)$ est l'antécédent de $y$, c'est-à-dire $g = f^{-1}$.
:::

Une seule des deux égalités ne suffit pas. La première ne parle que des éléments atteints par $f$ ; la seconde n'interdit pas les doublons.

Si $f$ et $g$ sont bijectives, $g \circ f$ l'est aussi, et l'on revient en défaisant $g$ d'abord : $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$.

Changer d'unité est une bijection : c'est pour cela qu'on peut mesurer en kilomètres, convertir, et revenir sans rien perdre. Une unité astronomique vaut exactement $149\,597\,870\,700$ mètres. La règle $x \mapsto 149\,597\,870\,700\,x$ passe des unités astronomiques aux mètres, et la division fait le retour. Arrondir à l'entier, en revanche, n'est pas injectif : $2{,}1$ et $2{,}4$ donnent tous les deux $2$, et l'on ne revient plus.

:::point id=P4 type=expression variables=x reponse="(3x - 1)^2"
Soit $f(x) = 3x - 1$ et $g(x) = x^2$. Donne $(g \circ f)(x)$. Tape seulement l'expression.
:::

## Comme un quant {#S5}

Beaucoup de questions d'entretien cachent une application. Les mots changent : des codes, des casiers, un message, une machine. Le premier geste est de dire quel est le départ, quelle est l'arrivée, et où vont les flèches.

:::methode titre="Avant de calculer"
1. Nomme le départ et l'arrivée. Compte-les, s'ils sont finis.
2. Demande ce qu'on veut : éviter deux flèches au même endroit, n'oublier personne, ou revenir ?
3. Pour revenir, défais la dernière étape en premier.
4. Pour dire « impossible », compte. Pour dire « possible », montre **un** exemple.
:::

:::exemple titre="Mélanger trois cartes"
On envoie $\{1\,;2\,;3\}$ dans lui-même au hasard, chaque élément choisissant son image parmi les trois, sans regarder les autres. Quelle part de ces applications sont bijectives ?

--- solution ---

1. Départ : trois éléments. Arrivée : trois éléments. Chaque élément a $3$ choix, donc $3 \times 3 \times 3 = 27$ applications.
2. Même nombre des deux côtés : bijective revient à injective. Le premier a $3$ choix, le deuxième $2$, le troisième $1$, donc $6$.
3. La part est $\dfrac{6}{27} = \dfrac{2}{9}$.
4. En deux phrases : « Entre deux ensembles de même taille finie, il suffit d'éviter les doublons. Il reste $6$ applications sur $27$, soit deux sur neuf. »
:::

:::resume
- Application : chaque élément du départ a une image, une seule, dans l'arrivée annoncée.
- Injective : jamais deux flèches au même endroit. Surjective : personne d'oublié. Bijective : les deux.
- La règle ne suffit pas : le départ et l'arrivée changent le verdict.
- $f(A)$ est dans l'arrivée. L'image d'un intervalle ne se lit pas sur ses deux bornes.
- $f^{-1}(B)$ est dans le départ, et existe pour toute application.
- Au retour, $\cap$ et $\cup$ passent. À l'aller, $f(A \cap B)$ peut être plus petit que $f(A) \cap f(B)$.
- $g \circ f$ : $f$ d'abord. Pour revenir, on défait $g$ d'abord.
- $f$ est bijective quand un retour $g$ marche dans **les deux** sens.
:::

:::references
- [exo7-algebre] couvre : applications, injection, surjection, bijection, image directe et image réciproque ; en français.
- [lehman-mcs] couvre : fonctions entre ensembles finis et comptage par les flèches ; en anglais.
:::

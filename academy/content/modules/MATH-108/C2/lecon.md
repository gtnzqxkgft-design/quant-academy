## Partir de ce qu'on a {#S1}

:::presentation
Une revue paie des preuves, et tu es dans le jury. Devant toi, des copies : certaines sont justes, d'autres ont l'air justes. Pour les juger, il faut savoir par où l'on entre dans une démonstration, ce qu'on a le droit d'y écrire, et où regarder quand elle est fausse. À la fin, tu sauras rédiger une preuve courte, et lire celle d'un livre sans perdre pied.
:::

:::objectifs
- Rédiger une preuve directe : traduire l'hypothèse, calculer, conclure.
- Prouver par contraposée, sans prouver la réciproque par erreur.
- Raisonner par l'absurde, et prouver que $\sqrt{2}$ n'est pas une fraction.
- Couper une preuve en cas sans rien oublier.
- Trouver toutes les solutions d'une équation par analyse et synthèse.
- Nommer la première ligne fausse d'une fausse preuve.
- Dire ce que chaque ligne d'une page de livre utilise.
:::

La revue, ses carnets et ses copies sont des exemples fictifs.

:::definition id=def-directe titre="Preuve directe"
Pour prouver « si $P$, alors $Q$ », on suppose $P$ et on arrive à $Q$. Chaque ligne a une étiquette : **hypothèse** (ce que l'énoncé donne), **définition** (un mot traduit en formule), **calcul**, **résultat déjà prouvé**, **conclusion**.
:::

Un entier $n$ est **pair** s'il existe un entier $k$ tel que $n = 2k$, et **impair** s'il existe un entier $k$ tel que $n = 2k + 1$. Les entiers peuvent être négatifs : $-7 = 2 \times (-4) + 1$ est impair. Et $0 = 2 \times 0$ est pair.

:::exemple titre="Le carré d'un impair est impair"
Prouver : si $n$ est un entier impair, alors $n^2$ est impair.

--- solution ---

1. Soit $n$ un entier impair. Il existe un entier $k$ tel que $n = 2k + 1$.
2. Alors $n^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1$.
3. Or $2k^2 + 2k$ est un entier.
4. Donc $n^2$ est impair.
:::

La ligne 3 n'est pas une politesse. $8 = 2 \times 3{,}5 + 1$ a la même forme, et $8$ est pair : c'est le mot « entier » qui fait le travail.

:::attention
**Une lettre, un nombre.** Pour additionner deux impairs, on écrit $a = 2k + 1$ et $b = 2m + 1$. Avec $k$ deux fois, on ne parlerait plus que de deux nombres égaux.
:::

:::methode titre="Écrire une copie qu'on ne renvoie pas"
1. Au brouillon, écris l'hypothèse en haut, le but en bas, et rapproche-les.
2. Sur la copie, présente chaque lettre avant de l'utiliser : « Soit… », « il existe… ».
3. Vérifie que l'hypothèse sert à une ligne précise. Si elle ne sert jamais, quelque chose cloche.
4. Écris « donc » en toutes lettres. La flèche $\Rightarrow$ annonce une promesse, pas une conclusion.
5. Finis par une ligne qui redit l'énoncé.
:::

Au brouillon, on a le droit de partir du but pour chercher un chemin. La copie fait le trajet dans l'autre sens. Pour prouver $x + \dfrac{1}{x} \geq 2$ quand $x > 0$, elle part de $(x - 1)^2 \geq 0$, qui est sûr. Donc $x^2 + 1 \geq 2x$, et on divise par $x$, qui est strictement positif.

:::point id=P1 type=expression reponse="k - m" variables=k,m
Soient $a = 2k + 1$ et $b = 2m + 1$ deux entiers impairs, avec $k$ et $m$ entiers. Complète : $a - b = 2 \times (\dots)$. Tape seulement ce qui remplace les points.
:::

## Prendre le problème par l'autre bout {#S2}

:::definition id=def-contraposee titre="Preuve par contraposée"
Pour prouver « si $P$, alors $Q$ », on suppose **non $Q$** et on arrive à **non $P$**. C'est la même promesse, prise par l'autre bout. On la choisit quand « non $Q$ » se traduit mieux que $P$.
:::

:::propriete id=prop-carre-pair titre="Carré pair, nombre pair"
Soit $n$ un entier. Si $n^2$ est pair, alors $n$ est pair.
:::

:::demonstration de=prop-carre-pair
Par contraposée, supposons $n$ impair. Son carré est alors impair : c'est l'exemple de la section précédente. On a prouvé « si $n$ est impair, $n^2$ est impair », c'est-à-dire : si $n^2$ est pair, $n$ est pair.
:::

:::attention
**Nier, pas retourner.** Partir de « $n$ est pair » et arriver à « $n^2$ est pair », c'est prouver la **réciproque**. Les calculs sont justes, la phrase prouvée n'est pas la bonne. La différence compte : « si $n^2$ est un multiple de $4$, alors $n$ aussi » est fausse pour $n = 2$, alors que sa réciproque est vraie.
:::

:::definition id=def-absurde titre="Preuve par l'absurde"
Pour prouver $P$, on suppose **non $P$** et on en tire une **contradiction** : une phrase et son contraire, ou une phrase connue pour fausse. La supposition est donc fausse, et $P$ est vraie.
:::

Contraposée et absurde se ressemblent, mais pas leur fin. La contraposée a un but fixé d'avance : « non $P$ ». L'absurde n'en a pas : on tire le fil jusqu'à ce qu'il casse.

:::propriete id=prop-racine2 titre="La racine de 2 n'est pas une fraction"
Il n'existe pas d'entiers $p$ et $q$, avec $q \neq 0$, tels que $\sqrt{2} = \dfrac{p}{q}$. On dit que $\sqrt{2}$ est **irrationnel**.
:::

:::demonstration de=prop-racine2
Supposons que $\sqrt{2} = \dfrac{p}{q}$, avec une fraction irréductible d'entiers. En élevant au carré, $p^2 = 2q^2$ : $p^2$ est pair, donc $p$ est pair, d'après la propriété précédente. Il existe un entier $k$ tel que $p = 2k$. Alors $4k^2 = 2q^2$, donc $q^2 = 2k^2$ : $q^2$ est pair, donc $q$ est pair. La fraction se simplifie encore par $2$, alors qu'elle est irréductible : contradiction. Donc $\sqrt{2}$ n'est pas une fraction d'entiers.
:::

On peut chercher longtemps avant d'y croire. Pour chaque dénominateur $q$ jusqu'à $1\,000$, ce programme prend l'entier $p$ le plus proche de $q\sqrt{2}$ et garde le plus petit écart entre $p^2$ et $2q^2$.

:::python
```python
record = 999
for q in range(1, 1001):
    p = round(q * 2 ** 0.5)
    ecart = abs(p * p - 2 * q * q)
    record = min(record, ecart)
print(record)
```
```sortie
1
```
:::

On passe à $1$, jamais à $0$. Mais c'est la preuve qui interdit $0$, pas le programme : il s'est arrêté à $1\,000$.

:::finance sans_donnees="exemple fictif : deux titres aux versements identiques, sans frais ni défaut"
Deux titres versent chacun $100$ € dans un an. L'un coûte $98$ €, l'autre $96$ €. Supposons que cela dure. On emprunte le premier à son propriétaire, on le vend, on achète le second : il reste $2$ €. Dans un an, le second verse exactement ce que l'on doit. C'est un gain sûr, sans mise, que tout le monde voudrait répéter : la supposition ne tient pas. Dans ce modèle, deux titres qui versent la même chose ont le même prix. Dans la réalité, les frais et le risque de défaut laissent de petits écarts.
:::

:::point id=P2 type=nombre reponse="60"
La moyenne de cinq notes entières est $13$. On veut prouver que l'une d'elles, au moins, vaut $13$ ou plus. Par l'absurde, on suppose que chacune vaut **au plus $12$**. Que vaudrait alors, au plus, la somme des cinq notes ?
:::

## Couper en cas, serrer les solutions {#S3}

:::definition id=def-cas titre="Preuve par cas"
On coupe les objets en plusieurs **cas** qui, réunis, les couvrent **tous**, et on prouve la phrase dans chacun. Les cas ont le droit de se recouper.
:::

Pour les entiers, deux découpages servent sans cesse : pair ou impair ; ou bien $3k$, $3k + 1$, $3k + 2$. Pour les réels, on coupe souvent selon le signe. L'oubli classique est la frontière : $n < 0$ ou $n > 0$ laisse $0$ dehors.

:::exemple titre="Un produit toujours pair"
Prouver : pour tout entier $n$, $n^2 + n$ est pair.

--- solution ---

1. $n^2 + n = n(n + 1)$, et $n$ est pair ou impair.
2. Si $n$ est pair, il existe un entier $k$ tel que $n = 2k$ : $n(n + 1) = 2 \times k(2k + 1)$ est pair.
3. Si $n$ est impair, il existe un entier $k$ tel que $n = 2k + 1$ : $n(n + 1) = 2 \times (2k + 1)(k + 1)$ est pair.
4. Les deux cas couvrent tous les entiers. Donc $n^2 + n$ est pair pour tout entier $n$.
:::

Essayer **toutes** les situations est aussi une preuve par cas, quand il y en a un nombre fini. Avec $5$ capteurs à deux positions, $2^5 = 32$ essais prouvent quelque chose. Avec une infinité d'entiers, un million d'essais ne prouve rien. Pour une infinité de rangs, il y a un outil, au chapitre suivant.

:::definition id=def-analyse-synthese titre="Analyse et synthèse"
Pour trouver **toutes** les solutions d'un problème :
- **analyse** : on suppose que $x$ convient, et on en déduit une liste de candidats ;
- **synthèse** : on essaie chaque candidat dans le problème de **départ**, et on garde ceux qui conviennent.
:::

:::exemple titre="Une équation avec une racine"
Résoudre $\sqrt{x + 6} = x$.

--- solution ---

1. Analyse. Si $x$ convient, alors $x + 6 = x^2$, donc $x^2 - x - 6 = 0$, c'est-à-dire $(x - 3)(x + 2) = 0$. Donc $x = 3$ ou $x = -2$.
2. Synthèse. $\sqrt{3 + 6} = 3$ : $3$ convient.
3. $\sqrt{-2 + 6} = 2$, qui n'est pas $-2$ : $-2$ ne convient pas.
4. L'ensemble des solutions est $\{3\}$.
:::

Aucune ligne n'est fausse. Mais élever au carré ne se remonte pas : $2$ et $-2$ ont le même carré. L'intrus entre par là. Et il n'y en a pas à chaque fois : $\sqrt{5x - 6} = x$ donne $2$ et $3$, et les deux conviennent.

:::point id=P3 type=ensemble reponse="{7}"
Résous $\sqrt{x + 42} = x$, sachant que $x^2 - x - 42 = (x - 7)(x + 6)$. Écris l'ensemble des solutions, avec des accolades.
:::

## Trouver la faille, lire un livre {#S4}

:::methode titre="Trouver la faille"
1. Prends un cas simple, et vérifie **chaque ligne** avec lui. La première ligne fausse suit la faute.
2. Regarde d'où part la copie : de l'hypothèse, de la conclusion niée, ou de ce qu'il fallait prouver ?
3. Compare la dernière ligne avec l'énoncé : est-ce la même phrase, ou sa réciproque ?
4. Surveille les gestes qui ne se remontent pas : diviser par un nombre qui peut être nul, élever au carré, multiplier une inégalité par un nombre de signe inconnu.
:::

:::exemple titre="Un égale deux ?"
Soient $a = b$ deux nombres non nuls. Alors $a^2 = ab$, donc $a^2 - b^2 = ab - b^2$, donc $(a - b)(a + b) = b(a - b)$, donc $a + b = b$, donc $2 = 1$. Où est la faute ?

--- solution ---

1. On essaie $a = b = 1$ : $1 = 1$, puis $0 = 0$, puis $0 = 0$, puis $2 = 1$.
2. La première égalité fausse est $a + b = b$.
3. Pour l'obtenir, on a divisé par $a - b$, qui vaut $0$. Ce n'est pas permis.
:::

:::attention
**Mal prouvé n'est pas faux.** « $\sqrt{18}$ n'est pas une fraction » est vraie, même quand la copie qui le dit contient une ligne fausse. À l'inverse, partir de ce qu'il faut prouver et arriver à une phrase vraie ne prouve rien : de $-2 = 2$, on tire $4 = 4$.
:::

:::methode titre="Lire une preuve de livre"
1. Lis l'énoncé seul. Sépare ce qui est donné et ce qui est demandé.
2. Trouve la méthode : la première phrase la trahit. « Supposons $n$ impair » alors que l'énoncé conclut « $n$ est pair » ? C'est une contraposée.
3. Pose une étiquette sur chaque ligne : hypothèse, définition, calcul, résultat déjà prouvé, conclusion.
4. Devant « clairement » ou « on vérifie que », prends un crayon et écris la ligne sautée.
5. Devant « quitte à échanger $a$ et $b$ », échange-les dans l'énoncé. S'il reste le même, un seul cas suffit.
:::

:::exemple titre="Une page à étiqueter"
« Soit $n \in \mathbb{Z}$ tel que $n^2$ soit pair. D'après le lemme, $n$ est pair. Il existe donc $k \in \mathbb{Z}$ tel que $n = 2k$. D'où $n^2 = 4k^2$. Ainsi, $n^2$ est un multiple de $4$. » Qu'utilise chaque phrase ?

--- solution ---

1. L'hypothèse : le carré est pair.
2. Un résultat déjà prouvé. Un **lemme** est un petit résultat que l'on prouve pour s'en servir plus loin.
3. La définition de « pair ».
4. Un calcul.
5. La conclusion.
:::

:::point id=P4 type=nombre reponse="2"
On prouve que, si $x > 3$, alors $x^2 > 3x$.

1. Soit $x$ un réel tel que $x > 3$.
2. Alors $x > 0$.
3. On multiplie $x > 3$ par $x$ : $x^2 > 3x$.
4. On a donc prouvé l'énoncé.

Quel est le numéro de la ligne qui garantit que l'inégalité garde son sens ?
:::

## Comme un quant {#S5}

Devant un énoncé, on ne calcule pas tout de suite : on choisit une première ligne.

:::methode titre="Choisir sa première ligne"
1. « Si $P$, alors $Q$ », et $P$ donne une égalité : preuve directe.
2. « Si $P$, alors $Q$ », et $Q$ est plus simple que $P$ : contraposée.
3. « Il n'existe pas… », « n'est pas une fraction » : l'absurde, qui te donne un objet à manipuler.
4. « Pour tout entier », sans rien d'autre : des cas.
5. « Trouver tous les… » : analyse, puis synthèse.
:::

Plusieurs chemins mènent souvent au même endroit. Si le premier bloque au bout de deux lignes, essaie le suivant.

:::exemple titre="Neuf pièces, trente centimes"
Peut-on payer $30$ centimes avec exactement $9$ pièces de $1$ ou $5$ centimes ?

--- solution ---

1. Que partagent toutes les pièces ? Leur valeur est impaire.
2. Deux impairs font un pair. Huit impairs font donc un pair, et neuf font un impair.
3. $30$ est pair : c'est impossible.
4. En deux phrases : « Chaque pièce vaut un nombre impair de centimes. Neuf impairs font un total impair, donc jamais $30$. »
:::

:::resume
- Preuve directe : hypothèse, définition, calcul, conclusion. Une lettre par objet.
- Contraposée : on part de la conclusion **niée**. Sans la nier, on prouve la réciproque.
- Absurde : on suppose le contraire et on cherche une contradiction. Ainsi, $\sqrt{2}$ n'est pas une fraction.
- Preuve par cas : les cas peuvent se recouper, jamais laisser un trou.
- Analyse : une liste de candidats. Synthèse : l'essai de chacun dans le problème de départ.
- Fausse preuve : on essaie un cas simple ligne par ligne, jusqu'à la première ligne fausse.
- Lire : dire ce que chaque ligne utilise.
:::

:::references
- [exo7-algebre] couvre : raisonnement direct, par cas, par contraposée, par l'absurde, contre-exemple ; en français.
- [lehman-mcs] couvre : méthodes de preuve et conseils de rédaction, très progressif ; en anglais.
:::

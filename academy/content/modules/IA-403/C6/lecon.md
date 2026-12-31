## Le petit et le géant {#S1}

:::presentation
Un modèle qui a plus de paramètres que d'exemples peut passer par tous ses points, bruit compris. On s'attend à un désastre, et il prédit parfois très bien. Tu apprends à lire la courbe qui le montre, à démontrer une partie de l'explication sur un modèle linéaire, et à dire ce qui reste inexpliqué.
:::

:::objectifs
- Distinguer interpoler, réciter et prédire.
- Lire une courbe à double descente, et situer son seuil.
- Trouver la plus petite solution exacte, et dire quand la descente y mène.
- Expliquer pourquoi une borne vraie peut ne rien apprendre.
:::

Les courbes de ce chapitre sont calculées sur un modèle linéaire simple, ou inventées. Aucune ne vient d'un réseau réel.

## Passer par tous les points {#S2}

:::definition id=def-interpoler titre="Interpoler"
Un modèle **interpole** ses exemples s'il redonne exactement la réponse de chacun. Son erreur d'entraînement est nulle, même si certaines étiquettes sont fausses.
:::

Zhang et ses collègues ont remplacé toutes les étiquettes d'un jeu d'images par des étiquettes au hasard. Avec les mêmes réglages, le réseau a encore tout appris par cœur. Au test, il est resté au niveau du hasard. L'erreur d'entraînement, seule, ne distingue donc pas les deux situations.

:::point id=P1 type=nombre reponse="27" unite="%"
On tire au hasard 30 % des étiquettes, parmi 10 classes équiprobables. Quelle part de toutes les étiquettes est fausse, en moyenne, en % ?
:::

## Lire une double descente {#S3}

:::definition id=def-seuil titre="Seuil d'interpolation"
C'est la taille à partir de laquelle le modèle peut passer par tous ses exemples. Pour un modèle linéaire, c'est en général quand le nombre de paramètres $p$ atteint le nombre d'exemples $n$.
:::

:::propriete id=prop-amplification titre="Le bruit, des deux côtés du seuil"
Les colonnes sont indépendantes et suivent une loi normale centrée, de variance 1. Le bruit a pour variance $b$ ; il comprend l'effet des colonnes que le modèle n'utilise pas. Le signal $s$ est la somme des carrés des vrais poids utilisés. L'erreur moyenne au carré, sur un exemple neuf, vaut :

- si $p \le n - 2$ : $b\,\frac{n - 1}{n - p - 1}$ ;
- si $p \ge n + 2$, avec la plus petite solution : $s\left(1 - \frac{n}{p}\right) + b\,\frac{p - 1}{p - n - 1}$.

Entre les deux, cette moyenne est infinie. On admet ce résultat.
:::

Le cas d'un seul exemple se démontre à la main, et il montre le mécanisme.

:::propriete id=prop-partage titre="Le bruit se partage"
La vraie règle répond 0. Un seul exemple $x$, non nul, porte un bruit $e$. La plus petite solution a pour somme des carrés $\frac{e^2}{x_1^2 + \dots + x_p^2}$. Ajouter une colonne ne peut pas augmenter ce nombre.
:::

:::demonstration de=prop-partage
La plus petite solution est $w = t\,x$, avec $t = e / \lVert x \rVert^2$ (la preuve est dans la partie suivante). Sa somme des carrés vaut $t^2 \lVert x \rVert^2 = e^2 / \lVert x \rVert^2$. Une colonne de plus ajoute un carré, positif ou nul, au dénominateur. Le quotient baisse, ou reste égal.
:::

Et avec du signal ? Tout dépend de l'endroit où il se trouve. Le programme compare deux mondes, avec 40 exemples et 100 colonnes possibles. Dans le premier, le signal tient dans les 10 premières colonnes. Dans le second, il est dispersé sur les 100.

:::python
```python
n, total, sigma2 = 40, 10, 0.5

def erreur(p, s):
    b = sigma2 + total - s        # le signal ignoré compte comme du bruit
    if p < n:
        return b * (n - 1) / (n - p - 1)
    return s * (1 - n / p) + b * (p - 1) / (p - n - 1)

print('   p  concentré  disperse')
for p in (0, 2, 5, 10, 30, 38, 45, 60, 80, 100):
    concentre = total * min(p, 10) / 10
    disperse = total * p / 100
    print(f'{p:4d} {erreur(p, concentre):10.2f} {erreur(p, disperse):9.2f}')
```
:::

Les deux mondes ont un pic près du seuil, mais seul le premier a deux descentes.

- **Signal concentré.** L'erreur descend de 10,50 sans aucun paramètre à 0,67 pour 10 paramètres. Elle monte jusqu'au pic, redescend à 4,89 pour 60 paramètres, puis remonte à 6,84 pour 100. Le meilleur modèle de la liste est petit.
- **Signal dispersé.** L'erreur monte dès le départ : 10,50 sans paramètre, 10,86 pour 2, 12,78 pour 10, et ainsi jusqu'au pic. Elle descend ensuite une seule fois, jusqu'à 6,84 pour 100 paramètres. Le plus gros modèle gagne.

:::attention
La descente après le pic n'est pas une promesse de victoire. Le bruit s'efface, mais une part du signal se perd. Compare donc l'erreur après le pic à celle du meilleur petit modèle, même quand la courbe n'a pas de première vallée. Selon le monde, l'un ou l'autre gagne.
:::

:::point id=P2 type=nombre reponse="1.6"
Après le seuil, le bruit est multiplié par $\frac{p - 1}{p - n - 1}$. Combien, pour 15 exemples et 41 paramètres ?
:::

## La plus petite solution {#S4}

:::propriete id=prop-petite titre="La plus petite solution suit l'exemple"
Soit un exemple $x$ non nul et une réponse $y$. Parmi tous les poids $w$ tels que $w \cdot x = y$, celui qui a la plus petite somme des carrés est $w^* = \frac{y}{\lVert x \rVert^2}\,x$.
:::

:::demonstration de=prop-petite
D'abord, $w^* \cdot x = \frac{y}{\lVert x \rVert^2} \lVert x \rVert^2 = y$ : c'est une solution. Soit $w$ une autre solution, et $h = w - w^*$. Alors $h \cdot x = y - y = 0$. Comme $w^*$ est un multiple de $x$, on a aussi $h \cdot w^* = 0$. Donc $\lVert w \rVert^2 = \lVert w^* \rVert^2 + \lVert h \rVert^2$, qui est strictement plus grand dès que $h$ n'est pas nul.
:::

:::propriete id=prop-depart titre="La descente garde la trace du départ"
Avec un exemple, l'erreur au carré et un pas assez petit, la descente de gradient partie de zéro converge vers $w^*$. Partie de $w_0$, elle converge vers la solution la plus proche de $w_0$.
:::

:::demonstration de=prop-depart
Chaque pas retire à $w$ un multiple de $x$. Donc $w - w_0$ reste un multiple de $x$. L'écart $w \cdot x - y$ est multiplié à chaque pas par un même nombre, compris entre $-1$ et $1$ si le pas est assez petit : il tend vers zéro. La limite est une solution de la forme $w_0 + t\,x$. Si $w_0 = 0$, c'est $w^*$. Sinon, le même calcul de Pythagore, centré en $w_0$, montre que c'est la solution la plus proche du départ.
:::

:::definition id=def-implicite titre="Régularisation explicite, implicite"
**Explicite** : une préférence écrite dans la perte, comme une pénalité sur les poids. **Implicite** : une préférence qui vient de la façon d'apprendre, sans être écrite.
:::

:::point id=P3 type=nombre reponse="6"
Un exemple : $3 w_1 + w_2 = 20$. Combien vaut $w_1$ dans la plus petite solution ?
:::

## Ce que les bornes n'expliquent pas {#S5}

Un million de paramètres de 32 bits donne $\ln k \approx 22$ millions. Avec 50 000 exemples, l'écart promis par la borne de l'union est d'environ 15. C'est vrai, et inutile. Pour descendre à 0,5, il faudrait environ 44 millions d'exemples.

:::propriete id=prop-aveugle titre="Une borne aveugle aux étiquettes"
Une borne sur l'écart ne dépend que de la famille et de $n$, et vaut, avec une grande probabilité, pour toutes les façons d'étiqueter. Si un modèle de la famille, choisi après avoir vu les exemples, peut interpoler des étiquettes tirées au hasard parmi $c$ classes équiprobables, alors cette borne vaut au moins $1 - \frac{1}{c}$.
:::

:::demonstration de=prop-aveugle
Prenons des étiquettes au hasard. L'erreur d'entraînement du modèle choisi vaut 0. Sur un exemple neuf, l'étiquette est tirée sans lien avec l'entrée : quelle que soit sa réponse, il se trompe avec une probabilité $1 - \frac{1}{c}$. L'écart vaut donc $1 - \frac{1}{c}$. La borne, valable ici, est au moins aussi grande. Comme elle ne regarde pas les étiquettes, elle garde cette valeur avec les vraies.
:::

:::methode titre="Critiquer une explication"
1. Que regarde-t-elle : la famille, les données, la méthode ?
2. Donne-t-elle la même réponse avec des étiquettes au hasard ?
3. Si on retire la cause proposée, que devient l'erreur sur du neuf ?
:::

La troisième question a été posée à la pénalité sur les poids. D'après une présentation de l'article de Zhang, elle aide, mais n'explique pas tout. Pour les grands réseaux, une explication complète reste à trouver.

:::attention
« La borne est trop large » ne veut pas dire « la borne est fausse ». Elle couvre le pire des cas, et ton cas n'est pas le pire.
:::

:::point id=P4 type=nombre reponse="6"
$\ln k = 1800$ et $n = 25$. Combien vaut l'écart promis $\sqrt{\frac{\ln k}{2n}}$ ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Dix fois plus gros, on y va ? »"
Une équipe a une erreur de 14 % avec un petit modèle. Un modèle dix fois plus gros donne 19 %. Le chef propose d'essayer cent fois plus gros. Les nombres sont inventés. Que réponds-tu ?

--- solution ---

**Raisonner.** Je regarde d'abord l'erreur d'entraînement du modèle à 19 %. Si elle vient d'atteindre zéro, il est peut-être près du pic : plus gros peut faire mieux, sans certitude. Si elle est encore loin de zéro, le pic est peut-être devant nous. Dans les deux cas, j'essaie aussi une pénalité, souvent moins chère qu'un modèle géant.

**Le dire.** « Un seul point ne dit pas où nous sommes sur la courbe. Je propose trois tailles et deux réglages de pénalité, comparés sur des exemples de validation, puis un seul passage sur le test final. »
:::

## Récapitulatif {#S7}

:::resume
- Interpoler, c'est passer par tous les exemples, même faux.
- Le pic est souvent près du seuil.
- Après le seuil, le bruit se partage, mais du signal se perd.
- Sur un modèle linéaire, la descente partie de zéro choisit la plus petite.
- Une borne aveugle aux étiquettes reste vraie, et n'apprend presque rien sur un géant.
:::

:::references
- [zhang-2016] couvre : un réseau s'ajuste parfaitement à des étiquettes tirées au hasard. En anglais.
- [zhang-2021] couvre : avec ces étiquettes, l'erreur de test reste au niveau du hasard. En anglais.
- [ubc-zhang-diapos] couvre : le rôle limité de la pénalité explicite. En anglais.
- [ng-cs229-2019] couvre : la borne pour une famille finie, reprise ici sur un grand modèle. En anglais.
:::

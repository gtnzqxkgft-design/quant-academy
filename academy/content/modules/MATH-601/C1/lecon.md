## Une page, et une heure devant toi {#S1}

:::presentation
Lire une démonstration difficile est un métier, et il s'apprend. Ce chapitre prend une preuve courte et célèbre, celle du point fixe, et la lit avec toi. On cherche l'idée, on essaie un cas simple, on remplit ce que l'auteur a sauté, puis on dessine qui s'appuie sur quoi.
:::

:::objectifs
- Trouver l'idée avant les détails.
- Compléter les étapes que l'auteur saute.
- Choisir un exemple qui éclaire un énoncé.
- Dessiner la carte d'un article, et s'en servir.
:::

## L'idée avant les lignes {#S2}

:::definition id=def-idee titre="L'idée d'une preuve"
L'**idée** d'une démonstration est la phrase courte qui permettrait de la retrouver. Le reste est de la **technique** : des lignes que l'on peut réécrire, une fois l'idée connue.
:::

:::propriete id=prop-point titre="Le théorème que nous allons lire"
Soit $E$ un espace métrique complet, non vide, et $f : E \to E$. S'il existe $q$ avec $0 \leq q < 1$ tel que $d(f(x), f(y)) \leq q\, d(x, y)$ pour tous $x$ et $y$, alors $f$ a un point fixe, et un seul.
:::

:::demonstration de=prop-point
**Telle qu'on la trouve dans un livre.** Soit $x_0$ dans $E$ et $x_{n+1} = f(x_n)$. Il est clair que, pour $m > n$, $d(x_m, x_n) \leq \frac{q^n}{1 - q}\, d(x_1, x_0)$. La suite est donc de Cauchy, et converge vers un $x$. Comme $f$ est continue, $f(x) = x$. L'unicité est immédiate.
:::

:::attention
Quatre phrases, et au moins quatre étapes cachées. Ce texte n'est pas mauvais : il est écrit pour quelqu'un qui tient un crayon. L'idée, elle, tient en une ligne. **Les pas rétrécissent, donc on finit par s'arrêter.**
:::

:::point id=P1 type=nombre reponse="5"
Un premier pas mesure 40, et chaque pas est deux fois plus petit que le précédent. Combien mesure le pas suivant, après 3 réductions ?
:::

## Un cas simple à côté {#S3}

:::methode titre="Choisir un exemple pour lire"
1. Assez simple : tu calcules les premiers termes de tête.
2. Assez riche : quelque chose bouge, et l'hypothèse travaille.
3. Puis un cas extrême : ici $q = 0$, où $f$ est constante.
:::

:::exemple titre="La droite qui explique tout"
$f(x) = \frac{x}{2} + 3$ sur les nombres réels. Vérifier l'hypothèse, trouver le point fixe, et suivre l'écart.

--- solution ---

$|f(x) - f(y)| = \frac{1}{2}|x - y|$ : l'hypothèse est vraie avec $q = \frac{1}{2}$. Le point fixe vérifie $x = \frac{x}{2} + 3$, donc $x = 6$. De plus, $x_{n+1} - 6 = \frac{1}{2}(x_n - 6)$. Parti de 0, l'écart vaut 6, puis 3, puis 1,5. Le $q^n$ de la preuve est là, sous tes yeux.
:::

:::attention
Un exemple aide à lire. Il ne démontre rien. En revanche, s'il contredit une ligne, l'un des deux a tort : ton calcul, ou la page.
:::

:::python
```python
def suite(x, n):
    for i in range(n):
        x = x / 2 + 3
    return x

for depart in (0, 6, 100):
    print(depart, suite(depart, 10))
```
```sortie
0 5.994140625
6 6.0
100 6.091796875
```
:::

:::point id=P2 type=nombre reponse="14"
Quel est le point fixe de $f(x) = \frac{x}{2} + 7$ ?
:::

## Ce que l'auteur saute {#S4}

:::definition id=def-trou titre="Étape sautée"
Une **étape sautée** est un raisonnement que l'auteur juge facile et n'écrit pas. Elle se cache souvent derrière « clairement », « immédiat », « on vérifie que », ou derrière une simple virgule. Le lecteur la refait, puis la note dans la marge.
:::

:::exemple titre="La même preuve, sans les trous"
Compléter les quatre étapes cachées du texte de la section précédente.

--- solution ---

**Un pas.** $d(x_{n+1}, x_n) = d(f(x_n), f(x_{n-1})) \leq q\, d(x_n, x_{n-1})$, donc $d(x_{n+1}, x_n) \leq q^n d(x_1, x_0)$, par récurrence.

**Plusieurs pas.** Par l'inégalité triangulaire, $d(x_m, x_n) \leq (q^n + q^{n+1} + \dots + q^{m-1})\, d(x_1, x_0)$. La somme géométrique est plus petite que $\frac{q^n}{1 - q}$. Comme $q < 1$, cela tend vers zéro : la suite est de Cauchy. L'espace est complet, donc elle converge.

**La limite.** L'hypothèse rend $f$ continue. Dans $x_{n+1} = f(x_n)$, la gauche tend vers $x$ et la droite vers $f(x)$. Donc $f(x) = x$.

**L'unicité.** Si $x$ et $y$ sont fixes, $d(x, y) = d(f(x), f(y)) \leq q\, d(x, y)$. Comme $q < 1$, $d(x, y) = 0$.
:::

:::attention
Une étape qui résiste longtemps a trois explications : il te manque un outil, le calcul est long, ou la ligne est fausse. N'oublie pas la troisième. Et garde le résultat utile en plus : après $n$ tours, l'erreur est au plus $\frac{q^n}{1 - q}\, d(x_1, x_0)$.
:::

:::point id=P3 type=nombre reponse="10"
Le premier pas mesure 5, et chaque pas est deux fois plus petit que le précédent. Quelle distance parcourt-on en tout, au plus ?
:::

## La carte des lemmes {#S5}

:::definition id=def-carte titre="Carte d'un article"
On dessine un point par résultat, et une **flèche** de chaque résultat vers ceux que sa preuve utilise. En partant du théorème, on lit ce qu'il faut vraiment comprendre.
:::

:::methode titre="Trois tours de lecture"
1. **Vite, tout.** Titre, énoncés, dernière ligne. Quel est le résultat, et à quoi sert-il ?
2. **Lentement, peu.** Les pages que la carte désigne, avec un exemple et un crayon.
3. **Livre fermé.** Réécrire la preuve sur une feuille blanche. Là où tu t'arrêtes, tu n'avais pas compris.
:::

:::exemple titre="Un lemme tombe"
Le théorème T utilise les lemmes 3 et 4. Le lemme 3 utilise 1 et 2. Le lemme 4 utilise 2. On découvre une erreur dans la preuve du lemme 1.

--- solution ---

Le lemme 1, le lemme 3 et T perdent leur preuve. Le lemme 4 et le lemme 2 gardent la leur. T n'est pas faux pour autant : il n'est plus démontré. Pour réparer, on cherche une autre preuve du lemme 1, ou une preuve du lemme 3 qui s'en passe.
:::

:::attention
Comprendre en lisant et savoir refaire sont deux choses différentes. La première donne une sensation agréable. La seconde se vérifie.
:::

:::point id=P4 type=nombre reponse="3"
Un théorème utilise le lemme 3. Le lemme 3 utilise les lemmes 1 et 2. Un lemme 4, présent dans l'article, utilise le lemme 3. Combien de lemmes faut-il lire pour le théorème ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La carte du grand-père"
Mon grand-père avait une carte routière pliée en huit, et il ne la dépliait pas. « Je connais. » On se perdait. Ma grand-mère, à l'arrière, tricotait sans lever les yeux. Un dimanche, au bord d'un champ de colza, elle a dit : « Où veux-tu aller, exactement ? » Il a ouvert la bouche. Il ne savait plus très bien. Que lui demandait-elle ?

--- solution ---

De commencer par la fin. Il a déplié la carte sur le capot, il a mis un caillou sur la ville où nous allions, et un autre sur nous. Entre les deux cailloux, il y avait une seule route. « Ah, tiens. » Nous sommes repartis. Il a gardé le petit caillou de l'arrivée dans la boîte à gants. Quand je lis une page difficile, je pose un doigt sur la dernière ligne. C'est mon caillou.
:::

## Récapitulatif {#S7}

:::resume
Lis l'énoncé et la fin. Cherche la phrase courte qui porte la preuve. Essaie un cas simple, puis un cas extrême. Remplis au crayon les étapes sautées. Dessine qui s'appuie sur quoi. Ferme le livre et réécris. Perdre une preuve ne rend pas un théorème faux.
:::

:::references
- [keshav-2016] couvre : lire un article en trois tours, de plus en plus profonds.
- [mit-18-100a] couvre : suites, limites et démonstrations d'analyse, avec vidéos.
- [mit-18-102] couvre : espaces complets et analyse fonctionnelle.
- [angeltveit-mckay-2024] couvre : le nombre de Ramsey pour cinq, entre 43 et 46.
:::

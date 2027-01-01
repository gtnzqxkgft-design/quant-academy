## Un piano, dans un escalier {#S1}

:::presentation
Une longue démonstration ne se porte pas d'un seul bras. Ce chapitre apprend à la couper en lemmes, à chercher depuis la fin ce qui suffirait, à repérer une preuve qui tourne en rond, et à promettre plus quand une récurrence bloque. Les exemples sont complets : tu peux refaire chaque preuve.
:::

:::objectifs
- Découper une preuve en lemmes.
- Reconnaître une preuve qui tourne en rond.
- Chercher, depuis la conclusion, ce qu'il suffirait de savoir.
- Renforcer une hypothèse de récurrence.
:::

## Des morceaux qui tiennent seuls {#S2}

:::definition id=def-lemme titre="Lemme"
Un **lemme** est un énoncé intermédiaire que l'on démontre une fois et que l'on cite ensuite. Un bon lemme se comprend **sans le reste de la page** : il dit de quoi il parle et ce qu'il promet.
:::

:::propriete id=prop-lemme titre="Lemme : la famille 4k + 1"
Un produit de nombres de la forme $4k + 1$ est de la forme $4k + 1$. Donc un entier positif de la forme $4k + 3$ a au moins un facteur premier de la forme $4k + 3$.
:::

:::demonstration de=prop-lemme
$(4a + 1)(4b + 1) = 4(4ab + a + b) + 1$, et l'on recommence avec le facteur suivant. Soit maintenant $m$ de la forme $4k + 3$. Il est impair, donc tous ses facteurs premiers le sont : ils sont de la forme $4k + 1$ ou $4k + 3$. S'ils étaient tous de la forme $4k + 1$, leur produit $m$ le serait aussi.
:::

:::propriete id=prop-infini titre="Théorème"
Il y a une infinité de nombres premiers de la forme $4k + 3$.
:::

:::demonstration de=prop-infini
Soit $p_1, \dots, p_n$ une liste finie de tels nombres. On pose $m = 4 p_1 p_2 \dots p_n - 1$. Il est de la forme $4k + 3$, car $m = 4(p_1 \dots p_n - 1) + 3$. D'après le lemme, il a un facteur premier $p$ de cette forme. Si $p$ était dans la liste, il diviserait $4 p_1 \dots p_n$ et $m$, donc leur différence, 1. C'est impossible. La liste n'était pas complète.
:::

:::attention
On vérifie d'abord que les lemmes **suffisent**, en les admettant. On les démontre ensuite. Sinon, on risque de très beaux piliers, et pas de pont.
:::

:::point id=P1 type=nombre reponse="3"
$4 \times 7 \times 11 - 1 = 307$. Quel est le reste de 307 divisé par 4 ?
:::

## Partir de la fin {#S3}

:::definition id=def-rebours titre="Travailler à rebours"
**Travailler à rebours**, c'est remplacer le but par un but plus proche, en demandant : « **que suffirait-il de savoir ?** » On recule jusqu'à une chose connue. On réécrit ensuite la preuve dans le bon sens.
:::

:::exemple titre="Des moyennes de quatre à trois"
Pour $x, y \geq 0$, $\sqrt{xy} \leq \frac{x+y}{2}$, parce que $(\sqrt{x} - \sqrt{y})^2 \geq 0$. En déduire que, pour $a, b, c \geq 0$, $abc \leq \left(\frac{a + b + c}{3}\right)^3$.

--- solution ---

**De deux à quatre.** On applique deux fois le cas de deux nombres : $abcd \leq \left(\frac{a+b}{2}\right)^2\left(\frac{c+d}{2}\right)^2 \leq \left(\frac{a + b + c + d}{4}\right)^4$.

**De quatre à trois.** On choisit $d = m = \frac{a + b + c}{3}$. La moyenne des quatre vaut encore $m$. Donc $abc\, m \leq m^4$. Si $m > 0$, on divise par $m$ : $abc \leq m^3$. Si $m = 0$, les trois nombres sont nuls, et l'inégalité est vraie.
:::

:::attention
Partir de la conclusion et arriver à $1 = 1$ ne démontre rien. De $-1 = 1$, on arrive à $1 = 1$ en élevant au carré. Il faut que chaque étape puisse se **remonter**.
:::

:::python
```python
def coups(n):
    c = 0
    while n > 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = n - 1
        c = c + 1
    return c

for n in (10, 31, 32, 100):
    print(n, coups(n))
```
```sortie
10 4
31 8
32 5
100 8
```
:::

:::point id=P2 type=nombre reponse="12"
On prend 1, 8 et 27, et l'on ajoute un quatrième nombre : leur moyenne. Quelle est la moyenne des quatre ?
:::

## La preuve qui tourne en rond {#S4}

:::definition id=def-cercle titre="Cercle logique"
Une preuve est **circulaire** si, en suivant les citations à partir d'un résultat, on revient à ce résultat. Elle peut ne contenir aucune étape fausse. Elle ne démontre pas pour autant ce qu'elle annonce.
:::

:::exemple titre="Un cercle qui fait le tour du livre"
Pour trouver la limite de $\frac{\sin x}{x}$ en zéro, on écrit : c'est la dérivée de $\sin$ en zéro, donc $\cos 0 = 1$. Que manque-t-il ?

--- solution ---

La dérivée de $\sin$ s'obtient à partir de $\sin(x + h) = \sin x \cos h + \cos x \sin h$. Il faut alors connaître la limite de $\frac{\sin h}{h}$. On tourne en rond. Pour sortir, il faut une preuve de l'extérieur : en général, on compare des aires dans le cercle de rayon 1, et l'on obtient $\cos x < \frac{\sin x}{x} < 1$ pour un petit angle $x > 0$.
:::

:::attention
Une preuve de « A donne B » et une preuve de « B donne A » montrent que A et B sont **équivalents**. C'est utile, mais cela ne dit pas qu'ils sont vrais. Pour éviter les cercles, numérote : un résultat ne cite que des numéros plus petits.
:::

:::point id=P3 type=nombre reponse="3"
La preuve de A cite B. Celle de B cite C et D. Celle de C cite A. Celle de D ne cite personne. Combien de résultats sont pris dans le cercle ?
:::

## Promettre plus {#S5}

:::definition id=def-renforcer titre="Renforcer l'hypothèse"
**Renforcer** une hypothèse de récurrence, c'est démontrer un énoncé **plus fort** que celui que l'on cherche. Chaque étape reçoit alors davantage de l'étape d'avant. Il faut revérifier le premier cas.
:::

:::propriete id=prop-carres titre="Une somme qui reste sous 2"
Pour tout $n \geq 1$, $1 + \frac{1}{2^2} + \dots + \frac{1}{n^2} \leq 2 - \frac{1}{n}$.
:::

:::demonstration de=prop-carres
Pour $n = 1$, les deux côtés valent 1. Supposons l'énoncé vrai pour $n$. Comme $\frac{1}{(n+1)^2} \leq \frac{1}{n(n+1)} = \frac{1}{n} - \frac{1}{n+1}$, la somme jusqu'à $n + 1$ est au plus $2 - \frac{1}{n} + \frac{1}{n} - \frac{1}{n+1} = 2 - \frac{1}{n+1}$. Avec la promesse « plus petit que 2 », seule, on ne pourrait pas conclure.
:::

:::exemple titre="Un damier et des L"
Un damier de $2^n$ cases de côté, avec $n \geq 1$, a une case en moins. Montrer que des pièces en L de trois cases peuvent le couvrir.

--- solution ---

On démontre l'énoncé avec une case manquante **n'importe où**. Pour $n = 1$, il reste trois cases en L. Pour passer de $n$ à $n + 1$, on coupe le damier en quatre. Un quart contient le trou. On pose un L au centre, sur les trois autres quarts : chacun a maintenant une case en moins. L'hypothèse s'applique quatre fois. Avec « le trou est au centre », elle ne se serait pas appliquée.
:::

:::attention
Une promesse trop forte échoue au premier cas. $2 - \frac{2}{n}$ vaut 0 pour $n = 1$, et la somme vaut 1.
:::

:::point id=P4 type=nombre reponse="1.75"
Combien vaut le plafond $2 - \frac{1}{n}$ pour $n = 4$ ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Neuf fois « Chère Lucie »"
Ma mère n'arrivait pas à écrire la lettre. Il fallait dire à sa sœur que l'on vendait la maison. Elle avait acheté du papier bleu. Chaque soir, elle écrivait « Chère Lucie », et elle allait se coucher. Au bout de neuf soirs, il y avait neuf « Chère Lucie ». Comment l'aider ?

--- solution ---

J'ai pris une feuille ordinaire. « Écris seulement la phrase sur le cerisier. » Elle a écrit que le cerisier avait donné beaucoup, cette année. « Maintenant, seulement celle sur le toit. » Le toit fuyait, elle l'a dit. Puis une phrase sur l'escalier, et ses genoux. Elle a aligné les trois bouts de papier sur la table. « Il ne manque que la fin. » La fin faisait six mots. Lucie a répondu par retour du courrier. Elle demandait si l'on pouvait déterrer le cerisier. On a essayé. C'est lourd, un cerisier.
:::

## Récapitulatif {#S7}

:::resume
Coupe la preuve en lemmes qui se comprennent seuls. Demande depuis la fin : « que suffirait-il ? » Vérifie que les lemmes suffisent, puis démontre-les. Numérote, pour ne jamais tourner en rond. Si une récurrence bloque, promets plus, et revérifie le premier cas.
:::

:::references
- [mit-18-100a] couvre : récurrence, inégalités et démonstrations d'analyse.
- [knuth-ecrire-maths-1989] couvre : l'art d'énoncer un lemme que l'on comprend seul.
- [mit-18-821] couvre : construire une preuve à plusieurs, puis la réécrire.
:::

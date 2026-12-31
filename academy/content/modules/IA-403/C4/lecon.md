## Trente réponses sans raison {#S1}

:::presentation
Un modèle peut retrouver des étiquettes qui n'ont aucun sens. Cette capacité se mesure, et elle dit combien vaut un bon score sur des exemples. Tu la calcules à la main sur quatre points, puis tu vois pourquoi elle change avec les données.
:::

:::objectifs
- Calculer le score d'un modèle face à des étiquettes au hasard.
- Calculer une complexité de Rademacher sur quatre points.
- Expliquer pourquoi elle dépend des données.
- Lire une garantie qui l'utilise, et reconnaître quand elle est vide.
:::

## Face à des étiquettes au hasard {#S2}

Une étiquette vaut $1$ (pour +) ou $-1$ (pour −). Un modèle $f$ répond $f(x_i)$ au point $x_i$. Le produit de la réponse et de l'étiquette vaut $1$ en cas d'accord, $-1$ en cas de désaccord.

:::definition id=def-rad titre="Complexité de Rademacher empirique"
On fixe $n$ points $x_1, \dots, x_n$ et une famille $F$ de modèles. On tire des signes $\sigma_1, \dots, \sigma_n$ à pile ou face, chacun valant $1$ ou $-1$. La complexité est la moyenne, sur tous les tirages, du meilleur score :

$$\hat{R}(F) = E_\sigma\left[\max_{f \in F} \frac{1}{n} \sum_{i=1}^{n} \sigma_i f(x_i)\right].$$

« Empirique » veut dire : calculée sur ces points-là. Si la famille est infinie et que le maximum n'est pas atteint, on prend la borne supérieure.
:::

Pour des réponses $1$ ou $-1$, un modèle seul a une complexité de $0$. Une famille qui reproduit tous les étiquetages a une complexité de $1$.

:::point id=P1 type=nombre reponse="0.4"
Un modèle retrouve 7 étiquettes sur 10. Quel est son score ?
:::

## Le calcul sur quatre points {#S3}

:::methode titre="Calculer une complexité à la main"
1. Écris les étiquetages que la famille produit sur les points.
2. Liste les tirages : il y en a $2^n$.
3. Pour chaque tirage, garde le meilleur total, accords moins désaccords.
4. Fais la moyenne sur les tirages, puis divise par $n$.
:::

:::exemple titre="Les seuils sur quatre points séparés"
Un seuil répond − à sa gauche et + à sa droite. Quelle est la complexité de cette famille ?

--- solution ---

Les seuils produisent cinq étiquetages : − − − −, − − − +, − − + +, − + + + et + + + +. Ces cinq tirages donnent un total de 4. Deux tirages donnent 0 : + + − − et + − + −. Les neuf autres donnent 2. La somme vaut $5 \times 4 + 9 \times 2 = 38$, et la complexité $38 / 16 / 4 \approx 0{,}594$.
:::

:::attention
On choisit le meilleur modèle après chaque tirage, puis on fait la moyenne. Dans l'autre ordre, on trouverait zéro pour toutes les familles.
:::

:::point id=P2 type=nombre reponse="0.5"
Deux points. La famille contient « tout + » et « tout − ». Quelle est sa complexité ?
:::

## La même famille, d'autres points {#S4}

Ce programme calcule la complexité des seuils pour plusieurs placements. Il essaie tous les tirages, sans hasard.

:::python
```python
from itertools import product

def etiquetages(X):
    seuils = [min(X) - 1] + X
    return {tuple(1 if x > t else -1 for x in X) for t in seuils}

def complexite(X):
    F, n, total = etiquetages(X), len(X), 0
    for tirage in product((-1, 1), repeat=n):
        total += max(sum(a * b for a, b in zip(f, tirage)) for f in F)
    return total / (2**n * n)

for nom, X in (
    ('quatre points séparés', [1, 2, 3, 4]),
    ('deux endroits', [1, 1, 3, 3]),
    ('un seul endroit', [2, 2, 2, 2]),
    ('huit points séparés', [1, 2, 3, 4, 5, 6, 7, 8]),
):
    print(f'{nom:22s} {complexite(X):.3f}')
```
:::

Avec quatre points, on passe de 0,594 à 0,438, puis à 0,375. La famille n'a pas changé : les points confondus lui laissent moins de réponses différentes. Avec huit points séparés, on trouve 0,456 : plus il y a de points, plus il est difficile de tout réciter.

La dimension de Vapnik-Tchervonenkis ne voit pas ces différences. Elle retient le placement le plus favorable à la famille.

:::propriete id=prop-majorant titre="Un majorant qui lit les données"
Soit la famille $f(x) = a\,x$, avec $a$ entre $-1$ et $1$. Sur les points $x_1, \dots, x_n$, sa complexité vaut au plus $\frac{1}{n}\sqrt{x_1^2 + \dots + x_n^2}$.
:::

:::demonstration de=prop-majorant
Pour un tirage donné, notons $T = \sum \sigma_i x_i$. Le total du modèle vaut $a\,T$. Il est le plus grand pour $a = 1$ ou $a = -1$, et vaut alors $|T|$. La complexité est donc $E[|T|] / n$.

Développons : $T^2 = \sum \sigma_i^2 x_i^2 + \sum_{i \neq j} \sigma_i \sigma_j x_i x_j$. Chaque $\sigma_i^2$ vaut $1$. Pour $i \neq j$, les signes sont indépendants, donc $E[\sigma_i \sigma_j] = 0$. Il reste $E[T^2] = \sum x_i^2$.

La variance de $|T|$ est positive ou nulle, donc $E[|T|]^2 \leq E[T^2]$. On prend la racine, puis on divise par $n$.
:::

Si tous les points ont une valeur absolue d'au plus $B$, ce majorant ne dépasse pas $B / \sqrt{n}$. L'échelle des données et leur nombre apparaissent tous les deux.

La mesure a aussi été faite chez des humains. En 2009, Zhu, Rogers et Gibson font apprendre des étiquettes tirées au hasard, sans prévenir les participants. Selon une présentation de l'étude, la complexité est plus forte pour des mots que pour des formes, et baisse quand le nombre d'exemples augmente.

:::point id=P3 type=nombre reponse="4"
Six points, répartis sur trois endroits d'une droite. Combien d'étiquetages différents les seuils (− à gauche, + à droite) produisent-ils ?
:::

## De la souplesse à la garantie {#S5}

:::propriete id=prop-borne titre="Une garantie pour toute la famille"
Les modèles répondent $1$ ou $-1$. Les $n$ exemples sont tirés indépendamment, selon la même loi que les futurs points, et la famille est fixée avant de les voir. Alors, avec une probabilité d'au moins $1 - \delta$, pour tous les modèles de la famille à la fois :

$$\text{erreur vraie} \leq \text{erreur mesurée} + \hat{R}(F) + 3\sqrt{\frac{\ln(2/\delta)}{2n}}.$$

C'est un résultat classique, admis ici.
:::

Pour $n = 10\,000$ et $\delta = 0{,}05$, la marge vaut environ $0{,}04$. Pour $n = 1\,000$, elle vaut environ $0{,}13$.

:::attention
Un plafond haut ne dit pas que le modèle est mauvais. Il dit que cette garantie-là ne prouve rien.
:::

En 2016, Zhang et ses collègues montrent que des réseaux retrouvent toutes leurs étiquettes d'entraînement, même tirées au hasard. Cela suggère une complexité proche de 1, donc un plafond proche de 1 ou au-dessus. Avec ces étiquettes, l'erreur de test reste au niveau du hasard. Avec les vraies, le même réseau réussit. Le plafond est à peu près le même dans les deux cas : il ne peut pas expliquer la différence.

:::point id=P4 type=nombre reponse="0.17"
Erreur mesurée : 0,08. Complexité : 0,05. Marge : 0,04. Quel est le plafond de l'erreur vraie ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Zéro faute à l'entraînement : on signe ? »"
Un fournisseur montre un modèle sans aucune faute sur 5 000 exemples. Que demandes-tu ?

--- solution ---

Raisonne d'abord : zéro faute peut venir de la règle ou de la souplesse. Il faut séparer les deux.

« Je demande deux essais. Le premier : réentraîner le modèle avec des étiquettes tirées au hasard. S'il fait encore zéro faute, son score d'entraînement ne prouve rien. Le second : le tester sur des exemples neufs, mis de côté avant tout réglage. C'est ce second résultat qui décide. »
:::

## Récapitulatif {#S7}

:::resume
- Score : accords moins désaccords, par point.
- Complexité : le meilleur score face au hasard, en moyenne.
- On choisit après chaque tirage, puis on moyenne.
- D'autres points, une autre complexité.
- Erreur vraie : au plus erreur mesurée, plus complexité, plus marge.
- Un plafond au-dessus de 1 ne dit rien.
:::

:::references
- [zhu-2009] couvre : la mesure chez des humains. En anglais.
- [mkimura-human-rademacher] couvre : un résumé de cette étude. Source secondaire.
- [zhang-2016] couvre : des réseaux qui apprennent des étiquettes au hasard. En anglais.
- [zhang-2021] couvre : leur erreur de test. En anglais.
:::

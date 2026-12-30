## Vingt questions {#S1}

:::presentation
Un arbre pose des questions. Une forêt fait voter des centaines d'arbres. C'est simple, c'est solide sur des tableaux de données, et tu peux tout écrire toi-même en trente lignes.
:::

:::objectifs
- Mesurer le mélange d'un groupe et choisir une question.
- Construire un arbre, et savoir l'arrêter.
- Expliquer pourquoi une forêt bat un arbre.
- Connaître leurs limites : l'escalier, l'importance trompeuse.
:::

## Choisir la question {#S2}

:::definition id=def-gini titre="Impureté de Gini"
Dans un groupe où les étiquettes ont les parts $p_1, \dots, p_m$, l'impureté vaut $1 - \sum p_i^2$. Avec deux étiquettes, elle s'écrit $2p(1 - p)$. Après une coupe, on prend la moyenne des deux côtés, pondérée par leur nombre d'exemples.
:::

:::propriete id=prop-gain titre="Couper n'augmente jamais l'impureté"
La moyenne pondérée après une coupe est toujours inférieure ou égale à l'impureté de départ. Elles sont égales seulement si les deux côtés ont la même part de défauts.
:::

:::demonstration de=prop-gain
On note $a$ la part des exemples à gauche, $p$ et $q$ les parts de défauts des deux côtés. Avant la coupe, la part vaut $m = a p + (1 - a) q$. La baisse vaut
$$2m(1 - m) - 2ap(1 - p) - 2(1 - a)q(1 - q) = 2(a p^2 + (1 - a) q^2 - m^2)$$
Le terme entre parenthèses est la moyenne des carrés moins le carré de la moyenne : une variance, égale à $a(1 - a)(p - q)^2$. Elle est positive, et nulle seulement si $p = q$.
:::

:::point id=P1 type=nombre reponse="0.18"
Dix dossiers : 9 remboursés, 1 en défaut. Quelle est l'impureté ?
:::

## Faire pousser l'arbre {#S3}

:::methode titre="Construire un arbre"
1. Essaie chaque colonne et chaque seuil.
2. Garde la coupe qui laisse la plus petite impureté.
3. Recommence dans chaque côté.
4. Arrête-toi si le groupe est pur, trop petit, ou trop profond.
5. Chaque feuille répond sa moyenne, ou son étiquette la plus fréquente.
:::

:::attention
Un arbre sans limite apprend tout par cœur. La profondeur et la taille minimale des feuilles se choisissent en validation croisée.
:::

:::point id=P2 type=nombre reponse="170"
Une feuille contient trois prix : 150, 170 et 190. Que répond l'arbre ?
:::

## Faire voter une forêt {#S4}

:::definition id=def-foret titre="Forêt aléatoire"
On fait pousser beaucoup d'arbres. Chacun apprend sur des exemples **tirés avec remise**. À chaque question, il ne regarde que quelques **colonnes tirées au sort**. La forêt répond la moyenne des arbres, ou leur vote.
:::

:::propriete id=prop-variance titre="Variance d'une moyenne d'arbres"
Si $n$ arbres ont chacun une variance $v$, et une corrélation $c$ deux à deux, leur moyenne a pour variance
$$c v + \frac{(1 - c) v}{n}$$
:::

:::demonstration de=prop-variance
La variance de la somme compte $n$ variances $v$ et $n(n - 1)$ covariances $c v$. On divise par $n^2$ :
$$\frac{n v + n(n - 1) c v}{n^2} = \frac{v}{n} + c v - \frac{c v}{n} = c v + \frac{(1 - c) v}{n}$$
:::

:::python
```python
import numpy as np

rng = np.random.default_rng(10)

def dossiers(n):
    X = rng.uniform(-1, 1, (n, 5))
    y = (X[:, 0] ** 2 + X[:, 1] ** 2 > 0.6).astype(int)
    faux = rng.uniform(size=n) < 0.15
    return X, np.where(faux, 1 - y, y)

def pousser(X, y, profondeur, m):
    if profondeur == 0 or len(y) < 4 or y.min() == y.max():
        return y.mean()
    mieux = (9, 0, X[:, 0].min())
    for j in rng.choice(5, m, replace=False):
        for s in np.quantile(X[:, j], [0.1, 0.25, 0.4, 0.5, 0.6, 0.75, 0.9]):
            g = X[:, j] <= s
            if g.all():
                continue
            p, q, a = y[g].mean(), y[~g].mean(), g.mean()
            mieux = min(mieux, (a * p * (1 - p) + (1 - a) * q * (1 - q), j, s))
    _, j, s = mieux
    g = X[:, j] <= s
    return j, s, pousser(X[g], y[g], profondeur - 1, m), pousser(X[~g], y[~g], profondeur - 1, m)

def reponse(arbre, x):
    while isinstance(arbre, tuple):
        j, s, gauche, droite = arbre
        arbre = gauche if x[j] <= s else droite
    return arbre

X, y = dossiers(200)
Xt, yt = dossiers(300)

def note(arbres):
    r = [np.mean([reponse(a, x) for a in arbres]) > 0.5 for x in Xt]
    return round(100 * np.mean(np.array(r) == yt), 1)

print('un petit arbre    ', note([pousser(X, y, 2, 5)]), '%')
print('un arbre profond  ', note([pousser(X, y, 12, 5)]), '%')
foret = []
for k in range(25):
    i = rng.integers(0, 200, 200)
    foret.append(pousser(X[i], y[i], 12, 2))
print('une forêt de 25   ', note(foret), '%')
```
:::

Dans ces dossiers inventés, 15 % des étiquettes sont fausses : à long terme, personne ne peut dépasser 85 %. La forêt s'en approche plus que l'arbre profond, avec les mêmes 200 dossiers. Change le nombre du tirage : elle reste devant presque à chaque fois.

:::point id=P3 type=nombre reponse="2"
Un arbre a une variance de 18. Quelle est celle de la moyenne de 9 arbres sans rien en commun ?
:::

## S'en servir {#S5}

:::definition id=def-boosting titre="Boosting"
Les arbres poussent l'un après l'autre. Chacun est petit, et apprend ce que la somme des précédents a raté. On ajoute seulement une fraction de sa correction. Trop de tours finissent par surapprendre : on arrête quand l'erreur de validation remonte.
:::

:::propriete id=prop-absents titre="Un tiers d'absents"
Quand on tire $n$ exemples parmi $n$, avec remise, la probabilité qu'un exemple donné ne sorte jamais tend vers $1/e$, soit environ 37 %.
:::

:::demonstration de=prop-absents
À chaque tirage, il est évité avec la probabilité $1 - 1/n$. Les tirages sont indépendants : la probabilité de l'éviter $n$ fois vaut $(1 - 1/n)^n$. Son logarithme $n \ln(1 - 1/n)$ tend vers $-1$. La limite est donc $e^{-1}$.
:::

:::point id=P4 type=nombre reponse="74"
200 dossiers. Environ 37 % ne sont pas tirés par un arbre. Combien ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Une forêt, en deux minutes »"
Une image, une raison, une limite.

--- solution ---

« Un arbre pose des questions et coupe les données en groupes de moins en moins mélangés. Il est lisible, mais il change beaucoup d'un tirage à l'autre. Une forêt en fait pousser des centaines, chacun sur d'autres exemples et d'autres colonnes, puis fait la moyenne. Les erreurs qui ne se ressemblent pas s'annulent. Deux limites : elle ne sait pas prolonger une tendance, et chaque décision est plus difficile à expliquer. »
:::

## Récapitulatif {#S7}

:::resume
- L'arbre garde la coupe qui laisse le moins de mélange.
- Trop profond, il récite.
- La forêt fait la moyenne d'arbres différents.
- Plus ils se ressemblent, moins elle gagne.
- Un arbre ne prolonge pas une tendance.
:::

:::references
- [mit-6-036] couvre : arbres, ensembles. En anglais.
- [stanford-cs229] couvre : arbres, forêts, boosting. En anglais.
:::

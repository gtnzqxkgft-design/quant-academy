## Deux villages {#S1}

:::presentation
Beaucoup de frontières séparent deux groupes. Une seule laisse le plus de place des deux côtés. Tu vas apprendre à la trouver, à tolérer quelques erreurs, puis à la courber sans calculer une seule colonne de plus.
:::

:::objectifs
- Expliquer la marge maximale et les vecteurs de support.
- Calculer une perte charnière et régler C.
- Utiliser un noyau pour courber la frontière.
- Savoir quand cette machine est un bon choix.
:::

## La rue la plus large {#S2}

:::definition id=def-marge titre="Marge et vecteurs de support"
La frontière est $w \cdot x + b = 0$. On fixe l'échelle : les points les plus proches ont un score de $1$ ou de $-1$. Ce sont les **vecteurs de support**. La rue entre les deux bords est la **marge**.
:::

:::propriete id=prop-largeur titre="Largeur de la rue"
La distance d'un point $x$ à la frontière vaut $\lvert w \cdot x + b \rvert / \lVert w \rVert$. La marge vaut donc $2 / \lVert w \rVert$.
:::

:::demonstration de=prop-largeur
Le vecteur $w$ est perpendiculaire à la frontière. On va de $x$ à la frontière en ligne droite : on arrive au point $x - t\,w / \lVert w \rVert$, où $\lvert t \rvert$ est la distance. Son score est nul : $w \cdot x + b - t \lVert w \rVert = 0$. Donc $t = (w \cdot x + b) / \lVert w \rVert$. Pour un score de $1$ ou de $-1$, la distance vaut $1 / \lVert w \rVert$, une fois de chaque côté.
:::

Élargir la rue revient à rendre $\lVert w \rVert$ petit, tout en gardant chaque exemple du bon côté : $y_i (w \cdot x_i + b) \geq 1$.

:::point id=P1 type=nombre reponse="0.2"
w = (6 ; 8). Quelle est la largeur de la rue ?
:::

## Tolérer des erreurs {#S3}

:::definition id=def-charniere titre="Perte charnière"
Pour une étiquette $y$ égale à $1$ ou $-1$ et un score $s$, elle vaut $\max(0,\ 1 - y s)$. Elle est nulle hors de la rue, du bon côté. On minimise
$$\frac{1}{2} \lVert w \rVert^2 + C \sum_i \max(0,\ 1 - y_i s_i)$$
:::

:::attention
Un C grand punit chaque erreur : la rue rétrécit. Un C petit accepte des exemples dans la rue : elle s'élargit.
:::

:::point id=P2 type=nombre reponse="0.7"
Étiquette 1, score 0,3. Quelle est la perte charnière ?
:::

## Courber la frontière {#S4}

:::definition id=def-noyau titre="Noyau"
Un **noyau** $k(x, z)$ donne le produit scalaire de deux points après transformation, sans calculer cette transformation. Les plus courants : $(x \cdot z + 1)^d$, et le noyau **gaussien** $\exp(-g \lVert x - z \rVert^2)$.
:::

:::propriete id=prop-carre titre="Un carré cache trois colonnes"
Dans le plan, $(x \cdot z)^2$ est le produit scalaire de $(x_1^2,\ \sqrt{2}\,x_1 x_2,\ x_2^2)$ et de $(z_1^2,\ \sqrt{2}\,z_1 z_2,\ z_2^2)$.
:::

:::demonstration de=prop-carre
On développe : $(x_1 z_1 + x_2 z_2)^2 = x_1^2 z_1^2 + 2 x_1 x_2 z_1 z_2 + x_2^2 z_2^2$. Le terme du milieu s'écrit $(\sqrt{2}\,x_1 x_2)(\sqrt{2}\,z_1 z_2)$. On reconnaît le produit scalaire annoncé.
:::

La solution s'écrit $w = \sum_i a_i y_i x_i$, où $a_i$ est nul sauf pour les vecteurs de support. Le score d'un point nouveau devient $\sum_i a_i y_i k(x_i, x)$ : seul le noyau est nécessaire.

:::python
```python
import numpy as np

rng = np.random.default_rng(2)

def points(n):
    X = rng.uniform(-2, 2, (n, 2))
    y = np.where((X ** 2).sum(axis=1) < 1.7, 1, -1)
    return X, np.where(rng.uniform(size=n) < 0.05, -y, y)

def droit(A, B):
    return A @ B.T + 1

def gauss(g):
    def k(A, B):
        d = (A ** 2).sum(1)[:, None] + (B ** 2).sum(1) - 2 * A @ B.T
        return np.exp(-g * d) + 1
    return k

X, y = points(150)
Xt, yt = points(1000)
C = 1

for nom, k in [('droite', droit), ('g = 1', gauss(1)), ('g = 200', gauss(200))]:
    Q = k(X, X) * np.outer(y, y)
    a = np.zeros(150)
    pas = 1 / np.linalg.eigvalsh(Q)[-1]
    for tour in range(2000):
        a = np.clip(a + pas * (1 - Q @ a), 0, C)
    appris = np.mean(np.sign(k(X, X) @ (a * y)) == y)
    test = np.mean(np.sign(k(Xt, X) @ (a * y)) == yt)
    print(f'{nom:8s} appris {appris:4.0%}   test {test:4.0%}   supports {np.sum(a > 1e-6):3d}')
```
:::

La droite échoue : les points forment un rond. Le noyau gaussien réussit. Avec un g énorme, tout est appris par cœur, et presque chaque exemple devient un vecteur de support.

:::point id=P3 type=nombre reponse="64"
Noyau (produit scalaire)². Points (1 ; 1) et (4 ; 4). Combien vaut-il ?
:::

## S'en servir {#S5}

:::methode titre="Entraîner cette machine"
1. Mets toutes les colonnes à la même échelle.
2. Commence sans noyau.
3. Essaie le noyau gaussien si la frontière semble courbe.
4. Choisis C et g ensemble, de dix en dix, en validation croisée.
5. Compte les vecteurs de support : s'ils sont presque tous là, change les réglages.
:::

:::attention
Le noyau compare tous les exemples entre eux. Le tableau grandit comme le carré de leur nombre : à partir de quelques dizaines de milliers, change de modèle.
:::

:::point id=P4 type=nombre reponse="6"
4 étiquettes, une machine par paire. Combien de machines ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Machine à vecteurs de support, ou régression logistique ? »"
Un point commun, une différence, un choix.

--- solution ---

« Sans noyau, les deux tracent une frontière droite, avec un frein sur les poids. La logistique écoute tous les exemples et donne une probabilité. L'autre n'écoute que les exemples proches de la frontière, et donne une distance. Si j'ai besoin d'une probabilité, je prends la logistique. Si la frontière est courbe et que j'ai peu d'exemples, j'essaie un noyau. Dans les deux cas, je mets les colonnes à l'échelle et je choisis le réglage en validation. »
:::

## Récapitulatif {#S7}

:::resume
- La frontière la plus loin des points les plus proches.
- Largeur : deux, divisé par la longueur de w.
- Perte charnière : ce qui manque pour atteindre 1.
- C grand : rue étroite.
- Un noyau courbe la frontière sans créer de colonnes.
:::

:::references
- [mit-6-036] couvre : marge, séparation linéaire. En anglais.
- [stanford-cs229] couvre : machines à vecteurs de support, noyaux. En anglais.
:::

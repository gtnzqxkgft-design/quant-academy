## Plus 48, moins 47 {#S1}

:::presentation
Tu connais ridge et lasso, et tu sais pourquoi on freine. Sur des données financières, les colonnes se ressemblent beaucoup, et le signal est minuscule. Ce chapitre va plus loin : ce que ridge fait à chaque direction, l'ordre dans lequel lasso fait entrer les colonnes, ce qui arrive aux jumelles, et comment choisir la force du frein sans regarder demain. Les chiffres sont inventés.
:::

:::objectifs
- Dire quelle part de chaque direction ridge conserve.
- Lire un chemin de régularisation, et calculer où il commence.
- Reconnaître un choix fragile entre des colonnes jumelles.
- Choisir un frein sur plusieurs périodes, avec une marge.
:::

## Freiner les directions pauvres {#S2}

:::propriete id=prop-ridge titre="La solution de ridge"
On minimise $\lVert y - Xw \rVert^2 + k \lVert w \rVert^2$, avec $k > 0$. La solution est unique : $w = (X^\top X + kI)^{-1} X^\top y$. Dans une direction propre de $X^\top X$, de valeur propre $d$, elle garde la part $\frac{d}{d + k}$ du poids sans frein.
:::

:::demonstration de=prop-ridge
Le gradient vaut $-2X^\top(y - Xw) + 2kw$. Il s'annule quand $(X^\top X + kI)w = X^\top y$. La fonction est convexe, donc ce point est le minimum. Les valeurs propres de $X^\top X + kI$ valent $d + k > 0$ : la matrice s'inverse toujours. Dans une direction propre, l'équation devient $(d + k)w = c$, au lieu de $d\,w = c$ sans frein. Le rapport des deux solutions est $\frac{d}{d + k}$.
:::

:::point id=P1 type=nombre reponse="0.75"
Une direction a une force de 3, et le frein vaut 1. Quelle part du poids ridge conserve-t-il dans cette direction ?
:::

## Le chemin du lasso {#S3}

:::propriete id=prop-lasso titre="Le seuillage doux"
Pour une seule colonne à l'échelle, dont le poids sans frein vaut $z$, le minimum de $\frac{1}{2}(w - z)^2 + k \lvert w \rvert$ est $z - k$ si $z > k$, $z + k$ si $z < -k$, et $0$ sinon.
:::

:::demonstration de=prop-lasso
Pour $w > 0$, la dérivée est $w - z + k$. Elle s'annule en $z - k$, qui est positif seulement si $z > k$. Pour $w < 0$, elle vaut $w - z - k$, et s'annule en $z + k$, négatif seulement si $z < -k$. Entre les deux, la fonction descend jusqu'à $0$ depuis la gauche, puis remonte : le minimum est en $0$.
:::

:::point id=P2 type=nombre reponse="0.07"
Trois colonnes à l'échelle ont pour liens avec la réponse 0,02, −0,07 et 0,05. À partir de quel frein lasso met-il tous les poids à zéro ?
:::

## Des colonnes qui se ressemblent {#S4}

:::definition id=def-elastic titre="Elastic net"
C'est la somme des deux freins : $k_1 \lVert w \rVert_1 + k_2 \lVert w \rVert^2$. Le premier élimine des colonnes. Le second partage le poids entre celles qui se ressemblent.
:::

:::point id=P3 type=nombre reponse="2"
Avec elastic net, on enlève 1 au poids, puis on le divise par 1 + 1. Le poids sans frein vaut 5. Combien reste-t-il ?
:::

## Choisir le frein dans le temps {#S5}

Fabriquons 1 500 jours et 24 colonnes, réunies en six groupes de quatre voisines. Seuls deux groupes comptent, et ils expliquent environ 2 % des variations. On avance la coupure cinq fois.

:::python
```python
import numpy as np

g = np.random.default_rng(12)
n, groupes, voisines = 1500, 6, 4
base = g.normal(size=(n, groupes))
x = np.repeat(base, voisines, axis=1) + 0.35 * g.normal(size=(n, 24))
y = 0.11 * base[:, 0] - 0.09 * base[:, 3] + g.normal(size=n)

def apprendre(a, b, k1, k2):
    """Elastic net, colonne après colonne. a, b : corrélations, liens."""
    w = np.zeros(len(b))
    for _ in range(60):
        for j in range(len(b)):
            z = b[j] - a[j] @ w + w[j]
            w[j] = np.sign(z) * max(abs(z) - k1, 0) / (1 + k2)
    return w

def note(k1, k2):
    notes, gardees = [], []
    for fin in (500, 700, 900, 1100, 1300):
        ap, no = slice(0, fin), slice(fin, fin + 200)
        m, s = x[ap].mean(axis=0), x[ap].std(axis=0)       # le passé seulement
        xa, xn = (x[ap] - m) / s, (x[no] - m) / s
        moy = y[ap].mean()
        w = apprendre(xa.T @ xa / fin, xa.T @ (y[ap] - moy) / fin, k1, k2)
        e = np.sum((y[no] - moy - xn @ w) ** 2)
        notes.append(1 - e / np.sum((y[no] - moy) ** 2))
        gardees.append(np.count_nonzero(w))
    return (100 * np.mean(notes), 100 * np.std(notes, ddof=1) / 5 ** 0.5,
            np.mean(gardees))

print('frein                note  erreur type  colonnes')
for nom, k1, k2 in (('presque aucun', 0, 0.001), ('ridge moyen', 0, 1),
                    ('ridge fort', 0, 10), ('lasso faible', 0.01, 0),
                    ('lasso moyen', 0.04, 0), ('elastic net', 0.04, 1),
                    ('lasso très fort', 0.2, 0)):
    r, e, c = note(k1, k2)
    print(f'{nom:17s} {r:5.2f} %     {e:5.2f} %      {c:4.1f}')
```
:::

Sans frein, le modèle fait pire que la simple moyenne : −2,52 %. Avec un frein, la note devient positive, mais regarde l'erreur type : elle est aussi grande que la note. Ces cinq périodes ne permettent pas de désigner un vainqueur.

La règle s'applique alors toute seule. Le meilleur est « ridge moyen », à 0,72 %, avec une erreur type de 0,86 %. « Ridge fort » passe largement la barre, et sa note tremble trois fois moins : on le préfère. Si l'on veut peu de colonnes, elastic net en garde 7 en moyenne, alors que 8 sont vraiment utiles. Lasso seul n'en garde que 3 ou 4 : il a choisi parmi les voisines.

:::point id=P4 type=nombre reponse="0.008"
Le meilleur frein a une note de 0,010, avec une erreur type de 0,002. On accepte tout frein à moins d'une erreur type du meilleur. Quelle est la note minimale acceptée ?
:::

:::attention
Mets les colonnes à l'échelle avec la moyenne et l'écart type du passé seulement. Dans le programme, `m` et `s` ne voient jamais la période notée.
:::

## Comme un quant {#S6}

:::exemple titre="« Deux cents facteurs, et un an pour convaincre »"
Un gérant te confie deux cents facteurs, dont beaucoup se ressemblent. Il veut un modèle qu'il pourra expliquer. Comment procèdes-tu ?

--- solution ---

« Je regarde d'abord les corrélations entre facteurs. Je m'attends à trouver une vingtaine de familles : valeur, taille, tendance…

Je mets la dernière année de côté. Sur le reste, j'avance la coupure par trimestre, et je compare trois modèles : une moyenne simple par famille, ridge sur tout, elastic net.

Pour chacun, je choisis le frein le plus fort à moins d'une erreur type du meilleur. Puis je relance sur cinquante morceaux du passé, pour savoir quelles familles reviennent toujours.

Si les notes se valent, je lui présente la moyenne par famille : il pourra l'expliquer en une phrase. Et je lui donne la note sur la dernière année, regardée une seule fois. »
:::

## Récapitulatif {#S7}

:::resume
- Ridge garde $d / (d + k)$ de chaque direction.
- Lasso soustrait, et s'arrête à zéro.
- La colonne la plus liée entre la première.
- Deux jumelles : un choix fragile.
- Elastic net garde les groupes.
- Plusieurs périodes, une marge, le frein le plus fort.
- L'échelle s'apprend sur le passé.
:::

:::references
- [stanford-cs229] couvre : la régularisation et la sélection d'un modèle. En anglais.
- [mit-18-05] couvre : l'erreur type et les tests après un choix. En anglais.
:::

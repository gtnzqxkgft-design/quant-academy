## « Grâce à quoi ? » {#S1}

:::presentation
Une régression se lit. Un boosting de mille arbres, non. Pourtant, un chef, un client ou un investisseur te demandera toujours pourquoi le modèle dit ce qu'il dit. Ce chapitre te donne quatre outils qui marchent sur n'importe quel modèle : mélanger une colonne, tracer son effet, vérifier qu'il tient chaque année, et construire une explication qui pourrait avoir tort. Les chiffres sont inventés.
:::

:::objectifs
- Mesurer l'importance d'une colonne, ou d'une famille de colonnes.
- Tracer une dépendance partielle, et dire où elle ne vaut rien.
- Vérifier qu'une importance tient d'une année à l'autre.
- Proposer une explication économique, et la mettre à l'épreuve.
:::

## Mélanger pour comprendre {#S2}

:::definition id=def-importance titre="L'importance par permutation"
Sur des jours que le modèle n'a pas appris, on mélange les valeurs d'une colonne et l'on note de nouveau, sans réentraîner. L'importance est la hausse de l'erreur.
:::

:::propriete id=prop-poids titre="Pourquoi les jumelles se cachent"
Si une colonne de variance 1 porte un poids $w$ dans une régression juste, la mélanger ajoute $2 w^2$ à l'erreur carrée moyenne. Partagé entre deux colonnes jumelles, le poids devient $\frac{w}{2}$ pour chacune, et l'importance de chacune tombe à $\frac{w^2}{2}$.
:::

:::demonstration de=prop-poids
Mélanger remplace la valeur $x$ par celle $x'$ d'un autre jour. La prévision change de $w(x' - x)$. Si l'erreur du modèle n'a aucun lien avec les colonnes, l'erreur carrée augmente de la moyenne de $w^2 (x' - x)^2$. Or $x$ et $x'$ sont sans lien et de variance 1, donc la moyenne de $(x' - x)^2$ vaut 2. Avec un poids $\frac{w}{2}$, on obtient $2 \times \frac{w^2}{4}$.
:::

:::point id=P1 type=nombre reponse="20"
L'erreur d'un modèle vaut 60. Quand on mélange une colonne, elle passe à 72. De combien augmente-t-elle, en % ?
:::

## L'effet d'une colonne {#S3}

:::definition id=def-partielle titre="La dépendance partielle"
On force une colonne à la valeur $v$ sur toutes les lignes, en gardant le reste, et l'on prend la moyenne des prévisions. En faisant varier $v$, on obtient une courbe.
:::

:::attention
La courbe est tracée partout, même là où il n'y a aucune donnée. Dessine toujours les jours observés sous la courbe, et arrête-la quand ils s'arrêtent.
:::

:::point id=P2 type=nombre reponse="4"
On force une colonne à la même valeur sur trois lignes. Le modèle prévoit 1, 2 et 9. Combien vaut la dépendance partielle ?
:::

## Vrai chaque année ? {#S4}

Fabriquons huit années. La tendance a un petit effet chaque année, et elle a une jumelle. Une « mode » marche les quatre premières années, puis s'éteint. Chaque année, on apprend sur les trois précédentes, et l'on mesure les importances sur l'année neuve.

:::python
```python
import numpy as np

g = np.random.default_rng(4)
noms = ['tendance', 'jumelle', 'mode', 'hasard']
n = 4000

def annee(k):
    x = g.normal(size=(n, 4))
    x[:, 1] = 0.97 * x[:, 0] + 0.24 * x[:, 1]
    y = 0.22 * x[:, 0] + (0.25 if k <= 4 else 0) * x[:, 2] + g.normal(size=n)
    return x, y

ans = [annee(k) for k in range(1, 9)]

def erreur(w, x, y):
    return np.mean((y - x @ w) ** 2)

def importance(w, x, y, colonnes):
    hausses = []
    for _ in range(5):
        m = x.copy()
        m[:, colonnes] = x[np.ix_(g.permutation(n), colonnes)]
        hausses.append(erreur(w, m, y) / erreur(w, x, y) - 1)
    return 100 * np.mean(hausses)

print('année' + ''.join(f'{c:>10s}' for c in noms) + '   les deux tendances')
for k in range(3, 8):
    xa = np.concatenate([ans[i][0] for i in range(k - 3, k)])
    ya = np.concatenate([ans[i][1] for i in range(k - 3, k)])
    w = np.linalg.solve(xa.T @ xa + 600 * np.eye(4), xa.T @ ya)
    x, y = ans[k]
    print(f'{k + 1:5d}' + ''.join(f'{importance(w, x, y, [j]):9.1f}%'
                                  for j in range(4))
          + f'{importance(w, x, y, [0, 1]):12.1f}%')
```
:::

Lis la colonne « mode ». L'année 4, elle domine tout, avec 11,1 %. L'année suivante, elle tombe à 1,1 % : le modèle y croit encore, mais la réalité a changé. C'est exactement ce que l'on cherche à voir, année par année.

Compare maintenant la tendance et sa jumelle. Séparément, elles semblent modestes : environ 3 % et 1 %. Brouillées ensemble, elles coûtent entre 7 et 9 %, chaque année. La vraie force du modèle était là, cachée par la copie. Et la colonne « hasard » reste à zéro : la mesure est honnête.

:::point id=P3 type=nombre reponse="0.6"
Cinq colonnes sont classées deux années de suite. La somme des carrés des changements de rang vaut 8. Combien vaut l'accord $1 - \frac{6 \times 8}{5 \times 24}$ ?
:::

## Raconter sans inventer {#S5}

:::methode titre="Une explication qui peut avoir tort"
1. **Nomme** celui qui paie : pour éviter un risque, par habitude, ou parce qu'il y est obligé.
2. **Écris** ce que l'on devrait voir d'autre, si c'était vrai.
3. **Vérifie** cette autre chose, sur des données qui n'ont pas servi.
4. **Annonce** le signe qui te ferait abandonner.
:::

:::point id=P4 type=nombre reponse="3"
Dans un modèle à poids, l'ancienneté a un poids de 0,5. Un client a 12 ans d'ancienneté, la moyenne est de 6. De combien de points l'ancienneté change-t-elle sa note, par rapport au client moyen ?
:::

## Comme un quant {#S6}

:::exemple titre="« Expliquez-moi ce modèle en deux minutes »"
Un investisseur hésite à te confier de l'argent. Ton modèle est un boosting de trois cents petits arbres. Que lui dis-tu ?

--- solution ---

« Il utilise trente informations, qui forment cinq familles. Voici ce que l'on perd quand on brouille chaque famille, année par année. Deux d'entre elles comptent chaque année : la tendance, et le prix par rapport aux bénéfices. Les trois autres apportent peu.

L'effet de la tendance n'est pas une droite : il s'inverse quand la hausse devient extrême. Je ne m'y fie que là où j'ai assez de jours.

Pourquoi cela rapporte-t-il ? Parce que beaucoup d'investisseurs réagissent lentement aux bonnes nouvelles. Si c'est vrai, l'effet doit être plus fort sur les entreprises peu suivies, et c'est ce que l'on observe.

J'arrêterai si cette différence disparaît deux années de suite. »
:::

## Récapitulatif {#S7}

:::resume
- Mélanger une colonne, mesurer la hausse de l'erreur.
- Les jumelles se cachent : mélange par familles.
- Une courbe, et les jours observés dessous.
- Plate en moyenne, peut-être pas pour chacun.
- Année par année, et sans la plus belle.
- Prévoir n'est pas causer.
- Une explication doit pouvoir avoir tort.
:::

:::references
- [stanford-cs229] couvre : l'analyse des erreurs et le retrait de composants d'un modèle. En anglais.
- [mit-18-05] couvre : la corrélation et ses limites. En anglais.
:::

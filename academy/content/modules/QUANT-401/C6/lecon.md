## Sept fois trop peu {#S1}

:::presentation
Pour mesurer le risque d'un portefeuille, il faut savoir comment toutes ses actions bougent ensemble. Avec des centaines d'actions, on manque toujours de données. Un modèle de risque passe par quelques facteurs : c'est l'outil quotidien des fonds quantitatifs.
:::

:::objectifs
- Reconstruire une covariance à partir d'expositions.
- Séparer le risque commun du risque propre.
- Couvrir une exposition et combiner deux paris.
- Vérifier un modèle et connaître ses points faibles.
:::

## Reconstruire la covariance {#S2}

:::definition id=def-modele titre="Modèle de risque factoriel"
Chaque rendement s'écrit $r = B f + \varepsilon$. On en tire

$$\Sigma = B F B^{T} + D$$

- $B$ : expositions des actions aux facteurs.
- $F$ : covariance des facteurs.
- $D$ : variances propres, sur la diagonale.
:::

:::propriete id=prop-somme titre="Deux sources séparées"
Si les risques propres n'ont de lien ni avec les facteurs, ni entre eux, la covariance des rendements est la somme $B F B^{T} + D$.
:::

:::demonstration de=prop-somme
Les facteurs et les risques propres sont sans lien, donc $\mathrm{Cov}(r) = \mathrm{Cov}(B f) + \mathrm{Cov}(\varepsilon)$. Le premier terme vaut $B F B^{T}$. Le second est diagonal, puisque les risques propres sont supposés sans lien entre eux : c'est $D$.
:::

:::point id=P1 type=nombre reponse="60"
Volatilité du facteur : 10 %. Expositions : 1,5 et 0,4. Covariance des deux actions, en % au carré ?
:::

## Commun ou propre ? {#S3}

:::propriete id=prop-decoupe titre="Découper le risque d'un portefeuille"
Pour des poids $w$, on note $x = B^{T} w$ les expositions du portefeuille. Sa variance vaut

$$x^{T} F x + w^{T} D w$$

La première partie est le risque **factoriel**, la seconde le risque **spécifique**.
:::

Avec $n$ lignes égales de même risque propre $s$, la seconde partie vaut $s^2 / n$ : elle fond quand $n$ grandit. La première ne dépend que des expositions.

:::point id=P2 type=nombre reponse="17" unite=%
Risque dû aux facteurs : 15 %. Risque propre : 8 %. Risque total, en % ?
:::

## S'en servir {#S4}

:::methode titre="Trois usages quotidiens"
1. **Couvrir** : vendre un indice ou un panier pour ramener une exposition au niveau voulu.
2. **Budgéter** : savoir quelle part de la variance vient de chaque facteur, $x_k (F x)_k$ rapporté au total.
3. **Comparer** : vérifier que le risque vient des choix du gérant, pas d'un pari oublié.
:::

:::point id=P3 type=nombre reponse="40"
Portefeuille de 50 M€, bêta 1,2. Bêta voulu : 0,4. Montant d'indice à vendre, en M€ ?
:::

## Quand il se trompe {#S5}

:::definition id=def-biais titre="Statistique de biais"
On divise chaque rendement observé par la volatilité annoncée pour ce jour-là. L'écart type de ces rapports doit être proche de 1. Au-dessus, le modèle sous-estime le risque.
:::

:::attention
Un modèle ne connaît que ses facteurs. Positions encombrées, liens entre deux titres d'une même société, changement brutal de régime : il faut des tests de crise à côté.
:::

:::point id=P4 type=nombre reponse="1,25"
Volatilité annoncée : 12 %. Observée : 15 %. Rapport observé ÷ annoncé ?
:::

## Comme en entretien {#S6}

Le portefeuille « le moins risqué » de 100 actions, calculé avec 120 mois de données :

```python
import numpy as np
g = np.random.default_rng(3)
T, N = 120, 100
b = g.normal(1, 0.3, N)
d = g.uniform(4, 9, N)
V = 25 * np.outer(b, b)
V += np.diag(d ** 2)
f = g.normal(0, 5, (T, 1))
u = g.normal(0, d, (T, N))
S = np.cov((f * b + u).T)
h = S.mean(0) / S.mean()
F = S.mean() * np.outer(h, h)
F += np.diag(np.diag(S - F))
def essai(nom, M):
    w = np.linalg.inv(M).sum(0)
    w /= w.sum()
    a = (w @ M @ w) ** 0.5
    v = (w @ V @ w) ** 0.5
    print(nom, round(float(a), 1),
          round(float(v), 1))
essai('complète', S)
essai('facteur ', F)
```

Premier nombre : le risque annoncé. Second : le vrai risque, que l'on connaît puisque c'est une simulation. La matrice complète annonce sept fois trop peu. Le modèle à un facteur se trompe beaucoup moins, et son portefeuille est vraiment moins risqué.

:::exemple titre="« Votre fonds est-il neutre ? »"
Fonds de 200 M€. Expositions : marché 0,05 ; taille −0,4 ; tendance 0,1. Volatilités : 16 %, 8 %, 10 %. Risque propre : 3 %. Facteurs sans lien entre eux.

--- solution ---

Marché : $0{,}05 \times 16 = 0{,}8$ %. Taille : $0{,}4 \times 8 = 3{,}2$ %. Tendance : $1$ %. Variance : $0{,}64 + 10{,}24 + 1 + 9 = 20{,}88$, soit un risque de 4,6 %. Le fonds est presque neutre au marché, mais près de la moitié de sa variance vient d'un pari sur les petites sociétés. Je demanderais s'il est voulu.
:::

## Récapitulatif {#S7}

:::resume
- Expositions, covariance des facteurs, risques propres.
- Le risque commun reste, le risque propre se dilue.
- On additionne des variances, jamais des volatilités.
- Neutre : seulement pour les facteurs du modèle.
- On compare sans cesse le risque observé au risque annoncé.
:::

:::references
- [bkm-investments] couvre : les modèles à un et plusieurs facteurs ; en anglais, ouvrage non ouvert.
- [mit-18-s096] couvre : les modèles de facteurs et la gestion des risques ; en anglais, cours avancé.
- [khandani-lo-2011] couvre : les pertes simultanées des fonds neutres en août 2007 ; en anglais, article non ouvert.
- [numpy-debutants] couvre : les tableaux du programme ; en anglais.
:::

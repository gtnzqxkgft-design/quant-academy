## La meilleure joueuse {#S1}

:::presentation
Un grand réseau peut réciter n'importe quoi, même des réponses fausses. Tu vas apprendre à l'en empêcher : des absents, des variantes, des signaux bien réglés. Et surtout, à doser.
:::

:::objectifs
- Programmer l'abandon aléatoire, et le désactiver au bon moment.
- Fabriquer des exemples sans changer leur réponse.
- Expliquer et programmer la normalisation par paquet.
- Choisir un remède, puis mesurer son effet.
:::

## L'abandon aléatoire {#S2}

:::definition id=def-abandon titre="Abandon aléatoire"
Pendant l'apprentissage, chaque neurone caché est éteint avec une probabilité $p$, au hasard et à chaque pas. Les autres sont divisés par $1 - p$. Pour prédire, on n'éteint personne.
:::

:::propriete id=prop-abandon titre="En moyenne, rien ne change"
Soit $x$ la valeur d'un neurone, et $y$ sa valeur après abandon. Alors $E[y] = x$, et la variance de $y$ vaut $x^2 p / (1 - p)$.
:::

:::demonstration de=prop-abandon
$y$ vaut $x / (1 - p)$ avec la probabilité $1 - p$, et 0 sinon. Donc $E[y] = x$. Puis $E[y^2] = (1 - p) \times x^2 / (1 - p)^2 = x^2 / (1 - p)$. La variance vaut $x^2 / (1 - p) - x^2 = x^2 p / (1 - p)$. Plus $p$ est grand, plus l'entraînement est bruité.
:::

:::point id=P1 type=nombre reponse="60"
100 neurones, 40 % éteints. Combien restent allumés, en moyenne ?
:::

## Fabriquer des exemples {#S3}

:::definition id=def-variantes titre="Augmentation de données"
On ajoute au fichier des versions transformées des exemples : miroir, petit décalage, léger bruit, changement de lumière. Une transformation est permise si elle ne change pas la bonne réponse.
:::

:::methode titre="Fabriquer sans tricher"
1. Coupe le fichier : apprentissage, validation, test.
2. Liste les transformations possibles, et regarde dix résultats à l'œil.
3. Transforme les exemples d'apprentissage seulement, au hasard et à chaque passage.
4. Mesure sur la validation d'origine.
:::

:::point id=P2 type=nombre reponse="600"
300 images. On ajoute le miroir de chacune. Combien d'images en tout ?
:::

## Normaliser en route {#S4}

:::definition id=def-norme titre="Normalisation par paquet"
Pour chaque neurone, on calcule la moyenne $m$ et l'écart type $s$ sur les exemples du paquet. On remplace $x$ par $z = (x - m) / s$, puis par $a z + b$, où $a$ et $b$ sont appris. Pour prédire, on utilise une moyenne et un écart type retenus pendant l'apprentissage.
:::

:::attention
La réponse à un exemple dépend alors des autres exemples du paquet. Avec de petits paquets, on normalise plutôt chaque exemple sur l'ensemble des neurones de la couche.
:::

:::point id=P3 type=nombre reponse="2"
Un neurone vaut 8. La moyenne du paquet vaut 5 et l'écart type 1,5. Combien vaut-il normalisé ?
:::

## Doser {#S5}

:::definition id=def-fonte titre="Fonte des poids"
À chaque pas, on multiplie tous les poids par $1 - h l$, où $h$ est le pas et $l$ la pénalité. Avec la descente ordinaire, c'est exactement la pénalité ridge.
:::

Soixante points, dont environ un sur sept porte une réponse **fausse**. Un réseau de cent neurones peut tout réciter. On le juge sur mille points neufs, sans faute.

:::python
```python
import numpy as np

def points(rng, n, fautes):
    X = rng.uniform(-1, 1, (n, 2))
    y = ((X ** 2).sum(axis=1) < 0.5) * 1.0
    return X, np.where(rng.random(n) < fautes, 1 - y, y)

def essai(graine, abandon=0, bruit=0, H=100, n=60):
    rng = np.random.default_rng(graine)
    X, y = points(rng, n, 0.15)
    Xt, yt = points(rng, 1000, 0)
    P = [rng.normal(0, 1, (2, H)), np.zeros(H), rng.normal(0, 0.14, H), 0.0]
    M, S = [0 * p for p in P], [0 * p for p in P]
    for t in range(1, 501):
        A = X + bruit * rng.normal(0, 1, X.shape)
        k = (rng.random((n, H)) >= abandon) / (1 - abandon)
        h = np.maximum(0, A @ P[0] + P[1]) * k
        e = (1 / (1 + np.exp(-(h @ P[2] + P[3]))) - y) / n
        r = np.outer(e, P[2]) * (h > 0) * k
        for i, g in enumerate((A.T @ r, r.sum(axis=0), h.T @ e, e.sum())):
            M[i] = 0.9 * M[i] + 0.1 * g
            S[i] = 0.99 * S[i] + 0.01 * g * g
            P[i] = P[i] - 0.01 * M[i] / (1 - 0.9 ** t) / (np.sqrt(S[i] / (1 - 0.99 ** t)) + 1e-8)
    juste = lambda X, y: np.mean((np.maximum(0, X @ P[0] + P[1]) @ P[2] + P[3] > 0) == y)
    return juste(X, y), juste(Xt, yt)

for nom, reglage in (('sans remède', {}), ('abandon 50 %', {'abandon': 0.5}), ('bruit léger', {'bruit': 0.1})):
    r = 100 * np.array([essai(g, **reglage) for g in range(8)]).mean(axis=0)
    print(f'{nom:13s} appris : {r[0]:4.0f} %   points neufs : {r[1]:4.1f} %')
```
:::

Sans remède, le réseau a presque tout appris, y compris les fautes : 99 % n'est pas une bonne nouvelle ici. Avec l'abandon, il en récite moins, et il se trompe moins sur les points neufs. Le gain est petit, deux ou trois points en moyenne sur huit tirages. Sur un seul tirage, il peut être nul ou négatif : c'est pour cela que l'on répète.

:::point id=P4 type=nombre reponse="49"
Un poids vaut 50. Le pas vaut 0,1 et la pénalité 0,2. Combien vaut-il après la fonte d'un pas ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Que fait model.eval() ? »"
Une question courte, qui trie vite les candidats.

--- solution ---

« Dans PyTorch, cette commande passe le réseau en mode prédiction. L'abandon s'arrête, et la normalisation par paquet utilise les moyennes retenues au lieu de celles du paquet. Si on l'oublie, la même image reçoit des réponses différentes. Elle ne coupe pas le calcul des pentes : pour cela, il faut une autre commande. »
:::

## Récapitulatif {#S7}

:::resume
- Des absents à l'entraînement, personne d'absent en service.
- Une transformation est permise si la réponse ne change pas.
- Couper d'abord, fabriquer ensuite.
- Normaliser garde le signal à la bonne taille.
- Un remède à la fois, mesuré en validation.
:::

:::references
- [stanford-cs231n] couvre : abandon aléatoire, augmentation de données, normalisation par lots. En anglais.
:::

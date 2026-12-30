## Deux guides en forêt {#S1}

:::presentation
Un grand modèle sait tout faire, et coûte cher à chaque réponse. Pour un travail précis et répété, on peut lui faire enseigner un modèle dix fois plus petit. Tu apprends pourquoi cela marche, comment le programmer, et comment mesurer ce que l'élève a perdu.
:::

:::objectifs
- Lire un avis, et régler sa température.
- Entraîner un élève sur les avis d'un maître.
- Mesurer ce qui est perdu, groupe par groupe.
- Décider où placer le petit et le grand modèle.
:::

## Un avis, pas une étiquette {#S2}

:::definition id=def-avis titre="Avis et température"
Pour des scores $z_1, \dots, z_K$, l'avis à la température $T$ donne à la réponse $i$ la chance $\frac{e^{z_i / T}}{\sum_j e^{z_j / T}}$. À $T = 1$, c'est l'avis d'origine.
:::

:::propriete id=prop-temperature titre="Ce que fait la température"
Le rapport des chances de deux réponses, à la température $T$, est le rapport d'origine à la puissance $1/T$. L'ordre ne change jamais. L'écart diminue quand $T$ augmente.
:::

:::demonstration de=prop-temperature
Le rapport vaut $e^{z_i/T} / e^{z_j/T} = e^{(z_i - z_j)/T} = \left(e^{z_i - z_j}\right)^{1/T}$. Un nombre plus grand que $1$ le reste à la puissance $1/T$ : le premier reste premier. À température $2$, on prend la racine carrée.
:::

:::point id=P1 type=nombre reponse="0.8" forme=probabilite
Une force de 16 pour A, de 1 pour B. À température 2, chaque force devient sa racine carrée. Quelle est la chance de A ?
:::

## Entraîner l'élève {#S3}

:::propriete id=prop-cible titre="Le meilleur élève copie l'avis entier"
Pour un avis $c$ fixé, la perte $-\sum_i c_i \ln q_i$ est la plus petite quand l'élève répond exactement $q = c$.
:::

:::demonstration de=prop-cible
Pour tout $x > 0$, on a $\ln x \le x - 1$. Donc $\sum_i c_i \ln \frac{q_i}{c_i} \le \sum_i c_i \left(\frac{q_i}{c_i} - 1\right) = \sum_i q_i - \sum_i c_i = 1 - 1 = 0$. Ainsi $-\sum_i c_i \ln q_i \ge -\sum_i c_i \ln c_i$, avec égalité si $q = c$. L'élève est donc poussé à copier aussi les hésitations du maître, pas seulement sa réponse.
:::

Six catégories, qui se ressemblent deux par deux. Le maître a appris sur 6 000 exemples corrigés. L'élève a dix fois moins de nombres. On l'entraîne de quatre façons.

:::python
```python
import numpy as np

rng = np.random.default_rng(0)
d, K = 12, 6                                          # 12 mesures, 6 catégories
centres = rng.normal(0, 1, (K, d))
centres[1::2] = centres[::2] + rng.normal(0, 0.45, (K // 2, d))   # voisines deux à deux

def exemples(n):
    y = rng.integers(0, K, n)
    return centres[y] + rng.normal(0, 1, (n, d)), y

def avis(z):
    e = np.exp(z - z.max(1, keepdims=True))
    return e / e.sum(1, keepdims=True)

def scores(P, X):
    h = np.tanh(X @ P[0] + P[1])
    return h, h @ P[2] + P[3]

def entrainer(X, cible, H, tours=400, pas=0.02):
    P = [rng.normal(0, 0.3, (d, H)), np.zeros(H), rng.normal(0, 0.3, (H, K)), np.zeros(K)]
    M, S = [0 * p for p in P], [0 * p for p in P]
    for t in range(1, tours + 1):
        i = rng.integers(0, len(X), 128)
        h, z = scores(P, X[i])
        e = (avis(z) - cible[i]) / 128                # l'avis de l'élève moins la cible
        r = (e @ P[2].T) * (1 - h * h)
        for k, G in enumerate((X[i].T @ r, r.sum(0), h.T @ e, e.sum(0))):
            M[k], S[k] = 0.9 * M[k] + 0.1 * G, 0.99 * S[k] + 0.01 * G * G
            m, s = M[k] / (1 - 0.9 ** t), S[k] / (1 - 0.99 ** t)
            P[k] = P[k] - pas * (1 - t / (tours + 1)) * m / (np.sqrt(s) + 1e-8)
    return P

X_test, y_test = exemples(4000)
def reussite(P):
    return 100 * np.mean(scores(P, X_test)[1].argmax(1) == y_test)

etiquette = np.eye(K)
X, y = exemples(6000)
maitre = entrainer(X, etiquette[y], 64, 800)
print(f'maître, {sum(p.size for p in maitre)} nombres : {reussite(maitre):.0f} %')

peu, y_peu = exemples(100)
beaucoup, _ = exemples(2000)                          # sans réponses
def demander(X):
    return avis(scores(maitre, X)[1])

essais = {
    '100 étiquettes':                (peu, etiquette[y_peu]),
    '100 avis du maître':            (peu, demander(peu)),
    '2000 réponses du maître':       (beaucoup, etiquette[demander(beaucoup).argmax(1)]),
    '2000 avis du maître':           (beaucoup, demander(beaucoup)),
}
for nom, (X, cible) in essais.items():
    eleve = entrainer(X, cible, 6)
    print(f'élève, {sum(p.size for p in eleve)} nombres, {nom:24s} : {reussite(eleve):.0f} %')
```
:::

Avec les mêmes cent exemples, l'élève passe de 56 % à 68 %, seulement parce qu'on lui a donné des avis au lieu d'étiquettes. Avec deux mille demandes sans réponse, remplies par le maître, il le rejoint : 72 % contre 71 %, un écart qui ne veut rien dire. Il a pourtant dix fois moins de nombres.

Quand les demandes sont nombreuses, la simple réponse du maître suffit presque : 71 % contre 72 %. L'avis complet aide surtout quand les exemples manquent.

:::point id=P2 type=nombre reponse="1.2"
Perte sur les vraies réponses : 2, avec un poids de 0,2. Perte sur les avis du maître : 1, avec un poids de 0,8. Quelle est la perte totale ?
:::

## Ce que l'on perd {#S4}

:::methode titre="Accepter ou refuser un élève"
1. Un test corrigé à la main, jamais montré à l'élève ni au maître.
2. Le score global, puis le score de chaque groupe.
3. Les erreurs graves, comptées à part.
4. L'écart est-il plus grand que le bruit du test ?
5. Seulement ensuite : le prix et la vitesse.
:::

:::point id=P3 type=nombre reponse="90" unite="%"
80 % des demandes sont courantes, et l'élève y réussit à 95 %. Les 20 % restantes sont rares, et il y réussit à 70 %. Quel est son score global, en % ?
:::

## Le bon modèle au bon endroit {#S5}

:::attention
Les réponses d'un modèle loué ne sont pas toujours utilisables pour en entraîner un autre. Lis le contrat avant de lancer le programme. Et les demandes de vrais clients restent des données personnelles.
:::

:::point id=P4 type=nombre reponse="1000" unite="milliers"
Fabriquer l'élève coûte 3 000 €. Le maître coûte 4 € par millier de demandes, l'élève 1 €. Au bout de combien de milliers est-ce remboursé ?
:::

## Comme en entretien {#S6}

:::exemple titre="« La facture du modèle a triplé »"
Deux millions de demandes par mois, et presque toutes se ressemblent.

--- solution ---

« Je commence par regarder les demandes : combien de types, et quelle part pour chacun. Si quelques types font l'essentiel, je fabrique un petit modèle pour eux. Je prends de vraies demandes, je demande son avis au grand modèle, et j'entraîne le petit dessus. Je garde à part un test corrigé à la main, et je compare groupe par groupe. En service, le petit répond, et passe la main quand il hésite. J'annonce l'économie avec les demandes passées au grand modèle comprises, pas sans elles. »
:::

## Récapitulatif {#S7}

:::resume
- Un avis contient plus qu'une étiquette.
- La température rapproche les chances.
- L'élève apprend sur de vraies demandes.
- On mesure groupe par groupe.
- Le petit répond, le grand prend le relais.
:::

:::references
- [arxiv-distillation] couvre : apprendre d'un avis plutôt que d'une étiquette, et la température. En anglais.
:::

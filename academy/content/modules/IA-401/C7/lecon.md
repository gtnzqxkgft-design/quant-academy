## Le trophée {#S1}

:::presentation
Un texte est une suite : chaque mot dépend des autres, parfois de très loin. Tu vas voir deux façons de lire. L'une résume au fur et à mesure. L'autre garde tout, et regarde au bon endroit.
:::

:::objectifs
- Calculer la mémoire d'un réseau récurrent, et dire pourquoi elle s'efface.
- Calculer une attention à la main : scores, poids, mélange.
- Décrire les étapes d'un transformeur.
- Choisir un réseau selon la forme des données.
:::

## Lire mot après mot {#S2}

:::definition id=def-recurrent titre="Réseau récurrent"
Il lit une suite pas à pas. À chaque pas, sa mémoire devient $h_t = f(U h_{t-1} + W x_t)$ : une part de l'ancienne, une part de la nouvelle entrée. Les poids $U$ et $W$ sont les mêmes à tous les pas.
:::

:::propriete id=prop-trace titre="La trace s'efface"
Avec une mémoire à un seul nombre et sans coupure, $h_t = u\,h_{t-1} + w\,x_t$ et $h_0 = 0$, on a $h_n = \sum_{t=1}^{n} u^{\,n-t}\, w\, x_t$. Si $|u| < 1$, la part du premier mot est multipliée par $u^{\,n-1}$ : elle tend vers zéro.
:::

:::demonstration de=prop-trace
Pour $n = 1$, $h_1 = w x_1$ : c'est vrai. Si la formule vaut pour $n$, alors $h_{n+1} = u\,h_n + w\,x_{n+1} = \sum_{t=1}^{n} u^{\,n+1-t}\, w\, x_t + w\,x_{n+1}$, qui est la formule pour $n + 1$. La part de $x_1$ y vaut $u^{\,n-1} w$, et une puissance d'un nombre plus petit que 1 tend vers zéro. La pente qui remonte jusqu'au premier mot est multipliée par la même puissance.
:::

:::attention
Si $|u| > 1$, c'est l'inverse : la pente explose. On la limite alors avant chaque pas. Les réseaux **LSTM** et **GRU** ajoutent des portes, qui laissent passer la mémoire presque intacte quand il le faut.
:::

:::point id=P1 type=nombre reponse="7"
La mémoire vaut 8. Elle garde la moitié, puis ajoute l'entrée, 3. Combien vaut-elle ensuite ?
:::

## Regarder au bon endroit {#S3}

:::definition id=def-attention titre="Attention"
Chaque mot a une **question** $q$, une **clé** $k$ et une **valeur** $v$. Le score d'un mot $j$ pour le mot $i$ est $s_{ij} = q_i \cdot k_j$, souvent divisé par la racine de leur taille. Une exponentielle, puis une division, donnent des poids $a_{ij}$ de somme 1. Le résultat est $\sum_j a_{ij} v_j$.
:::

:::point id=P2 type=nombre reponse="8"
Poids 0,6 et 0,4. Valeurs 10 et 5. Quel est le résultat de l'attention ?
:::

Une épreuve de mémoire. Une suite de nombres au hasard, dont **un seul** est marqué. À la fin : ce nombre était-il positif ? On allonge la suite, et on compare les deux façons de lire.

:::python
```python
import numpy as np

def suites(rng, n, L):
    X = np.zeros((n, L, 2))
    X[:, :, 0] = rng.normal(0, 1, (n, L))
    k = rng.integers(0, L, n)                      # la place du nombre marqué
    X[np.arange(n), k, 1] = 1
    return X, (X[np.arange(n), k, 0] > 0) * 1

def part(z):
    return 1 / (1 + np.exp(-np.clip(z, -30, 30)))

def recurrent(P, X, y=None):
    W, U, b, v, c = P
    h = [np.zeros((len(X), len(b)))]
    for t in range(X.shape[1]):
        h.append(np.tanh(X[:, t] @ W + h[-1] @ U + b))
    p = part(h[-1] @ v + c)
    if y is None:
        return p
    e = (p - y) / len(X)
    d, G = np.outer(e, v), [0 * q for q in P]
    G[3], G[4] = h[-1].T @ e, e.sum()
    for t in range(X.shape[1] - 1, -1, -1):        # on remonte le temps
        d = d * (1 - h[t + 1] ** 2)
        G[0], G[1], G[2] = G[0] + X[:, t].T @ d, G[1] + h[t].T @ d, G[2] + d.sum(axis=0)
        d = d @ U.T
    return G

def attention(P, X, y=None):
    q, v, c = P
    s = X @ q
    a = np.exp(s - s.max(axis=1, keepdims=True))
    a = a / a.sum(axis=1, keepdims=True)           # des poids de somme 1
    z = X @ v
    m = (a * z).sum(axis=1)
    p = part(m + c)
    if y is None:
        return p
    g = a * ((p - y) / len(X))[:, None]
    return [np.einsum('ij,ijk->k', g * (z - m[:, None]), X), np.einsum('ij,ijk->k', g, X), ((p - y) / len(X)).sum()]

def entrainer(reseau, P, rng, L, pas, tours=400):
    M, S = [0 * p for p in P], [0 * p for p in P]
    for t in range(1, tours + 1):
        G = reseau(P, *suites(rng, 64, L))
        taille = np.sqrt(sum(np.sum(g ** 2) for g in G))
        for i, g in enumerate(G):
            g = g / max(1, taille)                 # une pente trop grande est réduite
            M[i], S[i] = 0.9 * M[i] + 0.1 * g, 0.99 * S[i] + 0.01 * g * g
            P[i] = P[i] - pas * M[i] / (1 - 0.9 ** t) / (np.sqrt(S[i] / (1 - 0.99 ** t)) + 1e-8)
    return P

for L in (5, 20, 50):
    notes = []
    for graine in range(2):
        rng = np.random.default_rng(graine)
        X, y = suites(rng, 1000, L)
        U = np.linalg.qr(rng.normal(0, 1, (16, 16)))[0] * 0.9
        R = entrainer(recurrent, [rng.normal(0, 0.5, (2, 16)), U, np.zeros(16), rng.normal(0, 0.3, 16), 0.0], rng, L, 0.01)
        A = entrainer(attention, [rng.normal(0, 0.1, 2), rng.normal(0, 0.1, 2), 0.0], rng, L, 0.05)
        notes.append([100 * np.mean((recurrent(R, X) > 0.5) == y), 100 * np.mean((attention(A, X) > 0.5) == y)])
    r, a = np.mean(notes, axis=0)
    print(f'suite de {L:2d} nombres   récurrent {r:3.0f} %   attention {a:3.0f} %')
```
:::

Au hasard, on aurait 50 %. Avec cinq nombres, les deux façons de lire réussissent. Avec cinquante, le réseau récurrent ne fait plus que deviner : le nombre marqué s'est effacé en route. L'attention, elle, va droit dessus, quelle que soit la distance.

Reste honnête : cette épreuve est faite pour elle. Il s'agit justement d'aller chercher **un seul** élément. Avec des portes et un entraînement plus long, un réseau récurrent tiendrait plus loin.

## Le transformeur {#S4}

:::propriete id=prop-ordre titre="L'attention ne voit pas l'ordre"
Sans information de place, mélanger l'ordre des mots ne change pas le résultat de l'attention pour une question donnée.
:::

:::demonstration de=prop-ordre
Le résultat vaut $\frac{\sum_j e^{q \cdot k_j} v_j}{\sum_j e^{q \cdot k_j}}$. Changer l'ordre des mots change seulement l'ordre des termes, en haut et en bas. Une somme ne dépend pas de l'ordre de ses termes. Le quotient est donc le même.
:::

:::methode titre="Un bloc de transformeur"
1. Chaque mot est une liste de nombres, à laquelle on a ajouté sa place.
2. Plusieurs têtes d'attention regardent le texte, chacune à sa façon.
3. On ajoute le résultat à l'entrée : un raccourci. Puis on normalise.
4. Chaque mot passe seul dans un petit réseau, avec un second raccourci.
5. On recommence avec le bloc suivant.
:::

:::attention
Pour apprendre à **deviner la suite**, un masque interdit à chaque mot de regarder ceux d'après. C'est ainsi que sont entraînés les modèles qui écrivent.
:::

:::point id=P3 type=nombre reponse="25"
5 mots, une seule tête, sans masque. Combien de scores faut-il calculer ?
:::

## Quel réseau pour quoi ? {#S5}

:::exemple titre="La forme des données"
Une image, un texte, un tableau, une série de mesures.

--- solution ---

Une image a des motifs locaux : un réseau convolutif, souvent déjà entraîné. Un texte a des liens lointains : un transformeur, déjà entraîné lui aussi. Un tableau de clients : des arbres de décision. Une courte série de mesures lue en direct, sur une petite machine : un réseau récurrent garde des partisans, car il lit sans tout conserver.
:::

:::point id=P4 type=nombre reponse="36"
Un texte devient 6 fois plus long. Par combien le nombre de scores est-il multiplié ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Pourquoi le transformeur a-t-il remplacé le récurrent ? »"
Il attend deux raisons, et une réserve.

--- solution ---

« D'abord la mémoire : un réseau récurrent résume tout dans une seule liste de nombres, et le début s'efface. L'attention va relire le mot utile, même loin. Ensuite le calcul : tous les mots se traitent en même temps, donc on entraîne sur beaucoup plus de texte dans le même temps. La réserve : le coût grandit comme le carré de la longueur. Pour un document long, je retrouve d'abord les bons passages. »
:::

## Récapitulatif {#S7}

:::resume
- Récurrent : une mémoire réécrite à chaque mot, qui s'efface.
- Attention : question contre clé, puis mélange des valeurs.
- La place des mots s'ajoute, sinon l'ordre est perdu.
- Un masque cache la suite.
- Deux fois plus long : quatre fois plus de scores.
:::

:::references
- [stanford-cs231n] couvre : réseaux récurrents, attention, transformeurs. En anglais.
- [arxiv-attention] couvre : l'article qui a présenté le transformeur. En anglais.
:::

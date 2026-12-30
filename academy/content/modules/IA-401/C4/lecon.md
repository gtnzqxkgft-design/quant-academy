## Le bonnet rayé {#S1}

:::presentation
Une photo contient des millions de nombres. Un réseau ordinaire s'y noie. Tu vas lui donner des yeux : un petit filtre, promené partout, et des couches qui voient de plus en plus large.
:::

:::objectifs
- Appliquer un filtre à la main, puis en Python.
- Calculer la taille de sortie et le nombre de poids d'une couche.
- Expliquer la mise en commun et ce qu'elle fait perdre.
- Entraîner un petit réseau convolutif, et le comparer à un réseau ordinaire.
:::

## Un filtre qui glisse {#S2}

:::definition id=def-convolution titre="Convolution"
On pose un petit tableau de poids, le **filtre**, sur une zone de l'image. On multiplie terme à terme, on additionne, on ajoute un biais. Puis on avance, et l'on recommence avec **les mêmes poids**.
:::

:::propriete id=prop-decalage titre="Décaler l'entrée décale la sortie"
Soit $y_i = \sum_{j=1}^{k} f_j x_{i+j}$. Si l'on remplace $x$ par la même suite décalée de $d$, $x'_i = x_{i-d}$, alors la nouvelle sortie est $y'_i = y_{i-d}$.
:::

:::demonstration de=prop-decalage
On écrit $y'_i = \sum_j f_j x'_{i+j} = \sum_j f_j x_{i+j-d} = y_{i-d}$. Le motif est donc reconnu de la même façon où qu'il se trouve. Seuls les bords font exception.
:::

:::point id=P1 type=nombre reponse="-5"
Trois points : 1, 4 et 6. Le filtre vaut 1, 0, −1. Quel est le résultat ?
:::

## Tailles et nombre de poids {#S3}

:::propriete id=prop-taille titre="Taille de sortie"
Une image de côté $n$, une bordure de largeur $p$, un filtre de côté $k$, une avance de $s$. Le côté de la sortie vaut la partie entière de $(n + 2p - k) / s$, plus 1.
:::

:::demonstration de=prop-taille
Avec la bordure, le côté vaut $n + 2p$. Le filtre commence à la position 0, puis $s$, puis $2s$… La position $q s$ est permise si $q s + k \leq n + 2p$, c'est-à-dire si $q \leq (n + 2p - k) / s$. On compte les entiers $q$ de 0 à la partie entière de ce nombre : il y en a un de plus.
:::

:::methode titre="Compter les poids d'une couche"
1. Un filtre : côté × côté × nombre de couches à l'entrée.
2. Ajoute 1 pour le biais.
3. Multiplie par le nombre de filtres.
4. La taille de l'image n'intervient pas.
:::

:::point id=P2 type=nombre reponse="8"
Image de côté 10, filtre de côté 3, sans bordure, un point à la fois. Quel est le côté de la sortie ?
:::

## Résumer une zone {#S4}

:::definition id=def-commun titre="Mise en commun"
On découpe l'image en zones, souvent de 2 sur 2, et l'on ne garde que le maximum de chacune. La mise en commun globale garde un seul nombre par filtre, pour toute l'image. Rien n'est appris dans cette étape.
:::

:::attention
En résumant, on perd l'endroit exact. C'est une qualité pour reconnaître, et un défaut pour localiser ou compter.
:::

:::point id=P3 type=nombre reponse="7"
Une zone contient 2, 7, 4 et 1. Que garde la mise en commun par le maximum ?
:::

## Empiler {#S5}

Trois sortes d'images de 12 points sur 12, avec du bruit : une barre couchée, une barre debout, une croix. Elles sont placées **n'importe où**. On compare huit filtres de 5 sur 5 à un réseau ordinaire de 32 neurones.

:::python
```python
import numpy as np

def images(rng, n):
    X, y = rng.normal(0, 0.3, (n, 12, 12)), rng.integers(0, 3, n)
    for i, (a, b) in enumerate(rng.integers(0, 8, (n, 2))):
        if y[i] != 1:
            X[i, a + 2, b:b + 5] += 1
        if y[i] != 0:
            X[i, a:a + 5, b + 2] += 1
    return X, y

def zones(X):                      # les 64 zones de 5 x 5 de chaque image
    v = np.lib.stride_tricks.sliding_window_view(X, (5, 5), axis=(1, 2))
    return v.reshape(len(X), 64, 25)

def entrainer(Z, y, m, rng, pas=0.03, tours=120):
    n, k = len(Z), Z.shape[2]
    P = [rng.normal(0, 1.5 / k ** 0.5, (k, m)), np.zeros(m), rng.normal(0, 0.3, (m, 3)), np.zeros(3)]
    M, S = [0 * p for p in P], [0 * p for p in P]
    for t in range(1, tours + 1):
        h = np.maximum(0, Z @ P[0] + P[1])
        ou, fort = h.argmax(axis=1), h.max(axis=1)      # la zone la plus forte, filtre par filtre
        s = fort @ P[2] + P[3]
        e = np.exp(s - s.max(axis=1, keepdims=True))
        e /= e.sum(axis=1, keepdims=True)
        e[np.arange(n), y] -= 1
        e /= n
        r = (e @ P[2].T) * (fort > 0)
        gW = np.stack([Z[np.arange(n), ou[:, f]].T @ r[:, f] for f in range(m)], axis=1)
        for i, g in enumerate((gW, r.sum(axis=0), fort.T @ e, e.sum(axis=0))):
            M[i] = 0.9 * M[i] + 0.1 * g
            S[i] = 0.99 * S[i] + 0.01 * g * g
            P[i] = P[i] - pas * M[i] / (1 - 0.9 ** t) / (np.sqrt(S[i] / (1 - 0.99 ** t)) + 1e-8)
    return lambda Z, y: 100 * np.mean((np.maximum(0, Z @ P[0] + P[1]).max(axis=1) @ P[2] + P[3]).argmax(axis=1) == y)

rng = np.random.default_rng(1)
X, y = images(rng, 300)
Xt, yt = images(rng, 1000)
juste = entrainer(zones(X), y, 8, rng)
print(f'convolutif    235 nombres   appris {juste(zones(X), y):3.0f} %   images neuves {juste(zones(Xt), yt):3.0f} %')
tout = lambda X: X.reshape(len(X), 1, 144)       # une seule zone : toute l'image
juste = entrainer(tout(X), y, 32, rng, 0.01)
print(f'ordinaire    4739 nombres   appris {juste(tout(X), y):3.0f} %   images neuves {juste(tout(Xt), yt):3.0f} %')
```
:::

Les deux réseaux ont tout appris sur leurs trois cents images. Mais sur des images neuves, le réseau ordinaire ne vaut guère mieux que le hasard, qui ferait 33 %. Il a appris chaque barre à sa place exacte. Le réseau convolutif, avec vingt fois moins de nombres, a appris ce qu'est une barre.

Ces images sont faites pour lui : un petit motif, placé n'importe où. Sur de vraies photos, l'écart est moins net.

:::point id=P4 type=nombre reponse="9"
On empile quatre couches de filtres de côté 3. Quelle largeur de l'image un point de la dernière couche voit-il ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Dessinez-moi un réseau pour des photos de 32 points »"
Dix catégories, cinquante mille photos.

--- solution ---

« Entrée : 32 sur 32, trois couleurs. Deux couches de 32 filtres de 3 sur 3, avec bordure et coupure, puis un maximum par zones de 2 : il reste 16 sur 16. Je recommence avec 64 filtres : 8 sur 8. Puis une moyenne par filtre, soit 64 nombres, et une dernière couche de dix scores. Je normalise après chaque convolution, je fabrique des miroirs et de petits décalages. Et je compare d'abord avec un modèle très simple. »
:::

## Récapitulatif {#S7}

:::resume
- Un filtre : les mêmes poids, partout.
- Taille : image, plus deux bordures, moins filtre, divisé par l'avance, plus 1.
- Un filtre a l'épaisseur de son entrée.
- Le maximum garde le motif, et perd l'endroit.
- Empiler fait voir plus large.
:::

:::references
- [stanford-cs231n] couvre : convolution, taille de sortie, mise en commun, architectures. En anglais.
:::

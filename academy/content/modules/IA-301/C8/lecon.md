## La lampe de l'escalier {#S1}

:::presentation
Un neurone seul trace une droite. Quelques neurones ensemble plient la frontière dans tous les sens. Tu vas écrire un réseau à la main, le faire apprendre, et vérifier chacun de ses calculs.
:::

:::objectifs
- Écrire la propagation avant d'un réseau à une couche cachée.
- Calculer ses pentes par rétropropagation.
- L'entraîner par petits paquets, et savoir quand s'arrêter.
- Décider si un réseau est le bon choix.
:::

## De l'entrée à la sortie {#S2}

:::definition id=def-reseau titre="Réseau à une couche cachée"
Pour une entrée $x$, la **couche cachée** vaut $h = \max(0,\ W x + b)$, case par case. La **sortie** vaut $s = v \cdot h + c$. La matrice $W$, les vecteurs $b$ et $v$ et le nombre $c$ s'apprennent. La coupure $\max(0, t)$ s'appelle **ReLU**.
:::

:::propriete id=prop-lineaire titre="Sans coupure, une seule couche"
Si l'on enlève la coupure, la sortie du réseau est une fonction affine de $x$, quel que soit le nombre de couches.
:::

:::demonstration de=prop-lineaire
On a $s = v \cdot (W x + b) + c = (W^T v) \cdot x + (v \cdot b + c)$ : c'est un seul vecteur de poids et un seul biais. Une couche de plus se réduit de la même façon, car un produit de matrices est encore une matrice.
:::

:::point id=P1 type=nombre reponse="3"
Poids (2 ; −1), entrées (3 ; 4), biais 1. Que sort le neurone ?
:::

## Remonter l'erreur {#S3}

:::propriete id=prop-retro titre="Les pentes d'un réseau"
Pour une perte $L$, on note $d$ sa pente selon la sortie $s$. Alors la pente selon $v_j$ vaut $d\,h_j$. La pente selon $W_{jk}$ vaut $d\,v_j\,x_k$ si le neurone $j$ est allumé, et $0$ sinon.
:::

:::demonstration de=prop-retro
On a $s = \sum_j v_j h_j + c$, donc $s$ varie comme $h_j$ quand $v_j$ varie : la règle de la chaîne donne $d\,h_j$. Le poids $W_{jk}$ n'agit que sur $h_j$. Si $h_j = \sum_k W_{jk} x_k + b_j$ est positif, sa pente selon $W_{jk}$ vaut $x_k$, et celle de $s$ selon $h_j$ vaut $v_j$. On multiplie les trois. Si le neurone est éteint, $h_j$ reste nul : la pente est nulle.
:::

:::attention
Au point où un neurone passe tout juste par zéro, la pente n'existe pas. En pratique, on prend 0.
:::

:::point id=P2 type=nombre reponse="-6"
La perte varie 3 fois plus que la sortie. La sortie varie −2 fois autant que w. Quelle est la pente selon w ?
:::

## Entraîner le réseau {#S4}

:::methode titre="Une boucle d'entraînement"
1. Mets les entrées à l'échelle, tire de petits poids au sort.
2. Mélange les exemples, coupe-les en paquets.
3. Pour chaque paquet : avant, perte, arrière, correction.
4. Après chaque lecture du fichier, mesure la validation.
5. Garde les meilleurs poids. Arrête-toi s'il n'y a plus de progrès.
:::

Voici le réseau complet. Il doit reconnaître un rond, ce qu'aucune droite ne sait faire.

:::python
```python
import numpy as np

rng = np.random.default_rng(1)

def points(n):
    X = rng.uniform(-2, 2, (n, 2))
    return X, ((X ** 2).sum(axis=1) < 1.7).astype(float)

def avant(X, W, b, v, c):
    h = np.maximum(0, X @ W + b)
    return h, 1 / (1 + np.exp(-(h @ v + c)))

def pentes(X, y, W, b, v, c):
    h, p = avant(X, W, b, v, c)
    d = (p - y) / len(y)
    dh = np.outer(d, v) * (h > 0)
    return X.T @ dh, dh.sum(axis=0), h.T @ d, d.sum()

def perte(X, y, *poids):
    p = avant(X, *poids)[1]
    return -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))

X, y = points(300)
Xt, yt = points(1000)
n = 12
W, b, v, c = rng.normal(0, 0.5, (2, n)), np.zeros(n), rng.normal(0, 0.5, n), 0.0

# Vérifier une pente avant d'entraîner.
e = 1e-5
W2, W3 = W.copy(), W.copy()
W2[0, 0] += e
W3[0, 0] -= e
essai = (perte(X, y, W2, b, v, c) - perte(X, y, W3, b, v, c)) / (2 * e)
print('pente calculée', round(pentes(X, y, W, b, v, c)[0][0, 0], 5), ' mesurée', round(essai, 5))

for epoque in range(201):
    if epoque % 50 == 0:
        juste = np.mean((avant(Xt, W, b, v, c)[1] > 0.5) == yt)
        print(f'époque {epoque:3d}  perte {perte(X, y, W, b, v, c):.3f}  test {juste:.0%}')
    ordre = rng.permutation(300)
    for i in range(0, 300, 30):
        k = ordre[i:i + 30]
        gW, gb, gv, gc = pentes(X[k], y[k], W, b, v, c)
        W, b, v, c = W - 0.3 * gW, b - 0.3 * gb, v - 0.3 * gv, c - 0.3 * gc
```
:::

Avant de lancer l'entraînement, le programme compare une pente calculée et la même pente mesurée. Fais toujours ce contrôle : une erreur de signe se voit tout de suite.

:::point id=P3 type=nombre reponse="20"
1 000 exemples, paquets de 50. Combien de pas pour lire le fichier une fois ?
:::

## Régler et juger {#S5}

:::attention
Un réseau peut représenter presque toutes les courbes. Cela ne dit pas qu'il trouvera la bonne avec peu d'exemples. Sur un petit tableau, compare toujours avec une régression logistique et une forêt.
:::

:::point id=P4 type=nombre reponse="19"
4 entrées, 3 neurones cachés, 1 sortie, biais compris. Combien de nombres à apprendre ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Vous avez vraiment écrit un réseau à la main ? »"
Raconte ce qui a coincé.

--- solution ---

« Oui, avec NumPy seulement. Une couche cachée, une coupure, une sortie entre 0 et 1. La partie délicate, ce sont les tailles des matrices et la rétropropagation. J'ai vérifié chaque pente en bougeant un poids d'un dix-millième, dans les deux sens. Ensuite, j'ai fait apprendre dix exemples par cœur, pour être sûr que le code marchait. Aujourd'hui, j'utiliserais une bibliothèque, mais je sais ce qu'elle fait. »
:::

## Récapitulatif {#S7}

:::resume
- Un neurone : somme pondérée, biais, coupure.
- Sans coupure, dix couches n'en font qu'une.
- L'erreur remonte en multipliant les pentes.
- Un neurone éteint n'apprend pas.
- Vérifie une pente avant d'entraîner.
- La validation dit quand s'arrêter.
:::

:::references
- [mit-6-036] couvre : réseaux de neurones, rétropropagation. En anglais.
- [stanford-cs229] couvre : réseaux de neurones, entraînement. En anglais.
:::

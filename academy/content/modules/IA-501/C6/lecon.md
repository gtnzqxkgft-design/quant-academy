## « C'est loin ? » {#S1}

:::presentation
Un modèle est une très longue liste de nombres. Écrits plus court, ils tiennent sur une machine plus petite, et se lisent plus vite. Tu apprends à compter la place, à arrondir une table à la main puis en Python, et à éviter le piège des poids géants.
:::

:::objectifs
- Calculer la mémoire d'un modèle en dix secondes.
- Arrondir une table, et borner l'erreur.
- Repérer et réparer l'effet d'un poids géant.
- Choisir un nombre de bits avec un test.
:::

## La place d'un nombre {#S2}

:::definition id=def-bits titre="Quantification"
Quantifier une table, c'est remplacer chaque poids $w$ par un petit entier $n$, avec un **pas** $p$ commun, de sorte que $w \approx n\,p$. Avec $b$ bits, on utilise les entiers de $-q$ à $q$, où $q = 2^{b-1} - 1$.
:::

:::point id=P1 type=nombre reponse="26" unite="Go"
Un modèle de 13 milliards de poids, à 16 bits par poids. Combien de Go ?
:::

## Arrondir sur une règle {#S3}

:::propriete id=prop-arrondi titre="L'erreur d'arrondi"
Si l'on prend l'entier le plus proche de $w / p$, l'erreur sur le poids ne dépasse jamais $p / 2$.
:::

:::demonstration de=prop-arrondi
L'entier $n$ le plus proche d'un nombre $x$ vérifie $\lvert x - n \rvert \le \frac{1}{2}$. Avec $x = w / p$, on multiplie par $p$ : $\lvert w - n\,p \rvert \le \frac{p}{2}$.
:::

:::point id=P2 type=nombre reponse="0.8"
Le pas vaut 0,2. Un poids vaut 0,73. Quelle valeur relit-on ?
:::

## Quand un seul écrase les autres {#S4}

:::propriete id=prop-geant titre="Le plus grand décide"
Si le plus grand poids de la table vaut $M$, le pas vaut $M / q$, et tout poids plus petit que $\frac{M}{2q}$ devient zéro.
:::

:::demonstration de=prop-geant
Le plus grand poids doit tomber sur l'entier $q$, donc $p = M / q$. Un poids $w$ avec $\lvert w \rvert < \frac{p}{2}$ donne $\lvert w / p \rvert < \frac{1}{2}$ : l'entier le plus proche est $0$. Multiplier $M$ par $30$ multiplie donc ce seuil par $30$.
:::

Un petit réseau apprend à reconnaître huit catégories. On fabrique ensuite son **jumeau** : deux neurones cachés sont multipliés par 30, et leurs sorties divisées par 30. Les réponses sont exactement les mêmes. Puis on arrondit les deux.

:::python
```python
import numpy as np

rng = np.random.default_rng(0)
d, H, K = 20, 64, 8
centres = rng.normal(0, 0.75, (K, d))

def exemples(n):
    y = rng.integers(0, K, n)
    return centres[y] + rng.normal(0, 1, (n, d)), y

def scores(P, X):
    h = np.maximum(0, X @ P[0] + P[1])
    return h, h @ P[2] + P[3]

X, y = exemples(6000)
P = [rng.normal(0, 0.2, (d, H)), np.zeros(H), rng.normal(0, 0.2, (H, K)), np.zeros(K)]
M, S, tours = [0 * p for p in P], [0 * p for p in P], 500
for t in range(1, tours + 1):
    i = rng.integers(0, len(X), 128)
    h, z = scores(P, X[i])
    e = np.exp(z - z.max(1, keepdims=True))
    e /= e.sum(1, keepdims=True)
    e[np.arange(128), y[i]] -= 1
    e /= 128
    r = (e @ P[2].T) * (h > 0)
    for k, G in enumerate((X[i].T @ r, r.sum(0), h.T @ e, e.sum(0))):
        M[k], S[k] = 0.9 * M[k] + 0.1 * G, 0.99 * S[k] + 0.01 * G * G
        m, s = M[k] / (1 - 0.9 ** t), S[k] / (1 - 0.99 ** t)
        P[k] = P[k] - 0.01 * (1 - t / (tours + 1)) * m / (np.sqrt(s) + 1e-8)

X_test, y_test = exemples(4000)
def reussite(P):
    return 100 * np.mean(scores(P, X_test)[1].argmax(1) == y_test)

def arrondir(W, bits, axe=None):                      # axe=None : un seul pas pour toute la table
    q = 2 ** (bits - 1) - 1
    pas = np.abs(W).max(axis=axe, keepdims=axe is not None) / q
    return np.round(W / pas) * pas

jumeau = [p.copy() for p in P]                        # les mêmes réponses, avec des poids géants
jumeau[0][:, :2] *= 30
jumeau[1][:2] *= 30
jumeau[2][:2] /= 30

print(f'nombres longs : modèle {reussite(P):.1f} %   jumeau {reussite(jumeau):.1f} %')
print('bits   modèle   jumeau   jumeau, un pas par neurone')
for b in (8, 6, 4, 3, 2):
    essais = ((P, None, None), (jumeau, None, None), (jumeau, 0, 1))
    r = [reussite([arrondir(A[0], b, u), A[1], arrondir(A[2], b, v), A[3]]) for A, u, v in essais]
    print(f'{b:4d}   {r[0]:5.1f} %  {r[1]:5.1f} %  {r[2]:5.1f} %')
```
:::

Le modèle normal supporte très bien l'arrondi jusqu'à 4 bits : 91,2 % au lieu de 91,5 %. À 2 bits, il s'effondre à 57 %. Son jumeau donnait pourtant les mêmes réponses. À 4 bits, il tombe à 13 %, soit le score d'un tirage au hasard entre huit catégories. Deux colonnes géantes ont décidé du pas, et effacé toutes les autres.

Un pas par neurone répare presque tout : 91,4 % à 4 bits. On n'a ajouté qu'un nombre long par neurone.

:::point id=P3 type=nombre reponse="4"
Des entiers de −7 à 7. Le plus grand poids de la table vaut 28. Que vaut le pas ?
:::

## Plus court, pour quoi faire ? {#S5}

:::methode titre="Choisir un nombre de bits"
1. Calcule ce qui tient, avec une marge pour les conversations.
2. Compare 16, 8 et 4 bits sur **ton** test.
3. Si le score tombe, cherche la table fautive.
4. Garde longs les quelques poids géants.
5. Mesure la vitesse sur la vraie machine.
:::

:::attention
On arrondit pour **répondre**, rarement pour **entraîner** : une correction plus petite que le pas serait effacée. Pour ajuster un modèle arrondi, on le gèle, et l'on garde la correction en nombres longs.
:::

:::point id=P4 type=nombre reponse="15" unite="Go"
Un modèle de 30 milliards de poids, à 4 bits. Combien de Go ?
:::

## Comme en entretien {#S6}

:::exemple titre="« On veut garder nos données chez nous »"
Une seule carte de 24 Go, et des documents que l'on ne peut pas envoyer ailleurs.

--- solution ---

« Un modèle ouvert, sur votre machine. À 4 bits, un modèle de 24 milliards de poids pèse 12 Go : il reste de la place pour plusieurs conversations. Je compare deux ou trois modèles, sur un test fait avec vos documents, en version longue sur une machine louée avec de faux documents, puis en version courte ici. S'il faut un ton ou un format particulier, j'apprends une petite correction, modèle gelé. Et je vous donne trois chiffres : la réussite, la vitesse, et le nombre de conversations à la fois. »
:::

## Récapitulatif {#S7}

:::resume
- 16 bits : 2 octets. 4 bits : un demi-octet.
- Un entier et un pas remplacent le poids.
- L'erreur ne dépasse pas un demi-pas.
- Un poids géant efface les petits.
- On mesure les deux versions sur son test.
:::

:::references
- [arxiv-int8] couvre : quelques dimensions géantes gardées en nombres longs, tout le reste à 8 bits. En anglais.
- [arxiv-qlora] couvre : ajuster un modèle gelé à 4 bits avec une correction de petit rang. En anglais.
:::

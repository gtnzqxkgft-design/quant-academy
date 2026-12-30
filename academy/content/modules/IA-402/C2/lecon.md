## Le traducteur {#S1}

:::presentation
Tu sais déjà ce que fait l'attention. Ici, tu la calcules nombre par nombre, puis tu montes le bloc complet, celui que l'on empile dans tous les grands modèles. À la fin, tu sauras dire ce qu'il pèse et ce qui le ralentit.
:::

:::objectifs
- Calculer une attention sur trois jetons, avec un masque.
- Expliquer le rôle de la racine et des têtes.
- Compter les poids d'un bloc et d'un modèle.
- Expliquer pourquoi garder les clés et les valeurs accélère l'écriture.
:::

## L'attention, nombre par nombre {#S2}

:::definition id=def-matrice titre="L'attention en tableaux"
On range les questions, les clés et les valeurs en lignes : $Q$, $K$, $V$. Alors $A = \text{softmax}\left(\frac{QK^\top}{\sqrt{d}} + M\right)$ et la sortie est $AV$. Le masque $M$ vaut $0$ là où l'on a le droit de regarder, et un nombre très négatif ailleurs.
:::

:::propriete id=prop-racine titre="Pourquoi la racine de d"
Si les nombres de $q$ et de $k$ sont indépendants, de moyenne $0$ et de variance $1$, alors le score $q \cdot k = \sum_{i=1}^{d} q_i k_i$ a pour moyenne $0$ et pour variance $d$. Divisé par $\sqrt{d}$, il a une variance de $1$, quelle que soit la taille.
:::

:::demonstration de=prop-racine
Par indépendance, $E[q_i k_i] = E[q_i]\,E[k_i] = 0$ et $E[q_i^2 k_i^2] = E[q_i^2]\,E[k_i^2] = 1$. Chaque produit a donc une variance de $1$. Les $d$ produits sont indépendants : leurs variances s'ajoutent, ce qui donne $d$. Diviser par $\sqrt{d}$ divise la variance par $d$.
:::

:::python
```python
import numpy as np

def softmax(S):
    e = np.exp(S - S.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)

def attention(Q, K, V):
    n, d = K.shape
    S = Q @ K.T / np.sqrt(d)
    S = np.where(np.tril(np.ones((n, n))) == 1, S, -1e9)    # le masque
    A = softmax(S)
    return A, A @ V

# 1. Trois jetons, deux nombres chacun
X = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
A, sortie = attention(X, X, X)
print('poids :', *A.round(2).tolist(), sep='\n  ')

# 2. On ajoute un quatrième jeton : les trois premiers changent-ils ?
X4 = np.vstack([X, [[5.0, -3.0]]])
print('les trois premiers ont changé :', not np.allclose(attention(X4, X4, X4)[1][:3], sortie))

# 3. Pourquoi diviser par la racine
rng = np.random.default_rng(0)
for d in (4, 64, 1024):
    q, K = rng.normal(0, 1, (200, d)), rng.normal(0, 1, (200, 10, d))
    s = np.einsum('id,ijd->ij', q, K)
    brut, divise = softmax(s).max(axis=1).mean(), softmax(s / np.sqrt(d)).max(axis=1).mean()
    print(f'taille {d:4d}   écart-type du score {s.std():5.1f}   plus grand poids : brut {brut:.2f}, divisé {divise:.2f}')
```
:::

Trois choses à voir. Le premier jeton ne regarde que lui : `[1, 0, 0]`. Ajouter un quatrième jeton n'a **rien changé** aux trois premiers : c'est ce qui permettra d'écrire vite. Et sans la racine, le plus grand poids monte vers 1 quand la taille grandit : 0,47, puis 0,87, puis 0,96. Avec elle, il reste près de 0,3.

:::point id=P1 type=nombre reponse="5"
Un score brut vaut 20. Les questions et les clés ont 16 nombres. Combien vaut le score, une fois divisé par la racine de la taille ?
:::

## Plusieurs têtes {#S3}

:::definition id=def-tetes titre="Têtes d'attention"
On coupe les $d$ nombres de chaque question, clé et valeur en $h$ tranches de $d/h$. Chaque tranche fait sa propre attention. On remet les résultats bout à bout, et un dernier tableau les mélange.
:::

:::attention
Le nombre de poids ne dépend pas du nombre de têtes : ce sont les mêmes tableaux, découpés autrement.
:::

:::point id=P2 type=nombre reponse="64"
Un modèle de taille 256 a 4 têtes. Combien de nombres pour chaque tête ?
:::

## Le bloc complet {#S4}

:::methode titre="Un bloc, ligne par ligne"
1. $y = x + \text{Attention}(\text{Norme}(x))$ : les jetons se parlent.
2. $z = y + \text{Réseau}(\text{Norme}(y))$ : chaque jeton réfléchit seul.
3. Le petit réseau passe de $d$ à $4d$ nombres, coupe les négatifs, puis revient à $d$.
4. $z$ entre dans le bloc suivant.
:::

:::exemple titre="Compter les poids d'un petit modèle"
Taille 32, un seul bloc, 33 lettres possibles.

--- solution ---

L'attention : $4 \times 32^2 = 4\,096$. Le petit réseau : $8 \times 32^2 = 8\,192$. Le tableau des lettres : $33 \times 32 = 1\,056$, et autant pour la sortie si on ne le réutilise pas. Environ 14 400 poids, sans les biais ni les places. Tu en écriras un presque pareil au chapitre 4.
:::

:::point id=P3 type=nombre reponse="30000"
Un bloc a $12d^2$ poids. Combien en a-t-il pour une taille de 50 ?
:::

## Écrire vite {#S5}

:::propriete id=prop-cache titre="Les notes restent justes"
Avec un masque qui cache la suite, ajouter un jeton à la fin ne change pas les nombres calculés pour les jetons précédents, dans aucun bloc.
:::

:::demonstration de=prop-cache
On raisonne bloc après bloc. À l'entrée du premier, le jeton $i$ ne dépend que de lui-même et de sa place. Supposons qu'à l'entrée d'un bloc, chaque jeton $j$ ne dépende que des jetons $1$ à $j$. La sortie du jeton $i$ mélange les valeurs des jetons $j \le i$ : elle ne dépend que des jetons $1$ à $i$. Le petit réseau traite chaque jeton seul, et ne change rien à cela. La propriété passe donc au bloc suivant. Le jeton $i$ ignore ainsi tout jeton ajouté après lui.
:::

:::attention
On peut donc garder les clés et les valeurs déjà calculées. C'est le **cache** des clés et des valeurs : moins de calcul, plus de mémoire.
:::

:::point id=P4 type=nombre reponse="15"
Sans cache, combien de jetons un modèle traite-t-il en tout pour en écrire 5 ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Quelle machine pour ce modèle ? »"
8 milliards de poids, 50 utilisateurs en même temps.

--- solution ---

« Je compte d'abord les poids : 8 milliards sur 2 octets, 16 Go. Sur 4 bits, 4 Go, avec une qualité à remesurer. J'ajoute les notes : elles dépendent du nombre de blocs, de la taille, de la longueur des textes et du nombre d'utilisateurs. Avec 50 personnes et de longs documents, elles peuvent dépasser les poids. Je mesure ensuite deux temps : l'attente du premier mot, et la vitesse d'écriture. Ce ne sont pas les mêmes remèdes. »
:::

## Récapitulatif {#S7}

:::resume
- Scores, racine, masque, parts, mélange.
- Les têtes découpent les mêmes tableaux.
- Un bloc : $12d^2$ poids, dont deux tiers dans le petit réseau.
- Les clés et les valeurs déjà lues se gardent.
- Premier mot : lire. Les suivants : écrire.
:::

:::references
- [arxiv-attention] couvre : attention, têtes, bloc de transformeur, division par la racine. En anglais.
- [stanford-cs231n] couvre : attention et transformeurs. En anglais.
:::

## La camionnette {#S1}

:::presentation
Personne n'entraîne un grand réseau de zéro avec deux cents photos. Tu vas voir comment on construit un réseau profond, puis comment en réutiliser un : garder ce qu'il sait, changer ce qu'il faut.
:::

:::objectifs
- Expliquer ce qu'un raccourci change pour un réseau profond.
- Geler un corps, et entraîner une tête.
- Ajuster les couches sans effacer ce qu'elles savent.
- Décider s'il faut réutiliser, et le prouver.
:::

## Des réseaux profonds {#S2}

:::definition id=def-raccourci titre="Bloc avec raccourci"
La sortie d'un bloc est $x + F(x)$, où $x$ est l'entrée et $F(x)$ la correction calculée par quelques couches. On parle aussi de bloc **résiduel**.
:::

:::propriete id=prop-raccourci titre="La pente survit"
Pour $n$ blocs à une variable, $x_{i} = x_{i-1} + F_i(x_{i-1})$, la pente de la sortie selon l'entrée vaut $\prod_{i=1}^{n} (1 + F_i'(x_{i-1}))$. Si toutes les pentes $F_i'$ sont petites, elle reste proche de $1 + \sum_i F_i'$, au lieu de s'éteindre.
:::

:::demonstration de=prop-raccourci
La pente de $x + F(x)$ est $1 + F'(x)$. La règle de la chaîne multiplie ces pentes. En développant le produit, on obtient $1$, plus la somme des $F_i'$, plus des produits d'au moins deux pentes, négligeables si elles sont petites. Sans raccourci, il ne resterait que le tout dernier produit, $\prod F_i'$ : presque zéro.
:::

:::attention
Quatre noms reviennent souvent. **LeNet** : quelques couches pour lire des chiffres. **AlexNet** : plus grand, et entraîné sur des cartes graphiques. **VGG** : de petits filtres empilés. **ResNet** : les raccourcis, et plus de cent couches.
:::

:::point id=P1 type=nombre reponse="4"
Un bloc avec raccourci reçoit 6 et calcule une correction de −2. Que sort-il ?
:::

## Garder le corps, changer la tête {#S3}

:::definition id=def-transfert titre="Apprentissage par transfert"
On prend un réseau déjà entraîné sur beaucoup d'exemples. Son **corps** transforme une image en une liste de traits. On le garde. On remplace sa **tête**, la dernière couche, par une neuve, adaptée à nos catégories.
:::

:::methode titre="Réutiliser un réseau"
1. Vérifie la licence, et la préparation attendue des images.
2. Gèle le corps, pose une tête neuve, entraîne-la. Note le résultat en validation.
3. Dégèle les dernières couches, avec un pas dix fois plus petit.
4. Garde cette version seulement si la validation s'améliore.
5. Compare avec un réseau parti de zéro.
:::

:::point id=P2 type=nombre reponse="204"
Le corps donne 50 traits. La tête a 4 catégories, avec un biais chacune. Combien de nombres faut-il apprendre ?
:::

## Ajuster en douceur {#S4}

Des images de 144 points, où six traits discrets sont noyés dans un fond très changeant. Un réseau a répondu à douze questions sur 1 500 images. On lui en pose une **nouvelle**, avec peu d'images.

:::python
```python
import numpy as np

def entrainer(X, y, P, pas, fige=0):
    P = [p.copy() for p in P]
    M, S = [0 * p for p in P], [0 * p for p in P]
    for t in range(1, 101):
        h = np.maximum(0, X @ P[0] + P[1])
        e = (1 / (1 + np.exp(-(h @ P[2] + P[3]))) - y) / len(X)
        r = (e @ P[2].T) * (h > 0)
        G = (X.T @ r, r.sum(axis=0), h.T @ e, e.sum(axis=0))
        for i in range(fige, 4):                 # fige = 2 : le corps ne bouge pas
            M[i] = 0.9 * M[i] + 0.1 * G[i]
            S[i] = 0.99 * S[i] + 0.01 * G[i] ** 2
            P[i] = P[i] - pas * M[i] / (1 - 0.9 ** t) / (np.sqrt(S[i] / (1 - 0.99 ** t)) + 1e-8)
    return P

def juste(P, X, y):
    return 100 * np.mean((np.maximum(0, X @ P[0] + P[1]) @ P[2] + P[3] > 0) == y)

def essai(graine):
    rng = np.random.default_rng(graine)
    traits, fond = rng.normal(0, 0.25, (6, 144)), rng.normal(0, 0.42, (50, 144))
    def images(n, regles):
        z = rng.normal(0, 1, (n, 6))
        bruit = rng.normal(0, 1, (n, 50)) @ fond + rng.normal(0, 0.3, (n, 144))
        return z @ traits + bruit, (z @ regles > 0) * 1
    def neuf(sorties):
        return [rng.normal(0, 0.1, (144, 16)), np.zeros(16), rng.normal(0, 0.3, (16, sorties)), np.zeros(sorties)]
    ancien = entrainer(*images(1500, rng.normal(0, 1, (6, 12))), neuf(12), 0.01)
    regle, ligne = rng.normal(0, 1, (6, 1)), []
    test = images(1000, regle)
    for n in (20, 100, 1000):
        X, y = images(n, regle)
        tete = neuf(1)
        gele = entrainer(X, y, ancien[:2] + tete[2:], 0.01, fige=2)
        doux = entrainer(X, y, gele, 0.001)
        ligne += [juste(entrainer(X, y, tete, 0.01), *test), juste(gele, *test), juste(doux, *test)]
    return ligne

R = np.mean([essai(g) for g in range(4)], axis=0).reshape(3, 3)
for n, (a, b, c) in zip((20, 100, 1000), R):
    print(f'{n:4d} images   de zéro {a:3.0f} %   tête seule {b:3.0f} %   puis ajusté {c:3.0f} %')
```
:::

Regarde la ligne des cent images. De zéro, le réseau devine à peine mieux que le hasard, qui ferait 50 %. Avec un corps déjà formé, il atteint 84 %. Pour faire mieux en partant de zéro, il faut mille images.

Et l'ajustement ? Ici, il n'apporte rien, et il fait même perdre quelques points avec cent images. C'est pour cela que la méthode dit de **garder la version ajustée seulement si la validation s'améliore**.

:::point id=P3 type=nombre reponse="0.002"
La tête avance avec un pas de 0,02. Le corps avance dix fois moins vite. Quel est son pas ?
:::

## Quand réutiliser ? {#S5}

:::exemple titre="Deux questions avant de commencer"
Combien d'images as-tu ? Ressemblent-elles à celles du réseau ?

--- solution ---

Peu d'images, et elles se ressemblent : une tête seule. Beaucoup, et elles se ressemblent : on ajuste tout, doucement. Peu, et très différentes : on ne garde que les premières couches. Beaucoup, et très différentes : on essaie les deux, de zéro et réutilisé, et on compare. Dans tous les cas, la validation tranche.
:::

:::attention
Un réseau réutilisé apporte aussi ses défauts : des images mal choisies, des catégories oubliées, une licence qui interdit la vente. Lis sa fiche avant de l'installer.
:::

:::point id=P4 type=nombre reponse="10"
Le corps gelé met 10 millièmes de seconde par image. Combien de secondes pour calculer une fois les traits de 1 000 images ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Un client veut trier ses pièces défectueuses »"
Il a trois cents photos, dont quarante pièces abîmées.

--- solution ---

« Je coupe d'abord en trois, en gardant des pièces abîmées dans chaque part. Je prends un réseau préentraîné, dont la licence permet l'usage. Je gèle le corps, j'entraîne une tête avec un poids plus fort sur les pièces abîmées. Je mesure le rappel et la précision, pas seulement la part de bonnes réponses. Je fabrique des rotations et des changements de lumière. Et je demande au client ce que coûte une pièce abîmée oubliée : cela fixe le seuil. »
:::

## Récapitulatif {#S7}

:::resume
- Raccourci : entrée plus correction.
- Le corps voit, la tête décide.
- D'abord la tête seule, puis un ajustement très doux.
- Même préparation des images qu'à l'origine.
- Comparer avec un départ de zéro.
:::

:::references
- [stanford-cs231n] couvre : architectures classiques, réseaux résiduels, apprentissage par transfert. En anglais.
:::

## Dans le brouillard {#S1}

:::presentation
Tu as une perte à rendre petite. Deux chemins existent : résoudre une équation, ou descendre pas à pas. Le premier marche pour les droites. Le second marche pour presque tout, jusqu'aux plus grands modèles.
:::

:::objectifs
- Calculer la pente d'une perte, et faire un pas dans le bon sens.
- Choisir la taille du pas, et lire une courbe de perte.
- Trouver la meilleure droite par les équations normales.
- Mettre à l'échelle, couper en lots, s'arrêter à temps.
:::

## Descendre {#S2}

:::definition id=def-descente titre="Descente de gradient"
Le **gradient** d'une perte $L$ est le vecteur de ses dérivées partielles, une par réglage. Il pointe vers la montée la plus raide. On recule donc :
$$w \leftarrow w - h \times \nabla L(w)$$
Le nombre $h$, positif, est la **taille du pas**, ou taux d'apprentissage.
:::

:::propriete id=prop-pente titre="La pente des moindres carrés"
Pour le modèle $y = a x$ et la perte moyenne $L(a) = \frac{1}{n}\sum (a x_i - y_i)^2$ :
$$L'(a) = \frac{2}{n} \sum x_i (a x_i - y_i)$$
:::

:::demonstration de=prop-pente
On dérive chaque terme : $(a x_i - y_i)^2$ est le carré d'une fonction affine de $a$, dont la pente est $x_i$. Sa dérivée est donc $2 (a x_i - y_i) \times x_i$. La dérivée d'une somme est la somme des dérivées, et le facteur $1/n$ reste devant.
:::

:::point id=P1 type=nombre reponse="6"
La perte est $(a - 5)^2$. Quelle est sa pente en $a = 8$ ?
:::

## La taille du pas {#S3}

:::propriete id=prop-limite titre="Une limite à ne pas dépasser"
Pour la perte $k w^2$, avec $k > 0$, chaque pas multiplie $w$ par $1 - 2kh$. On se rapproche du fond si, et seulement si, $0 < h < 1/k$.
:::

:::demonstration de=prop-limite
La pente vaut $2 k w$, donc $w - h \times 2 k w = (1 - 2kh) w$. Après $m$ pas, $w$ est multiplié par $(1 - 2kh)^m$. Cela tend vers 0 exactement quand $1 - 2kh$ est strictement compris entre $-1$ et $1$, c'est-à-dire quand $0 < 2kh < 2$.
:::

:::methode titre="Choisir un pas"
1. Mets les colonnes à l'échelle.
2. Essaie 0,001, 0,01, 0,1 et 1, sur quelques pas.
3. Garde le plus grand qui fait baisser la perte.
4. Affine autour, en multipliant et en divisant par trois.
5. Réduis-le vers la fin de l'entraînement.
:::

:::point id=P2 type=nombre reponse="7"
Un réglage vaut 10, la pente 30, le pas 0,1. Quelle est sa nouvelle valeur ?
:::

## La réponse d'un coup {#S4}

:::propriete id=prop-normales titre="Les équations normales"
Pour un modèle linéaire $\hat{y} = X w$, les meilleurs réglages vérifient
$$X^T X w = X^T y$$
Si les colonnes de $X$ sont indépendantes, la solution est unique.
:::

:::demonstration de=prop-normales
La perte totale est $(X w - y)^T (X w - y)$. Son gradient vaut $2 X^T (X w - y)$. Il est nul exactement quand $X^T X w = X^T y$. La perte étant convexe, un point où le gradient est nul est un minimum.

Si les colonnes sont indépendantes, $X w = 0$ entraîne $w = 0$. Alors $w^T X^T X w$ est la somme des carrés de $X w$, qui est strictement positive dès que $w$ n'est pas nul : la matrice $X^T X$ est inversible.
:::

:::attention
En pratique, on n'inverse pas la matrice : on résout le système avec `np.linalg.solve`, plus rapide et plus stable.
:::

:::point id=P3 type=nombre reponse="5"
Deux points : (1 ; 5) et (2 ; 10). Quel est le meilleur $a$ pour le modèle $y = a x$ ?
:::

## Avec de vraies données {#S5}

:::definition id=def-lots titre="Lots et époques"
On coupe les exemples mélangés en **lots**. Chaque lot donne une pente approchée, et un pas. Une lecture complète du fichier s'appelle une **époque**. Cette méthode porte le nom de descente de gradient **stochastique**.
:::

:::attention
Mise à l'échelle : la moyenne et l'écart-type se calculent sur l'apprentissage seul, puis s'appliquent à la validation, au test et aux clients de demain.
:::

:::python
```python
import numpy as np

rng = np.random.default_rng(1)
surface = rng.uniform(20, 120, 200)
etage = rng.integers(0, 10, 200)
prix = 4 * surface + 3 * etage + 50 + rng.normal(0, 10, 200)

# mettre à l'échelle, puis ajouter la colonne de 1
Z = np.column_stack([surface, etage])
Z = (Z - Z.mean(axis=0)) / Z.std(axis=0)
X = np.column_stack([np.ones(200), Z])

w = np.zeros(3)
PAS = 0.1
for tour in range(41):
    erreur = X @ w - prix
    if tour % 10 == 0:
        print(tour, round(np.mean(erreur ** 2), 1))
    w = w - PAS * 2 * X.T @ erreur / 200

exact = np.linalg.solve(X.T @ X, X.T @ prix)
print('descente :', np.round(w, 1))
print('formule  :', np.round(exact, 1))
```
:::

Les deux chemins mènent au même endroit. Mets `PAS` à 0,01, puis à 1,2 : dans un cas la perte traîne, dans l'autre elle s'envole.

:::point id=P4 type=nombre reponse="1.5"
Une surface de 90 m². Moyenne 60, écart-type 20. Que vaut-elle après la mise à l'échelle ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Votre modèle n'apprend pas »"
On regarde la perte, puis on remonte la chaîne.

--- solution ---

« Je trace la perte à chaque pas. Si elle explose, je divise le pas par dix. Si elle baisse très lentement, je le multiplie par trois. Si elle ne bouge pas du tout, je vérifie ma pente en la comparant à un petit écart : la perte juste après, moins la perte juste avant, divisée par la distance. Je regarde aussi l'échelle des colonnes. Pour un modèle linéaire, je compare enfin avec la formule exacte. »
:::

## Récapitulatif {#S7}

:::resume
- Réglage moins pas fois pente, et l'on recommence.
- Perte qui monte : pas trop grand. Perte qui traîne : trop petit.
- Droite et carrés : une équation suffit.
- Colonnes à l'échelle, exemples par lots.
- Validation qui remonte : on arrête.
:::

:::references
- [mit-6-036] couvre : descente de gradient, régression linéaire. En anglais.
- [stanford-cs229] couvre : équations normales, descente stochastique. En anglais.
:::

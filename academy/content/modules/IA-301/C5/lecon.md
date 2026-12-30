## Vingt patients faciles {#S1}

:::presentation
Un modèle vaut ce que vaut sa note. Ici, tu apprends à noter : faire tourner les exemples, choisir la bonne mesure, et fermer les portes par où la réponse pourrait entrer.
:::

:::objectifs
- Mettre en place une validation croisée.
- Choisir entre erreur absolue, quadratique et R².
- Noter un classement : F1 et AUC.
- Repérer une fuite, et dire combien une note tremble.
:::

## Chacun son tour {#S2}

:::definition id=def-plis titre="Validation croisée"
On coupe les exemples en $k$ **plis** de même taille. À chaque tour, un pli note le modèle appris sur les $k - 1$ autres. L'erreur de validation croisée est la moyenne des $k$ notes.
:::

:::methode titre="Choisir un réglage"
1. Mets le test de côté.
2. Coupe le reste en cinq ou dix plis.
3. Pour chaque réglage, calcule la moyenne des notes.
4. Garde le meilleur, puis réentraîne un seul modèle sur tous les plis.
5. Ouvre le test, une fois.
:::

:::point id=P1 type=nombre reponse="320"
400 exemples, cinq plis. Combien servent à apprendre à chaque tour ?
:::

## Noter un nombre {#S3}

:::definition id=def-r2 titre="Trois mesures"
Pour des erreurs $e_i = \hat{y}_i - y_i$ : l'erreur **absolue** moyenne est $\frac{1}{n}\sum |e_i|$. L'erreur **quadratique** moyenne est $\frac{1}{n}\sum e_i^2$, et sa racine se lit dans l'unité de $y$. Enfin
$$R^2 = 1 - \frac{\sum e_i^2}{\sum (y_i - \bar{y})^2}$$
:::

:::propriete id=prop-rmse titre="La racine quadratique domine"
La racine de l'erreur quadratique moyenne est toujours supérieure ou égale à l'erreur absolue moyenne. Elles sont égales seulement si toutes les erreurs ont la même taille.
:::

:::demonstration de=prop-rmse
La variance des $|e_i|$ est positive ou nulle. Or elle vaut la moyenne des carrés moins le carré de la moyenne. Donc la moyenne des $e_i^2$ est au moins le carré de la moyenne des $|e_i|$. On prend la racine. L'égalité demande une variance nulle, donc des $|e_i|$ tous égaux.
:::

:::point id=P2 type=nombre reponse="4"
Trois erreurs : +4, +2 et −6. Quelle est l'erreur absolue moyenne ?
:::

## Noter un classement {#S4}

:::definition id=def-auc titre="AUC"
C'est la probabilité qu'un cas positif, pris au hasard, reçoive une meilleure note qu'un cas négatif, pris au hasard. Une égalité compte pour moitié. Elle vaut 1/2 pour un classement au hasard, et 1 si tous les positifs sont devant.
:::

:::attention
L'AUC ne dépend ni du seuil, ni de la rareté des positifs. Quand ils sont très rares, regarde aussi la précision en tête de liste.
:::

:::point id=P3 type=nombre reponse="75" unite="%"
4 malades, 5 personnes saines. Le malade est devant dans 15 couples. Quelle est l'AUC ?
:::

## Ne pas se mentir {#S5}

Voici une fuite célèbre. Les colonnes sont tirées au hasard, comme la réponse : il n'y a **rien** à apprendre. Lis pourtant la première note.

:::python
```python
import numpy as np

rng = np.random.default_rng(0)
n = 60
X = rng.normal(size=(n, 2000))
y = rng.integers(0, 2, n) * 2 - 1

def meilleures(X, y):
    return np.argsort(-abs(X.T @ y))[:10]

def note(choix_dans_le_pli):
    justes = 0
    dehors = meilleures(X, y)
    for j in range(5):
        valide = np.arange(n) % 5 == j
        A, b = X[~valide], y[~valide]
        c = meilleures(A, b) if choix_dans_le_pli else dehors
        w = np.linalg.solve(A[:, c].T @ A[:, c] + np.eye(10), A[:, c].T @ b)
        justes += np.sum(np.sign(X[valide][:, c] @ w) == y[valide])
    return round(100 * justes / n)

print('colonnes choisies avant les plis :', note(False), '% de bonnes réponses')
print('colonnes choisies dans chaque pli :', note(True), '% de bonnes réponses')
```
:::

La première note est une illusion : les dix colonnes avaient déjà vu les réponses. La seconde tourne autour de 50 %, comme une pièce de monnaie.

:::attention
Trois portes à fermer : un calcul fait avant de séparer, un futur mélangé au passé, une même personne des deux côtés.
:::

:::point id=P4 type=nombre reponse="3"
Un écart-type de 30, sur 100 exemples. Quelle est l'erreur-type de la moyenne ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Votre concurrent annonce 97 % »"
Trois questions avant de s'inquiéter.

--- solution ---

« Je demanderais d'abord : 97 % de quoi ? Si une étiquette couvre 96 % des cas, ce n'est presque rien. Ensuite : sur quels exemples, et séparés comment ? Une même personne des deux côtés suffit à gonfler la note. Enfin : sur combien d'exemples ? Avec deux cents cas, la note tremble de plus d'un point. Puis je proposerais un test commun, sur des données que ni l'un ni l'autre n'a vues. »
:::

## Récapitulatif {#S7}

:::resume
- Chaque pli note une fois, apprend les autres fois.
- Absolue pour l'unité, quadratique pour les gros ratés.
- R² nul : pas mieux que la moyenne.
- F1 suit la plus faible, l'AUC note l'ordre.
- Séparer d'abord, calculer ensuite.
:::

:::references
- [mit-6-036] couvre : évaluation, validation croisée. En anglais.
- [stanford-cs229] couvre : choix d'un modèle, mesures. En anglais.
:::

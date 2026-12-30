## Zéro erreur {#S1}

:::presentation
Un modèle apprend sur des exemples, puis on l'utilise sur des cas nouveaux. Entre les deux, tout peut se perdre. Tu vas poser le problème proprement : des données, une erreur à rendre petite, et une façon honnête de juger.
:::

:::objectifs
- Écrire un problème sous la forme d'un tableau X et d'une réponse y.
- Calculer une perte, et savoir quelle réponse la rend petite.
- Séparer apprentissage, validation et test.
- Reconnaître un modèle trop simple, ou trop collé aux exemples.
:::

## Un exemple, une réponse {#S2}

:::definition id=def-supervise titre="Apprentissage supervisé"
On dispose de $n$ **exemples**. Chacun a des **caractéristiques** $x_i$, connues, et une **réponse** $y_i$, connue elle aussi. On cherche une fonction $f$ telle que $f(x)$ soit proche de $y$ pour des cas **nouveaux**. Si $y$ est un nombre, c'est une **régression**. Si $y$ est une étiquette, une **classification**.
:::

:::attention
Une caractéristique doit être connue **le jour où l'on prédit**. Une colonne remplie plus tard contient la réponse : c'est une fuite de données.
:::

:::point id=P1 type=nombre reponse="3"
Un tableau décrit 500 appartements : surface, étage, année, prix. On veut prédire le prix. Combien de caractéristiques ?
:::

## Mesurer une erreur {#S3}

:::definition id=def-perte titre="Perte et risque empirique"
La **perte** mesure une erreur. En régression, on prend souvent le carré : $(f(x) - y)^2$. Sa moyenne sur les exemples s'appelle l'erreur quadratique moyenne :
$$L(f) = \frac{1}{n} \sum_{i=1}^{n} (f(x_i) - y_i)^2$$
:::

:::propriete id=prop-moyenne titre="La meilleure réponse unique"
Parmi toutes les réponses constantes $c$, celle qui rend l'erreur quadratique moyenne la plus petite est la **moyenne** $m$ des $y_i$. Avec la valeur absolue à la place du carré, c'est une **médiane**.
:::

:::demonstration de=prop-moyenne
On écrit $c - y_i = (c - m) + (m - y_i)$, puis on développe le carré et l'on additionne :
$$\sum (c - y_i)^2 = n(c - m)^2 + 2(c - m)\sum (m - y_i) + \sum (m - y_i)^2$$
Par définition de la moyenne, $\sum (m - y_i) = 0$. Il reste $n(c - m)^2$, qui est positif ou nul, et un terme qui ne dépend pas de $c$. Le plus petit total est donc atteint pour $c = m$.

Pour la valeur absolue : déplacer $c$ d'un petit pas vers la droite rapproche des points situés à droite et éloigne des autres. La somme baisse tant qu'il y a plus de points à droite qu'à gauche. Elle cesse de baisser à la médiane.
:::

:::point id=P2 type=nombre reponse="10"
Vrais prix : 12 et 16. Prédits : 10 et 12. Quelle est l'erreur quadratique moyenne ?
:::

## Les cas jamais vus {#S4}

:::definition id=def-generalisation titre="Erreur d'apprentissage, erreur de généralisation"
La première se calcule sur les exemples appris. La seconde est l'erreur attendue sur un cas nouveau. On ne la connaît pas : on l'**estime** avec des exemples mis de côté.
:::

:::methode titre="Séparer honnêtement"
1. Mets le **test** de côté, au hasard, et ferme la boîte.
2. Partage le reste : **apprentissage** et **validation**.
3. Règle chaque modèle sur l'apprentissage.
4. Compare-les sur la validation, garde le meilleur.
5. Ouvre le test, une seule fois, et annonce ce nombre.
:::

:::attention
Avec des données qui ont une date, comme des cours de bourse, on ne tire pas au hasard : on apprend sur le passé et l'on teste sur la suite.
:::

:::point id=P3 type=nombre reponse="150"
200 exemples, 25 % mis de côté pour le test. Combien servent à apprendre ?
:::

## Choisir un modèle {#S5}

:::definition id=def-modele titre="Modèle et paramètres"
Un **modèle** est une famille de fonctions, comme les droites $f(x) = ax + b$. Les nombres à régler, $a$ et $b$, sont ses **paramètres**. Apprendre, c'est chercher les paramètres qui rendent la perte petite. Plus la famille est grande, mieux elle colle aux exemples, et plus elle risque de coller au hasard.
:::

Trois degrés de liberté, les mêmes quinze exemples. Regarde les deux colonnes.

:::python
```python
import numpy as np

rng = np.random.default_rng(1)

def exemples(n):
    x = rng.uniform(-1, 1, n)
    y = np.sin(3 * x) + rng.normal(0, 0.2, n)
    return x, y

x_appris, y_appris = exemples(15)
x_neuf, y_neuf = exemples(500)

def erreur(coefs, x, y):
    return np.mean((np.polyval(coefs, x) - y) ** 2)

print('degré  appris  nouveau')
for degre in (0, 1, 3, 9):
    coefs = np.polyfit(x_appris, y_appris, degre)
    a = erreur(coefs, x_appris, y_appris)
    b = erreur(coefs, x_neuf, y_neuf)
    print(f'{degre:5d}  {a:6.3f}  {b:7.3f}')
```
:::

L'erreur apprise descend toujours. L'autre descend, puis remonte. Change le nombre d'exemples appris, de 15 à 200, et relance : le grand modèle se calme.

:::point id=P4 type=nombre reponse="5"
Un modèle a une erreur de 4 sur les exemples appris et de 9 sur le test. Quel est l'écart ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Comment jugez-vous un modèle ? »"
Une référence, trois paquets, deux erreurs.

--- solution ---

« Je commence par une réponse toute simple, comme la moyenne : c'est la note à battre. Je sépare ensuite les exemples en trois : apprendre, choisir, juger. Si l'erreur est haute partout, le modèle est trop simple. Si elle est basse sur les exemples appris et haute ailleurs, il colle trop. J'annonce l'erreur de test, mesurée une seule fois, et je dis combien d'exemples elle contient. »
:::

## Récapitulatif {#S7}

:::resume
- X : les caractéristiques. y : la réponse.
- Une colonne remplie après la décision est une fuite.
- Le carré mène à la moyenne, la valeur absolue à la médiane.
- Apprendre, choisir, juger : trois paquets.
- Haut partout : trop simple. Grand écart : trop collé.
:::

:::references
- [mit-6-036] couvre : apprentissage supervisé, perte, généralisation. En anglais.
- [stanford-cs229] couvre : le même problème, avec plus de mathématiques. En anglais.
:::

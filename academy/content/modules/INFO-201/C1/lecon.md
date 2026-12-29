## Cinq appartements, une droite {#S1}

:::presentation
Une régression répond à une question simple : quand $x$ change, de combien $y$ change-t-il d'habitude ? Tu vas trouver la meilleure droite, d'abord à la main, puis avec NumPy, et vérifier que les deux sont d'accord.
:::

:::objectifs
- Mesurer les écarts entre des points et une droite.
- Construire la matrice de design et appeler `lstsq`.
- Retrouver la pente et la constante à la main.
- Contrôler le résultat avant de s'en servir.
:::

:::attention
Les loyers et les notes de ce chapitre sont inventés.
:::

## L'écart à la droite {#S2}

:::definition id=def-ecart titre="Résidu"
Le **résidu**, ou écart, vaut $e_i = y_i - (a + b x_i)$ : la valeur vraie moins la valeur prévue par la droite.
:::

:::definition id=def-mc titre="Moindres carrés"
La droite des **moindres carrés** est celle dont la somme $\sum e_i^2$ est la plus petite. Le carré empêche deux écarts opposés de s'annuler, et punit surtout les grands écarts.
:::

:::point id=P1 type=nombre reponse="-20" unite=€
Droite : 50 + 10 × surface. Un appartement de 30 m² se loue 330 €. Écart, en € ?
:::

## Le tableau que NumPy attend {#S3}

:::definition id=def-design titre="Matrice de design"
Un tableau $X$ avec une ligne par observation. La première colonne ne contient que des 1 : elle porte la constante. Chaque variable a ensuite sa colonne. Avec $c$ la colonne des coefficients, $X c$ donne toutes les prévisions.
:::

Une droite sur quatre appartements :

:::python
```python
import numpy as np
from numpy.linalg import lstsq

x = np.array([10, 20, 30, 40])
y = np.array([160, 240, 340, 460])

u = np.ones(len(x))
X = np.column_stack([u, x])
print(X.shape)

c = lstsq(X, y)[0]
print(np.round(c, 2).tolist())

e = y - X @ c
print(np.round(e, 1).tolist())
```
:::

La première ligne affiche la forme du tableau, la deuxième la constante puis la pente, la troisième les écarts. Change un loyer et relance : les deux coefficients bougent.

:::point id=P2 type=nombre reponse="8"
Quatre appartements. Combien de nombres dans la matrice de design ?
:::

## La pente, à la main {#S4}

:::propriete id=prop-pente titre="Pente et constante"
Avec $\bar{x}$ et $\bar{y}$ les moyennes, la droite des moindres carrés a pour pente $b = \dfrac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}$ et pour constante $a = \bar{y} - b \bar{x}$. La pente est la covariance divisée par la variance de $x$.
:::

:::demonstration de=prop-pente
Au creux, la dérivée de $\sum (y_i - a - b x_i)^2$ par rapport à $a$ est nulle : $\sum (y_i - a - b x_i) = 0$, donc $a = \bar{y} - b \bar{x}$. On remplace $a$ : il reste à rendre petite $\sum ((y_i - \bar{y}) - b (x_i - \bar{x}))^2$. C'est un trinôme en $b$, dont le creux est au quotient annoncé. Diviser les deux sommes par le nombre de points donne la covariance et la variance.
:::

:::point id=P3 type=nombre reponse="3"
Somme des produits des écarts : 24. Somme des carrés des écarts de $x$ : 8. Pente ?
:::

## Vérifier avant de croire {#S5}

:::propriete id=prop-somme titre="Les écarts s'annulent"
Avec une constante dans le modèle, la somme des résidus des moindres carrés est nulle.
:::

:::demonstration de=prop-somme
C'est l'égalité obtenue au creux en dérivant par rapport à la constante : $\sum (y_i - a - b x_i) = 0$. Sans constante, on ne dérive pas par rapport à elle, et rien n'oblige cette somme à être nulle.
:::

:::exemple titre="Deux contrôles sur quatre appartements"
Surfaces 10, 20, 30, 40. Écarts 10, −10, −10, 10.

--- solution ---

Somme des écarts : 0. Somme des produits surface × écart : $100 - 200 - 300 + 400 = 0$. Les deux conditions du creux sont remplies.
:::

:::point id=P4 type=nombre reponse="-5"
Trois points, une droite des moindres carrés avec constante. Deux écarts : 9 et −4. Le troisième ?
:::

## Comme un quant {#S6}

:::exemple titre="« Que regardes-tu avant de donner une pente ? »"
Une question d'entretien.

--- solution ---

Le nuage de points d'abord. La forme de la matrice ensuite, pour être sûr de la constante. La somme des écarts, qui doit être nulle. Enfin l'étendue des données : je ne prévois rien en dehors. Et je rappelle qu'une pente décrit des observations, elle ne prouve pas une cause.
:::

## Récapitulatif {#S7}

:::resume
- Écart = vrai − prévu ; on rend petite la somme des carrés.
- Matrice de design : une colonne de 1, puis les variables.
- Pente = covariance / variance ; la droite passe par le point moyen.
- Somme des écarts nulle : premier contrôle.
:::

:::references
- [mit-18-06] couvre : projections et moindres carrés ; en anglais.
- [numpy-debutants] couvre : tableaux et calcul avec NumPy ; en anglais.
- [stanford-cs229] couvre : régression linéaire et moindres carrés ; en anglais.
:::

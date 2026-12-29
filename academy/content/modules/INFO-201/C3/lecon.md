## Même pente, autre histoire {#S1}

:::presentation
Une régression donne toujours une droite, même quand il n'y en a pas. Ce chapitre t'apprend à demander des comptes : à quel point les points la suivent-ils, qu'a-t-elle raté, et tient-elle grâce à un seul point ?
:::

:::objectifs
- Calculer et lire un $R^2$.
- Tracer les écarts et y chercher une forme.
- Trouver le point qui pèse le plus sur la pente.
- Juger une droite sur des données qu'elle n'a pas vues.
:::

:::attention
Les données de ce chapitre sont inventées.
:::

## Un nombre pour la qualité {#S2}

:::definition id=def-r2 titre="R²"
$R^2 = 1 - \dfrac{\sum (y_i - p_i)^2}{\sum (y_i - \bar{y})^2}$, où $p_i$ est la prévision de la droite. C'est la part de la variance de $y$ que la droite explique, par rapport à la simple moyenne.
:::

:::propriete id=prop-r2 titre="R² et corrélation"
Avec une seule variable et une constante, le $R^2$ sur les données d'apprentissage est le carré de la corrélation.
:::

:::demonstration de=prop-r2
Les prévisions s'écartent de leur moyenne de $b(x_i - \bar{x})$. La part expliquée vaut donc $\dfrac{b^2 \, \mathrm{Var}(x)}{\mathrm{Var}(y)}$. Avec $b = \dfrac{\mathrm{Cov}(x, y)}{\mathrm{Var}(x)}$, il reste $\dfrac{\mathrm{Cov}(x, y)^2}{\mathrm{Var}(x) \, \mathrm{Var}(y)}$ : la corrélation au carré.
:::

:::point id=P1 type=nombre reponse="0.75"
Somme des carrés autour de la moyenne : 120. Autour de la droite : 30. $R^2$ ?
:::

## Le dessin des écarts {#S3}

:::python
```python
import numpy as np
import matplotlib.pyplot as plt

x = np.arange(0, 11)
y = x ** 2
b, h = np.polyfit(x, y, 1)
p = h + b * x
e = y - p

r = 1 - (e @ e) / np.var(y) / 11
print('R2 :', round(float(r), 2))

plt.scatter(p, e)
plt.axhline(0)
plt.xlabel('prévision')
plt.ylabel('écart')
plt.show()
```
:::

Le $R^2$ dépasse 0,9, et le dessin montre un sourire : la relation est une courbe. Remplace `x ** 2` par `2 * x + 5` et relance.

:::point id=P2 type=nombre reponse="3"
Un point a un écart de 15. L'écart type des écarts vaut 5. À combien d'écarts types est-il ?
:::

## Un seul point peut tout changer {#S4}

:::definition id=def-influent titre="Point influent"
Un point est **influent** quand la droite change beaucoup si on le retire. Il est en général loin des autres en $x$, et hors de leur alignement.
:::

On ne supprime pas un point parce qu'il dérange. On cherche son histoire : une erreur se corrige, un vrai krach se garde, et le rapport donne les deux résultats.

:::point id=P3 type=nombre reponse="25" unite=%
Pente sans un point : 2. Avec lui : 2,5. De combien de % la change-t-il ?
:::

## Juger sur du neuf {#S5}

:::methode titre="Apprendre et vérifier sur des données différentes"
1. Coupe les données dans l'ordre du temps.
2. Estime la droite sur la première partie.
3. Calcule ses erreurs sur la seconde.
4. Compare ces erreurs à celles de la moyenne : c'est le $R^2$ sur données neuves.
:::

Ce $R^2$ peut être négatif. La droite fait alors pire que la moyenne : elle avait appris du hasard.

:::point id=P4 type=nombre reponse="-0.25"
Données neuves. Somme des carrés des erreurs : 50 avec la droite, 40 avec la moyenne. $R^2$ ?
:::

## Comme un quant {#S6}

:::exemple titre="« Ton R² est de 0,3. C'est mauvais ? »"
Une question d'entretien.

--- solution ---

Tout dépend de la question. Pour décrire le lien d'une action avec l'indice, 0,3 est banal : l'entreprise a sa vie propre. Pour prévoir le rendement de demain, 0,3 serait si grand que je chercherais une erreur. Dans les deux cas, je montre le dessin des écarts et le résultat sur des données neuves.
:::

## Récapitulatif {#S7}

:::resume
- $R^2$ : part de la variance expliquée ; avec une variable, corrélation au carré.
- Une forme dans les écarts : la droite a raté quelque chose.
- Un point loin et hors de l'alignement peut faire basculer la pente.
- Le vrai test : des données neuves.
:::

:::references
- [stanford-cs229] couvre : régression linéaire et erreur sur des données neuves ; en anglais.
- [numpy-debutants] couvre : calcul sur tableaux ; en anglais.
- [matplotlib-debut] couvre : tracer un nuage de points ; en anglais.
:::

## −75 % en un jour {#S1}

:::presentation
Six projets, six programmes que tu peux montrer. Le premier part d'un fichier de prix imparfait et arrive à une page de rapport. Tu écris une brique à la fois, puis tu les assembles.
:::

:::objectifs
- Repérer et traiter les défauts d'un fichier de prix.
- Calculer un rendement annuel, une volatilité, une pire baisse.
- Écrire une page que l'on comprend en trente secondes.
:::

:::attention
Orvane et Lumo n'existent pas. Leurs prix sont inventés.
:::

## Un fichier plein de pièges {#S2}

:::methode titre="Avant tout calcul"
1. Une seule ligne par jour, rangée par date.
2. Aucun prix négatif, nul, ou dix fois trop grand.
3. Une liste des sauts, relue à la main.
4. Les divisions de titres corrigées dans le passé.
5. Un compte des lignes modifiées, à écrire dans le rapport.
:::

:::point id=P1 type=nombre reponse="30" unite=€
Un titre à 150 € est coupé en cinq. Quel cours ajusté pour la veille, en € ?
:::

## Combien a-t-on gagné ? {#S3}

:::definition id=def-annuel titre="Rendement annualisé"
Pour un rendement total $R$ sur $T$ années, c'est le taux $r$ tel que $(1 + r)^T = 1 + R$, donc $r = (1 + R)^{1/T} - 1$.
:::

:::point id=P2 type=nombre reponse="20" unite=%
Une action gagne 44 % en deux ans. Rendement annuel, en % ?
:::

## Combien a-t-on tremblé ? {#S4}

:::definition id=def-baisse titre="Pire baisse"
$\max_t \left(1 - \dfrac{P_t}{\max_{s \leq t} P_s}\right)$ : la plus grande chute depuis le sommet déjà atteint.
:::

:::point id=P3 type=nombre reponse="40" unite=%
Clôtures : 160, 200, 150, 120 €. Pire baisse, en % ?
:::

## Une page, pas dix {#S5}

:::definition id=def-rapport titre="La page du projet"
- La question, et la réponse en une phrase.
- Le graphique, avec un axe honnête.
- Trois nombres : rendement annuel, volatilité, pire baisse.
- Une comparaison avec un indice.
- Les limites : durée, dividendes, lignes corrigées, choix de l'action.
:::

Voici le programme assemblé, sur deux ans de prix fabriqués.

:::python
```python
import random
import pandas as pd
import matplotlib.pyplot as plt

g = random.Random(5)
p = [100]
for _ in range(504):
    p.append(p[-1] * (1 + g.gauss(0.0004, 0.015)))
p = pd.Series(p)

r = p.pct_change().dropna()
an = (p.iloc[-1] / p.iloc[0]) ** (252 / len(r)) - 1
vol = r.std() * 252 ** 0.5
baisse = (1 - p / p.cummax()).max()

print(f'Orvane : {100*an:+.1f} % par an')
print(f'volatilité {100*vol:.0f} %')
print(f'pire baisse {100*baisse:.0f} %')

plt.plot(p)
plt.plot(p.cummax(), '--')
plt.ylabel('cours')
plt.xlabel('jour')
plt.show()
```
:::

Change la graine `5` : même moyenne, même volatilité, et pourtant une tout autre histoire.

:::point id=P4 type=nombre reponse="1690" unite=€
1 000 € placés à 30 % par an pendant deux ans. Combien à la fin, en € ?
:::

## Comme un quant {#S6}

:::exemple titre="Refaire ce projet sur ton ordinateur"
Pour le montrer, il doit être à toi.

--- solution ---

Choisis une action **avant** de regarder sa courbe. Télécharge cinq ans de prix depuis une source que tu peux citer. Récris les six briques sans copier. Ajoute un essai pour chacune. Écris une page, puis publie le tout avec un mode d'emploi de cinq lignes. En entretien, tu parleras de tes choix, pas du code.
:::

## Récapitulatif {#S7}

:::resume
- D'abord soupçonner le fichier.
- Rendement annualisé, jamais divisé.
- Pire baisse : depuis le dernier sommet.
- Une page : question, réponse, danger, limites.
:::

:::references
- [pandas-10-minutes] couvre : séries, tri, regroupements ; en anglais.
- [matplotlib-debut] couvre : tracer et légender une courbe ; en anglais.
:::

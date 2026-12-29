## L'action qui amplifie {#S1}

:::presentation
Une action monte. Est-ce elle, ou tout le marché ? Une droite répond à cette question. Sa pente s'appelle le bêta, sa constante l'alpha. Le calcul tient en une ligne : tout le soin va dans les dates, et dans ce que l'on dit ensuite.
:::

:::objectifs
- Aligner les dates d'une action et d'un indice.
- Estimer un bêta et un alpha avec NumPy.
- Les expliquer avec des mots simples.
- Dire ce qu'ils ne prouvent pas.
:::

:::attention
Actions, indices et rendements de ce chapitre sont inventés.
:::

## Les mêmes jours, face à face {#S2}

:::definition id=def-aligner titre="Séries alignées"
Deux séries sont **alignées** quand chaque ligne porte la même date des deux côtés, et que les deux rendements couvrent la même durée. On aligne les cours d'abord, on calcule les rendements ensuite.
:::

:::python
```python
import pandas as pd

action = {'01-05': 100, '01-07': 104,
          '01-08': 101}
indice = {'01-05': 50, '01-06': 51,
          '01-07': 51.5, '01-08': 51}

t = pd.DataFrame({'a': action,
                  'm': indice})
t = t.sort_index()
print(t)

t = t.dropna()
r = 100 * t.pct_change().dropna()
print(r.round(2))
```
:::

Le premier tableau montre le trou du 6 janvier. Après `dropna`, les deux premiers rendements couvrent la même durée : du 5 au 7.

:::point id=P1 type=nombre reponse="2"
Action : lundi, mardi, vendredi. Indice : mardi, jeudi, vendredi. Combien de jours communs ?
:::

## Mesurer le bêta {#S3}

:::definition id=def-beta titre="Modèle de marché"
On écrit $r_a = \alpha + \beta r_m + e$ : le rendement de l'action, une constante, le **bêta** fois le rendement de l'indice, et un écart. Le bêta vaut la covariance de l'action et de l'indice, divisée par la variance de l'indice.
:::

Un bêta de 1,5 veut dire : quand l'indice bouge de 1 %, l'action bouge de 1,5 % en moyenne, dans le même sens. Il ne dit rien des secousses propres à l'entreprise.

:::point id=P2 type=nombre reponse="4.2" unite=%
Bêta : 1,4. L'indice gagne 3 %. Rendement moyen attendu de l'action, en % ?
:::

## Ce que l'indice n'explique pas {#S4}

:::definition id=def-alpha titre="Alpha"
L'**alpha** est la constante de la droite : le rendement moyen qui reste, une fois retiré bêta × indice. On le compte souvent sur des rendements au-dessus du taux sans risque.
:::

:::exemple titre="Un fonds qui bat l'indice, sans alpha"
Fonds : 18 %. Indice : 12 %. Bêta : 1,5.

--- solution ---

L'indice explique $1{,}5 \times 12 = 18$ %. L'alpha est nul : le fonds a seulement pris plus de risque de marché.
:::

:::point id=P3 type=nombre reponse="2" unite=%
Action : 11 %. Indice : 6 %. Bêta : 1,5. Alpha, en % ?
:::

## Ce que le bêta ne prouve pas {#S5}

:::methode titre="Quatre phrases à écrire sous un bêta"
1. L'indice choisi, la période et la fréquence.
2. La fourchette : la mesure, plus ou moins deux erreurs types.
3. Ce qui a changé dans l'entreprise depuis.
4. « Mesuré sur le passé » : ce n'est pas une promesse.
:::

Le calcul des erreurs types s'apprend dans les modules de statistiques. Ici, tu les lis dans la sortie d'un logiciel.

:::point id=P4 type=nombre reponse="0.8"
Bêta : 1,1. Erreur type : 0,15. Bas de la fourchette à deux erreurs types ?
:::

## Comme un quant {#S6}

:::exemple titre="« Ton action japonaise a un bêta de 0,1 avec l'indice américain. »"
Une question d'entretien.

--- solution ---

Je regarde les horaires avant de conclure. Tokyo ferme avant l'ouverture de New York : l'action réagit le lendemain. Je décale l'indice d'un jour, ou je passe à des rendements hebdomadaires. Le bêta remonte alors, et l'action n'est plus « sans lien » avec l'indice.
:::

## Récapitulatif {#S7}

:::resume
- Dates communes d'abord, rendements ensuite.
- Bêta = covariance avec l'indice / variance de l'indice.
- Alpha = rendement − bêta × indice.
- Toujours écrire indice, période, fréquence et fourchette.
:::

:::references
- [bkm-investments] couvre : modèle de marché, bêta et alpha ; ouvrage non ouvert.
- [pandas-10-minutes] couvre : tableaux, dates et valeurs absentes ; en anglais.
- [numpy-debutants] couvre : calcul sur tableaux ; en anglais.
:::

## Le total qui double {#S1}

:::presentation
Une table de prix ne répond encore à aucune question. Il faut comparer chaque jour à la veille, classer, faire des paquets, et rapprocher plusieurs tables. Quatre familles de gestes suffisent pour la plupart des analyses, et chacune a son piège.
:::

:::objectifs
- Calculer des rendements, une moyenne mobile et la courbe d'une stratégie.
- Trier une table et garder le haut du classement.
- Résumer par secteur, par client ou par mois.
- Fusionner deux tables sans perdre ni recopier de lignes.
:::

Les actions, les ordres et les prix de ce chapitre sont inventés.

## Comparer avec la veille {#S2}

:::definition id=def-decaler titre="Décaler et rouler"
- `p.shift(1)` : la valeur de la veille, en face de chaque jour.
- `p.diff()` : l'écart avec la veille.
- `p.pct_change()` : le rendement depuis la veille.
- `p.rolling(20).mean()` : la moyenne des 20 derniers jours. Les 19 premières cases sont vides.
:::

:::python
```python
import pandas as pd
p = pd.Series([8, 10, 5])
t = pd.DataFrame({'p': p})
t['veille'] = p.shift(1)
t['r'] = p.pct_change()
print(t)
```
```sortie
    p  veille     r
0   8     NaN   NaN
1  10     8.0  0.25
2   5    10.0 -0.50
```
:::

:::attention
Un signal calculé avec le prix du soir ne peut agir que le lendemain. On mesure donc une stratégie avec `s.shift(1) * r`.
:::

:::point id=P1 type=nombre reponse="25" unite="%"
Les prix sont 20, puis 25. Que donne `pct_change` le second jour, en % ?
:::

## Mettre dans l'ordre {#S3}

:::methode titre="Trois rangements"
1. `t.sort_values('r')` : par valeur, du plus petit au plus grand. `ascending=False` renverse l'ordre.
2. `t.sort_index()` : par étiquette, pour remettre des dates dans l'ordre.
3. `t.nlargest(3, 'r')` : seulement les trois plus grandes.
:::

Les étiquettes voyagent avec leur ligne : après un tri, `t.iloc[0]` est la première ligne, et `t.loc[0]` est celle qui portait l'étiquette 0.

:::point id=P2 type=nombre reponse="2"
`p = pd.Series([6, 2, 9])`. Que vaut `p.sort_values().iloc[0]` ?
:::

## Regrouper {#S4}

:::definition id=def-grouper titre="Regroupement"
`t.groupby('s')['v'].sum()` fait un paquet par valeur de `s`, prend la colonne `v` de chaque paquet et l'additionne. Le résultat est une série dont les étiquettes sont les noms des groupes.

- `sum`, `mean`, `count`, `max`, `last` : une réponse par paquet.
- `size` : le nombre de lignes de chaque paquet.
:::

:::attention
La moyenne des moyennes n'est pas la moyenne de tout, sauf si tous les paquets ont la même taille.
:::

:::point id=P3 type=nombre reponse="3"
La colonne `s` contient A, B, A et C. Combien de lignes dans `t.groupby('s')['v'].sum()` ?
:::

## Fusionner {#S5}

:::propriete id=prop-fusion titre="Ce que garde une fusion"
`a.merge(b, on='nom')` met côte à côte les lignes de même nom.

- `how='inner'`, le réglage par défaut : seulement les noms présents des deux côtés.
- `how='left'` : toutes les lignes de gauche, avec des cases vides s'il le faut.
- `how='outer'` : tous les noms.

Un nom présent $k$ fois à gauche et $m$ fois à droite donne $k \times m$ lignes.
:::

:::point id=P4 type=nombre reponse="6"
Un nom figure 2 fois à gauche et 3 fois à droite. Combien de lignes donne-t-il ?
:::

## Comme un quant {#S6}

:::exemple titre="La valeur par secteur, contrôlée"
Tu as une table de positions `q` et une table de secteurs `s`. Comment obtenir la valeur par secteur sans te tromper ?

--- solution ---

1. `s['nom'].duplicated().sum()` doit valoir 0.
2. `t = q.merge(s, on='nom', how='left')`, puis `len(t)` doit être égal à `len(q)`.
3. `t['s'].isna().sum()` : les positions sans secteur.
4. `t.groupby('s')['v'].sum()`, dont le total doit égaler `q['v'].sum()`.

Trois contrôles pour un seul calcul. Ils tiennent en trois lignes, et ils évitent les erreurs qui ne disent rien.
:::

**Ton tour.** Reprends la stratégie du lendemain. Que devient-elle si tu exiges deux hausses de suite avant d'acheter ?

## Récapitulatif {#S7}

:::resume
- `pct_change` : chaque prix contre la veille.
- `s.shift(1) * r` : la décision d'hier, le gain d'aujourd'hui.
- Un tri déplace aussi les étiquettes.
- `groupby` : par quoi, sur quelle colonne, quelle question.
- `merge` : contrôle les doublons avant, les vides après.
:::

:::references
- [pandas-10-minutes] couvre : les opérations, le regroupement et la fusion ; en anglais.
:::

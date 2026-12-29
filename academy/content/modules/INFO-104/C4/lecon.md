## Une somme bizarre {#S1}

:::presentation
Les données financières arrivent dans des fichiers écrits par d'autres : des virgules à la place des points, des dates américaines, des trous, des lignes en double. Ce chapitre apprend à les lire, à vérifier ce que pandas a compris, et à les réparer sans tricher.
:::

:::objectifs
- Lire un fichier CSV avec les bons réglages.
- Repérer et corriger une colonne de nombres lue comme du texte.
- Mettre les dates en étiquettes et choisir une période.
- Compter les trous, les doublons et les sauts avant de calculer.
:::

Les prix de ce chapitre sont inventés. Dans l'app, un texte joue le rôle du fichier.

## Du fichier à la table {#S2}

:::methode titre="Lire un fichier CSV"
1. Ouvre le fichier dans un éditeur de texte et regarde les premières lignes.
2. Choisis les réglages : `sep=';'` pour le séparateur, `decimal=','` pour les décimales, `skiprows=3` pour sauter un en-tête.
3. Lis avec `read_csv`, puis affiche `t.shape` et `t.head()`, les cinq premières lignes.
:::

:::python
```python
from io import StringIO
from pandas import read_csv
x = """jour;prix
lundi;10,5
mardi;12"""
t = read_csv(StringIO(x),
      sep=';', decimal=',')
print(t)
```
```sortie
    jour  prix
0  lundi  10.5
1  mardi  12.0
```
:::

:::point id=P1 type=nombre reponse="8"
Un fichier contient une ligne de titres et 8 lignes de données. Que vaut `len(t)` ?
:::

## Des nombres qui n'en sont pas {#S3}

:::definition id=def-types titre="Le type d'une colonne"
`t.dtypes` donne le type de chaque colonne.

- `float64` ou `int64` : des nombres.
- `str` : du texte. Une seule case illisible suffit pour que toute la colonne devienne du texte.

`pd.to_numeric(s, errors='coerce')` convertit et met NaN dans les cases illisibles.
:::

:::attention
Des textes s'additionnent et se comparent sans erreur : `'2' + '10'` donne `'210'`, et le maximum de `'2'` et `'10'` est `'2'`.
:::

:::point id=P2 type=nombre reponse="23"
Quel nombre s'affiche avec `pd.Series(['2', '3']).sum()` ?
:::

## Le temps dans l'index {#S4}

:::propriete id=met-dates titre="Des dates en étiquettes"
Avec `read_csv(f, index_col=0, parse_dates=True)`, la première colonne devient un index de dates. On peut alors écrire :

- `t.loc['2026-02']` : tout le mois.
- `t.loc['2026']` : toute l'année.
- `t.loc['2026-02-02':'2026-02-06']` : une période, les deux bouts compris.

Pour des dates écrites jour/mois/année : `pd.to_datetime(s, dayfirst=True)`.
:::

:::point id=P3 type=nombre reponse="2"
Que vaut `pd.to_datetime('05/02/2026', dayfirst=True).month` ?
:::

## Trous et doublons {#S5}

:::methode titre="Les trois contrôles"
1. **Les trous** : `t.isna().sum()`, colonne par colonne.
2. **Les répétitions** : `t.duplicated().sum()`.
3. **L'ordre** : `t.sort_index()` si la date la plus récente est en haut.
:::

:::propriete id=prop-report titre="Reporter, jamais anticiper"
`ffill()` met dans un trou la dernière valeur connue. `bfill()` y met la suivante : dans un test de stratégie, c'est utiliser une information du futur.
:::

:::point id=P4 type=nombre reponse="8"
Une table a 10 lignes, dont 2 avec un trou. Que vaut `len(t.dropna())` ?
:::

## Comme un quant {#S6}

:::exemple titre="Un fichier, cinq minutes"
On te donne vingt ans de prix d'une action. Que fais-tu avant de tester ta stratégie ?

--- solution ---

1. La forme et les types : environ 250 lignes par année, une colonne de nombres.
2. Les trous, les répétitions, l'ordre des dates.
3. Les sauts de plus de 20 % : une vraie nouvelle, ou une division du titre ?
4. L'origine : ces prix sont-ils ajustés ? Le fichier contient-il aussi les entreprises disparues ?

Les trois premiers points se programment. Le dernier se demande à la personne qui fournit le fichier.
:::

**Ton tour.** Écris une fonction qui rend la forme, le nombre de trous, le nombre de doublons et le plus grand saut. Tu la relanceras sur chaque fichier que tu recevras.

## Récapitulatif {#S7}

:::resume
- `sep` et `decimal` : regarde le fichier avant de lire.
- `t.shape`, puis `t.dtypes`.
- Une case illisible change toute la colonne en texte.
- `dayfirst=True` pour les dates françaises.
- `ffill` reporte le passé, `bfill` triche.
- Un fichier propre peut oublier des entreprises.
:::

:::references
- [pandas-10-minutes] couvre : la lecture d'un fichier CSV, les dates et les valeurs manquantes ; en anglais.
:::

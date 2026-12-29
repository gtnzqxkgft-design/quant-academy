## La ligne 4 017 {#S1}

:::presentation
Un programme qui lit de vraies données rencontre des cases absurdes. Ce chapitre apprend à prévoir une erreur, à en lever une quand une valeur n'a pas de sens, puis à ranger un programme en fonctions et en modules que l'on peut tester.
:::

:::objectifs
- Attraper une erreur prévue avec `try` et `except`.
- Lever une erreur claire avec `raise`.
- Découper un programme en petites fonctions.
- Importer un module, et faire de son fichier un programme propre.
:::

Les prix et les ordres de ce chapitre sont inventés.

## Prévoir l'erreur {#S2}

:::definition id=def-try titre="`try` et `except`"
Python exécute le bloc `try`. Si l'erreur nommée arrive, il saute dans le bloc `except`, puis continue après. Sans erreur, le bloc `except` est ignoré.

- `ValueError` : la valeur ne convient pas, comme dans `int("abs")`.
- `KeyError` : la clé manque dans un dictionnaire.
- `FileNotFoundError` : le fichier est introuvable.
:::

:::python
```python
for t in ["12", "abs"]:
    try:
        print(int(t))
    except ValueError:
        print("illisible :", t)
```
```sortie
12
illisible : abs
```
:::

:::attention
Nomme toujours l'erreur prévue. Un `except:` seul attrape aussi celles que tu n'avais pas imaginées, et les cache.
:::

:::point id=P1 type=nombre reponse="2"
Une boucle convertit `"4"`, `"x"`, `"9"` et `""` avec `int`, chacun dans son propre `try`. Combien de conversions réussissent ?
:::

## Lever l'erreur soi-même {#S3}

:::definition id=def-raise titre="`raise`"
`raise ValueError(message)` arrête la fonction et lève une erreur. Celui qui l'a appelée peut l'attraper. Un bon message dit **quoi**, **où**, et ce qu'on attendait.
:::

:::point id=P2 type=nombre reponse="2"
Une fonction lève une erreur si la quantité est négative. On l'appelle avec 5, −2 et 0, chaque fois dans un `try`. Combien d'appels réussissent ?
:::

## Un métier par fonction {#S4}

:::propriete id=prop-decouper titre="Découper un programme"
- Une fonction fait **une** chose, et rend un résultat.
- Lire, calculer et écrire sont trois fonctions différentes.
- La fonction de calcul ne lit aucun fichier et n'affiche rien : on la teste avec un exemple dont on connaît la réponse.
:::

:::point id=P3 type=nombre reponse="7"
`double(x)` rend `2 * x`, et `suivant(x)` rend `x + 1`. Que vaut `suivant(double(3))` ?
:::

## Les boîtes d'outils {#S5}

:::definition id=def-module titre="Module"
Un **module** est un fichier Python dont on réutilise les fonctions.

- `import math` : on écrit `math.sqrt(9)`.
- `import math as m` : on écrit `m.sqrt(9)`.
- `from math import sqrt` : on écrit `sqrt(9)`.

Ton propre fichier `outils.py` est aussi un module : `import outils`.
:::

:::point id=P4 type=nombre reponse="7"
Après `import math`, que vaut `math.sqrt(49)` ?
:::

## Lancé, ou importé ? {#S6}

:::definition id=def-script titre="Programme ou module"
Importer un fichier l'exécute une fois. Le bloc placé sous `if __name__ == "__main__":` ne tourne que si le fichier est **lancé directement**. On y met l'appel qui démarre le travail.
:::

L'ordre habituel d'un fichier : les imports, les réglages, les fonctions, puis ce bloc.

:::point id=P5 type=nombre reponse="0"
Un fichier contient deux fonctions, et un seul `print`, sous `if __name__ == "__main__":`. Combien de lignes s'affichent quand un autre fichier l'importe ?
:::

## Comme un quant {#S7}

:::exemple titre="Un petit programme propre"
Tu dois calculer le rendement moyen d'un fichier de prix. Comment ranges-tu le programme ?

--- solution ---

1. `charger(nom)` lit le fichier, saute les cases illisibles, et rend les prix **et** le nombre de cases sautées.
2. `rendements(prix)` calcule, sans rien afficher.
3. `rapport(r, sautes)` écrit le résultat, avec le nombre de cases sautées.
4. Sous `if __name__ == "__main__":`, trois lignes enchaînent le tout.
:::

**Ton tour.** Reprends un de tes programmes. Donne un nom à chaque morceau : lire, calculer, écrire. Lequel mélange deux métiers ?

## Récapitulatif {#S8}

:::resume
- `try`, `except` : l'erreur prévue, nommée.
- `raise` : refuser une valeur absurde.
- Une fonction, un métier, un résultat rendu.
- `import` : la boîte d'outils.
- `"__main__"` : lancé, pas importé.
- Dis combien tu as sauté.
:::

:::references
- [python-tutoriel-fr] couvre : les erreurs, les exceptions et les modules.
- [mit-6-0001] couvre : le test, le débogage et les exceptions ; en anglais.
:::

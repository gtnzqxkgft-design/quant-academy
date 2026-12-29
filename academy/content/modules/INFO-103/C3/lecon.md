## Cinq cents opérations, vingt comptes {#S1}

:::presentation
Une liste retrouve une valeur par son numéro. Un **dictionnaire** la retrouve par un nom : c'est la structure la plus utilisée en Python. Ce chapitre apprend à compter, à additionner et à regrouper des données par clé, en une seule boucle.
:::

:::objectifs
- Lire, ajouter et remplacer une valeur par sa clé.
- Compter des occurrences.
- Parcourir les clés, les valeurs ou les deux.
- Additionner et regrouper par clé.
- Lire une liste de fiches.
:::

Les portefeuilles, les cours et les opérations de ce chapitre sont inventés.

## Une étiquette, une valeur {#S2}

:::definition id=def-dico titre="Dictionnaire"
Un **dictionnaire** associe à chaque **clé** une **valeur** : `{"ALTO": 50, "BUZE": 20}`.

- `d[k]` lit la valeur, et provoque une erreur si la clé manque.
- `d.get(k, x)` renvoie `x` si la clé manque.
- `d[k] = v` crée la case, ou remplace sa valeur.
- `k in d` dit si la **clé** existe.

Chaque clé est unique. Une clé ne doit pas pouvoir changer : un nombre, un texte ou un tuple conviennent, une liste non.
:::

:::point id=P1 type=nombre reponse="15"
`d = {"A": 5, "B": 8}`, puis `d["A"] = 7`. Que vaut `d["A"] + d["B"]` ?
:::

## Compter sans se tromper {#S3}

:::methode titre="Compter des occurrences"
1. Partir d'un dictionnaire vide.
2. Parcourir les éléments.
3. À chaque fois : `d[x] = d.get(x, 0) + 1`.
:::

:::python
```python
d = {}
for x in ["achat", "vente", "achat"]:
    d[x] = d.get(x, 0) + 1
print(d)
```
```sortie
{'achat': 2, 'vente': 1}
```
:::

:::point id=P2 type=nombre reponse="3"
On compte ainsi les lettres du mot `"canada"`. Que vaut `d["a"]` ?
:::

## Passer sur chaque case {#S4}

:::propriete id=prop-parcours titre="Trois parcours"
- `for k in d` ou `d.keys()` : les clés.
- `d.values()` : les valeurs.
- `for k, v in d.items()` : les paires, déballées.

L'ordre est celui des ajouts. `sum(d.values())` et `max(d.values())` travaillent sur les valeurs.
:::

:::point id=P3 type=nombre reponse="15"
`d = {"A": 4, "B": 6, "C": 5}`. Que vaut `sum(d.values())` ?
:::

## Regrouper {#S5}

:::propriete id=prop-regrouper titre="Regrouper par clé"
Pour additionner des montants par clé : `d[k] = d.get(k, 0) + m`.

Pour garder les éléments : on crée une liste vide à la première rencontre, puis `d[k].append(x)`.
:::

:::python
```python
l = [("A", 5), ("B", 2), ("A", 3)]
d = {}
for c, m in l:
    d[c] = d.get(c, 0) + m
print(d)
```
```sortie
{'A': 8, 'B': 2}
```
:::

La somme des totaux est égale à la somme des montants de départ. C'est un contrôle simple, à faire chaque fois.

:::point id=P4 type=nombre reponse="6"
On regroupe `("A", 2)`, `("B", 5)` et `("A", 4)`. Que vaut `d["A"]` ?
:::

## Des fiches {#S6}

:::definition id=def-fiche titre="Enregistrement"
Une **fiche** est un dictionnaire dont les clés sont des noms de champs : `{"n": "ALTO", "q": 10}`. Un tableau de données est alors une **liste de fiches** : `l[0]["q"]` lit le champ « q » de la première.
:::

:::point id=P5 type=nombre reponse="4"
`l = [{"n": "ALTO", "q": 10}, {"n": "BUZE", "q": 4}]`. Que vaut `l[1]["q"]` ?
:::

## Comme un quant {#S7}

:::exemple titre="La question d'entretien"
« Trouvez deux nombres d'une liste dont la somme vaut 10. »

--- solution ---

1. **L'idée simple.** Essayer toutes les paires : deux boucles, très lent sur une longue liste.
2. **La bonne question.** Quand je lis 3, je cherche 7. L'ai-je déjà vu ?
3. **La structure.** Je range chaque nombre lu dans un ensemble, ou dans un dictionnaire si je veux aussi sa position.
4. **Le coût.** Une seule boucle, et une recherche presque immédiate à chaque tour.
:::

**Ton tour.** Prends tes dix dernières dépenses. Regroupe-les à la main, par catégorie, puis vérifie que la somme des totaux est bien celle de départ.

## Récapitulatif {#S8}

:::resume
- `d[k]` lit, `d[k] = v` range.
- Clé absente : erreur, ou `get`.
- Compter : ancien, ou zéro, plus un.
- Regrouper : ancien, ou zéro, plus le montant.
- `items()` : clé et valeur.
- Tableau : une liste de fiches.
:::

:::references
- [python-tutoriel-fr] couvre : les dictionnaires et les techniques de boucles.
- [mit-6-0001] couvre : les dictionnaires et le comptage ; en anglais.
:::

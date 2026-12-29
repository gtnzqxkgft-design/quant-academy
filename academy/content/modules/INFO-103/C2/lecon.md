## Dix mille ordres, et des doublons {#S1}

:::presentation
Une liste n'est pas la seule façon de ranger des valeurs. Le **tuple** garde ensemble des valeurs qui ne doivent plus changer. L'**ensemble** refuse les doublons, et répond très vite à la question « est-ce dedans ? ». Ce chapitre apprend à choisir le bon.
:::

:::objectifs
- Renvoyer plusieurs valeurs, et les déballer.
- Choisir entre une liste et un tuple.
- Enlever, compter et repérer des doublons.
- Comparer deux collections sans écrire de boucle.
:::

Les actions, les ordres et les prix de ce chapitre sont inventés.

## Plusieurs valeurs d'un coup {#S2}

:::definition id=def-tuple titre="Tuple et déballage"
Un **tuple** est une suite de valeurs séparées par des virgules : `(5, 8, 2)`. On le lit comme une liste, avec `t[0]` et `len(t)`. **Déballer**, c'est donner un nom à chaque valeur : `bas, haut = (2, 9)`.
:::

:::python
```python
def bornes(p):
    return min(p), max(p)

bas, haut = bornes([4, 9, 2])
print(bas)
print(haut)
```
```sortie
2
9
```
:::

:::point id=P1 type=nombre reponse="7"
`haut, bas = (12, 5)`. Que vaut `haut - bas` ?
:::

## Ce qui ne change plus {#S3}

Un tuple ne se modifie pas : `t[0] = 9` provoque une erreur. `t + (9,)` fabrique un **nouveau** tuple et laisse `t` intact.

:::attention
`(5)` est le nombre 5. `(5,)` est un tuple d'un élément. C'est la virgule qui compte.
:::

:::point id=P2 type=nombre reponse="2"
`t = (1, 2)`, puis `u = t + (9,)`. Que vaut `len(t)` ?
:::

## Chaque valeur une seule fois {#S4}

:::definition id=def-ensemble titre="Ensemble"
Un **ensemble** contient des valeurs toutes différentes, sans ordre ni indice : `{3, 5}`. `set(l)` transforme une liste en ensemble, et jette les répétitions. `s.add(x)` ajoute une valeur. L'ensemble vide s'écrit `set()`.
:::

:::python
```python
l = [3, 5, 3, 3]
s = set(l)
print(len(l))
print(len(s))
print(sorted(s))
```
```sortie
4
2
[3, 5]
```
:::

:::point id=P3 type=nombre reponse="3"
Que vaut `len(set([2, 5, 2, 8, 2]))` ?
:::

## Comparer deux ensembles {#S5}

:::propriete id=prop-operations titre="Trois opérations"
- `a & b` : ce qui est dans `a` **et** dans `b`.
- `a | b` : ce qui est dans `a` **ou** dans `b`.
- `a - b` : ce qui est dans `a`, **sans** ce qui est dans `b`.

La réunion a `len(a) + len(b) - len(a & b)` éléments.
:::

`x in s` répond vrai ou faux, presque aussi vite pour un million de valeurs que pour dix.

:::point id=P4 type=nombre reponse="2"
`a = {1, 2, 3, 4}` et `b = {3, 4, 5}`. Que vaut `len(a & b)` ?
:::

## Comme un quant {#S6}

| Question | Rangement |
|---|---|
| L'ordre compte, et cela grandit | liste |
| Des valeurs qui vont ensemble, et ne changent plus | tuple |
| « Est-ce dedans ? », ou « sans doublon » | ensemble |

:::exemple titre="La question d'entretien"
« Comment trouver les noms communs à deux longues listes ? »

--- solution ---

1. **La réponse simple.** `set(a) & set(b)`.
2. **Pourquoi c'est rapide.** Une double boucle compare chaque nom à tous les autres. L'ensemble va presque droit au but.
3. **Ce que l'on perd.** L'ordre et les répétitions. Si l'ordre compte, je parcours `a` et je garde les noms présents dans l'ensemble de `b`.
:::

**Ton tour.** Prends deux listes de courses, celle d'hier et celle d'aujourd'hui. Écris à la main `hier - aujourdhui`, puis l'inverse.

## Récapitulatif {#S7}

:::resume
- Virgule : tuple. Il se lit, il ne change pas.
- `a, b = b, a` échange.
- `set(l)` jette les doublons, et l'ordre.
- `&` : et. `|` : ou. `-` : sans.
- Chercher souvent ? Un ensemble.
:::

:::references
- [python-tutoriel-fr] couvre : les tuples, les ensembles et le déballage.
- [mit-6-0001] couvre : les tuples et le choix d'un rangement ; en anglais.
:::

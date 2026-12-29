## La sauvegarde qui n'en était pas une {#S1}

:::presentation
Tu sais déjà créer une liste, lire un élément et la parcourir avec une boucle. Ce chapitre va plus loin : couper une liste, la transformer en une ligne, la copier vraiment, et utiliser les outils que Python fournit. Ce sont les gestes quotidiens de quelqu'un qui travaille sur des données.
:::

:::objectifs
- Prendre une tranche de liste, et prévoir sa longueur.
- Modifier une liste sur place, sans la perdre.
- Écrire une compréhension, avec ou sans filtre.
- Distinguer un alias d'une copie.
:::

Tous les cours et les prix de ce chapitre sont inventés.

## Couper un morceau {#S2}

:::definition id=def-tranche titre="Tranche"
`p[a:b]` est une nouvelle liste, qui contient les éléments d'indices `a` à `b - 1`. Elle a `b - a` éléments. Si l'on n'écrit rien à gauche, on part du début ; rien à droite, on va jusqu'au bout. Un indice négatif compte depuis la fin.
:::

:::python
```python
p = [100, 102, 99, 105, 107]
print(p[1:3])
print(p[:2])
print(p[-2:])
```
```sortie
[102, 99]
[100, 102]
[105, 107]
```
:::

:::point id=P1 type=nombre reponse="3"
`p = [4, 8, 15, 16, 23]`. Combien d'éléments contient `p[1:4]` ?
:::

## Changer sur place {#S3}

:::propriete id=prop-surplace titre="Modifier une liste"
- `p[i] = x` remplace un élément.
- `p.append(x)` ajoute à la fin.
- `p.pop()` enlève le dernier élément et le renvoie ; `p.pop(0)` fait de même avec le premier.
- `p.sort()` trie la liste.

`append` et `sort` modifient la liste et ne renvoient rien.
:::

:::attention
N'écris pas `p = p.append(x)` ni `p = p.sort()` : tu remplacerais ta liste par `None`.
:::

`sorted(p)`, au contraire, fabrique une nouvelle liste triée et laisse `p` intacte.

:::point id=P2 type=nombre reponse="20"
`p = [2, 4, 6]`, puis `p[0] = 10`. Que vaut `sum(p)` ?
:::

## Une boucle en une ligne {#S4}

:::definition id=def-comprehension titre="Compréhension de liste"
`[calcul for x in p if condition]` fabrique une nouvelle liste : pour chaque `x` de `p` qui vérifie la condition, on range le résultat du calcul. Le filtre `if` est facultatif.
:::

:::python
```python
r = [3, -1, 5, -2]
print([x * 10 for x in r])
print([x for x in r if x > 0])
```
```sortie
[30, -10, 50, -20]
[3, 5]
```
:::

:::point id=P3 type=nombre reponse="9"
Quel est le dernier élément de `[x * x for x in [1, 2, 3]]` ?
:::

## Une liste, deux noms {#S5}

:::propriete id=prop-alias titre="Alias et copie"
`b = a` donne un second nom à la même liste : tout changement fait par `b` se voit par `a`. Pour une vraie copie, on fabrique une nouvelle liste : `a[:]`, `a.copy()` ou `list(a)`.
:::

La même chose arrive avec une fonction : elle reçoit la liste elle-même. Si elle la modifie, la liste change aussi en dehors.

:::python
```python
a = [1, 2]
b = a[:]
b.append(3)
print(a, b)
```
```sortie
[1, 2] [1, 2, 3]
```
:::

:::point id=P4 type=nombre reponse="3"
`a = [5, 6]`, puis `b = a`, puis `b.append(7)`. Que vaut `len(a)` ?
:::

## Les outils tout prêts {#S6}

:::propriete id=prop-outils titre="Cinq outils"
- `sum(p)`, `max(p)`, `min(p)` : somme, plus grand, plus petit.
- `x in p` : vrai si la valeur `x` est dans la liste.
- `zip(p, q)` : avance dans deux listes en même temps.

La moyenne est `sum(p) / len(p)`, si la liste n'est pas vide.
:::

:::point id=P5 type=nombre reponse="5"
`p = [2, 4, 9]`. Que vaut `sum(p) / len(p)` ?
:::

## Comme un quant {#S7}

:::exemple titre="La moyenne mobile"
Calculer la moyenne de chaque groupe de `k` jours de suite.

--- solution ---

1. **Combien de groupes ?** Avec `n` jours, il y en a `n - k + 1`.
2. **Un groupe.** Celui qui commence à l'indice `i` est la tranche `p[i:i+k]`.
3. **Sa moyenne.** `sum(p[i:i+k]) / k`.
4. **Tous les groupes.** Une compréhension, avec `i` dans `range(n - k + 1)`.
5. **Vérifier.** Avec `k = 1`, on doit retrouver la liste de départ.
:::

**Ton tour.** Écris sur une feuille la liste de tes dépenses de la semaine. Quelle compréhension donnerait seulement celles de plus de 10 € ?

## Récapitulatif {#S8}

:::resume
- `p[a:b]` : `b - a` éléments, sans l'indice `b`.
- `append` et `sort` modifient la liste, et ne renvoient rien.
- Compréhension : calcul, parcours, filtre.
- `b = a` : un second nom, pas une copie.
- `a[:]` : une vraie copie.
:::

:::references
- [mit-6-0001] couvre : les listes, les alias et les copies ; en anglais.
- [python-tutoriel-fr] couvre : les méthodes de liste, les tranches et les compréhensions ; en français.
:::

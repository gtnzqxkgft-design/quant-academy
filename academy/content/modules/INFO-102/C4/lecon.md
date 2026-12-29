## Écrire une fois {#S1}

:::presentation
Une fonction donne un nom à un calcul. On l'écrit une fois, on la vérifie une fois, et on s'en sert partout. C'est l'outil qui permet de passer du petit exercice au vrai programme.
:::

:::objectifs
- Définir une fonction, et l'appeler.
- Renvoyer un résultat avec `return`.
- Utiliser plusieurs paramètres et des valeurs par défaut.
- Savoir quelles variables une fonction voit.
- Assembler plusieurs fonctions.
:::

Tous les prix de ce chapitre sont inventés.

## Un nom, une entrée, une sortie {#S2}

:::definition id=def-fonction titre="Fonction"
Une fonction est une suite de lignes rangée sous un nom. `def` la définit. Le nom suivi de parenthèses l'appelle. Les paramètres sont les noms de ses entrées. L'appel est remplacé par la valeur renvoyée.
:::

:::python
```python
def double(x):
    return 2 * x

print(double(4))
```
```sortie
8
```
:::

:::point id=P1 type=nombre reponse="13"
`triple(x)` renvoie `3 * x`. Combien vaut `triple(5) - 2` ?
:::

## Rendre, ou montrer {#S3}

:::propriete id=prop-return titre="Ce que fait return"
`return` renvoie une valeur **et** quitte la fonction aussitôt. Une fonction sans `return` renvoie `None`. `print`, lui, affiche seulement : le programme ne peut rien faire de ce qui est affiché.
:::

:::point id=P2 type=nombre reponse="100"
`plafond(x)` commence par `if x > 100:` et `return 100`. Sa dernière ligne est `return x`. Combien vaut `plafond(250)` ?
:::

## Plusieurs entrées {#S4}

:::propriete id=prop-ordre titre="L'ordre et les noms"
Sans nom, les valeurs remplissent les paramètres dans l'ordre. Avec les noms, comme dans `f(n=3, total=12)`, l'ordre ne compte plus. Une valeur par défaut, comme `taux=0.01`, sert quand on ne précise rien.
:::

:::attention
Les paramètres qui ont une valeur par défaut s'écrivent toujours **après** les autres.
:::

:::point id=P3 type=nombre reponse="5"
`partage(total, n)` renvoie `total / n`. Combien vaut `partage(n=4, total=20)` ?
:::

## Ce qui se passe dedans reste dedans {#S5}

:::definition id=def-locale titre="Variable locale"
Une variable créée dans une fonction, paramètres compris, est locale : elle n'existe que pendant l'appel. Si une variable du dehors porte le même nom, elle n'est pas modifiée.
:::

Une fonction peut **lire** une variable du dehors. Mais elle devient alors difficile à vérifier : son résultat dépend de quelque chose que l'on ne voit pas dans l'appel. Mieux vaut tout faire entrer par les paramètres.

:::point id=P4 type=nombre reponse="8"
Au dehors, `x = 8`. On appelle une fonction qui contient `x = 1`. Combien vaut `x` au dehors, après l'appel ?
:::

## Assembler {#S6}

:::propriete id=prop-composer titre="Du dedans vers le dehors"
Dans `f(g(x))`, `g(x)` est calculée d'abord. Son résultat devient l'entrée de `f`.
:::

:::python
```python
def total(prix):
    t = 0
    for p in prix:
        t = t + p
    return t

def moyenne(prix):
    return total(prix) / len(prix)

print(moyenne([4, 8]))
```
```sortie
6.0
```
:::

:::point id=P5 type=nombre reponse="10"
`plus(x)` renvoie `x + 4`, et `double(x)` renvoie `2 * x`. Combien vaut `double(plus(1))` ?
:::

## Comme un quant {#S7}

:::exemple titre="Le rapport du matin"
Chaque matin, on veut la hausse, la pire journée et la moyenne de dix actions. Comment découper ? (exemple fictif)

--- solution ---

1. **Une fonction par question.** `hausse(p)`, `pire(p)`, `moyenne(p)`. Chacune reçoit une liste de prix, et renvoie un nombre.
2. **Aucune n'affiche.** Elles renvoient, et rien d'autre.
3. **Une fonction pour assembler.** `rapport(p)` appelle les trois autres, et prépare le texte.
4. **Une seule boucle.** Pour chaque action, on affiche `rapport(p)`.
5. **Le gain.** Une erreur dans la pire journée ? Une seule fonction à corriger, pour dix actions.
:::

**Ton tour.** Reprends un programme que tu as déjà écrit. Trouve un calcul qui s'y répète, donne-lui un nom, et remplace chaque copie par un appel. Combien de lignes as-tu gagnées ?

## Récapitulatif {#S8}

:::resume
- `def` range, l'appel lance.
- `return` donne, `print` montre.
- `return` quitte la fonction.
- Les valeurs entrent dans l'ordre, ou par leur nom.
- Une variable du dedans disparaît à la fin de l'appel.
- `f(g(x))` : `g` d'abord.
:::

:::references
- [mit-6-0001] couvre : les fonctions et la décomposition d'un programme ; en anglais.
- [python-tutoriel-fr] couvre : la définition de fonctions et les valeurs par défaut, en français.
:::

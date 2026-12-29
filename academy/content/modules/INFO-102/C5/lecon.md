## Soixante lignes d'un coup {#S1}

:::presentation
Un programme long se construit comme une fusée : pièce par pièce, et chaque pièce est testée avant l'assemblage. Ce chapitre montre comment couper un problème, et comment laisser Python vérifier ton travail.
:::

:::objectifs
- Écrire des tests avec `assert`, sur des cas simples et des cas limites.
- Découper un calcul en fonctions courtes.
- Assembler des fonctions déjà testées.
- Comparer des nombres à virgule sans se tromper.
:::

Tous les exemples de prix et de taxes sont inventés.

## Écrire ce qui doit être vrai {#S2}

:::definition id=def-assert titre="assert"
`assert condition` vérifie qu'une condition est vraie. Si elle l'est, le programme continue sans rien afficher. Sinon, il s'arrête avec le message `AssertionError`. On peut ajouter une phrase après une virgule.
:::

:::python
```python
def tva(p):
    return p * 0.2

assert tva(100) == 20
assert tva(0) == 0, "zero"
print("tout va bien")
```
```sortie
tout va bien
```
:::

:::point id=P1 type=nombre reponse="49"
`def carre(x):` puis `return x * x`. Quel nombre faut-il à droite pour que ce test passe ? `assert carre(7) == …`
:::

## Choisir ses tests {#S3}

:::definition id=def-limite titre="Cas limite"
Un cas limite est une valeur placée exactement à l'endroit où la réponse change, ou au bord de ce qui est permis : la borne d'une condition, zéro, une liste vide, deux nombres égaux.
:::

:::attention
Des tests qui passent ne prouvent pas que le programme est juste partout. Ils montrent qu'il est juste sur les cas essayés.
:::

:::point id=P2 type=nombre reponse="100"
Une fonction donne 10 % de remise à partir de 100 €. Quel montant est le cas limite ?
:::

## Couper en morceaux {#S4}

:::propriete id=met-decouper titre="Découper un problème"
1. Dire en français ce que l'on veut. 2. Couper en petites tâches : souvent, une par verbe. 3. Écrire une fonction par tâche, et la tester. 4. Assembler.
:::

Une bonne fonction fait une seule chose. On peut dire laquelle sans utiliser le mot « et ». Elle renvoie son résultat, au lieu de l'afficher : c'est ce qui permet de la tester.

:::point id=P3 type=nombre reponse="3"
« Calculer les variations de cinq prix, chercher la plus grande, puis l'afficher. » Combien de tâches vois-tu ?
:::

## Assembler {#S5}

:::python
```python
def gain(a, v):
    return v - a

def impot(g):
    if g > 0:
        return g * 0.3
    return 0

def net(a, v):
    g = gain(a, v)
    return g - impot(g)

assert gain(10, 15) == 5
assert impot(-5) == 0
print(net(100, 200))
```
```sortie
70.0
```
:::

:::point id=P4 type=nombre reponse="3"
`gain(a, v)` renvoie `v - a`. `net(a, v)` renvoie `gain(a, v) - 2`. Combien vaut `net(10, 15)` ?
:::

## Presque égal {#S6}

:::propriete id=met-proche titre="Comparer des nombres à virgule"
On ne teste jamais l'égalité de deux nombres à virgule issus de calculs. On teste que leur distance est petite : `abs(a - b) < 0.001`.
:::

La plupart des nombres à virgule ne s'écrivent pas exactement en base deux. L'ordinateur en garde une version très proche. En une addition, l'erreur est minuscule, mais elle suffit à rendre `==` faux.

:::point id=P5 type=nombre reponse="0.3" tolerance="0.0001"
Combien vaut `abs(4.7 - 5)` ?
:::

## Comme un quant {#S7}

:::exemple titre="La question d'entretien"
« Écris une fonction qui donne la perte maximale d'une série de prix. Comment la testes-tu ? »

--- solution ---

1. **Le morceau.** `recul(h, x)` renvoie `(h - x) / h`.
2. **L'assemblage.** On parcourt les prix, en gardant le plus haut sommet et le pire recul.
3. **Un cas simple.** Prix 100 puis 50 : la réponse est 0,5.
4. **Les cas limites.** Des prix qui ne font que monter donnent 0. Un seul prix donne 0 aussi.
5. **Le piège.** Prix 100, 50, 80 : la pire chute n'est pas la dernière.
:::

**Ton tour.** Choisis un calcul que tu fais souvent : une moyenne de notes, un prix après remise. Écris d'abord trois tests, dont un cas limite. Écris la fonction ensuite.

## Récapitulatif {#S8}

:::resume
- `assert` : silence si c'est vrai, arrêt si c'est faux.
- Tester un cas simple, puis la limite et son voisin.
- Une fonction fait une seule chose, et renvoie son résultat.
- Assembler seulement des morceaux déjà testés.
- Nombres à virgule : `abs(a - b)` plus petit qu'une tolérance.
:::

:::references
- [mit-6-0001] couvre : le découpage en fonctions, les tests et le débogage ; en anglais.
- [python-tutoriel-fr] couvre : les fonctions, et les limites des nombres à virgule ; en français.
:::

## Un million de milliards de chemins {#S1}

:::presentation
Une récursion lente refait souvent les mêmes calculs. En gardant les réponses, un problème impossible devient immédiat. La même idée sert à valoriser une option, à rendre la monnaie et à préparer un entretien. Tu verras aussi comment explorer un réseau sans tourner en rond.
:::

:::objectifs
- Repérer des calculs refaits, et garder leurs réponses.
- Remplir une table dans le bon ordre.
- Parcourir un graphe en largeur.
- Valoriser une option sur un treillis.
:::

## Se souvenir {#S2}

:::definition id=def-memo titre="Mémorisation"
On range chaque réponse dans un dictionnaire. Avant de calculer, on regarde si la réponse y est déjà. Le nombre de calculs devient le nombre de questions **différentes**.
:::

:::attention
Un carnet garde une réponse périmée si la vraie réponse change avec le temps.
:::

:::point id=P1 type=nombre reponse="21"
`f(n)` dépend de `f(n - 1)` et `f(n - 2)`. Avec un carnet vide au départ, combien de valeurs sont calculées pour `f(20)`, de `f(0)` à `f(20)` ?
:::

## Remplir une table {#S3}

:::definition id=def-table titre="Programmation dynamique"
On décrit ce que contient une case, on écrit comment elle dépend de cases plus petites, puis on remplit la table dans un ordre où tout ce qu'on lit est déjà prêt.
:::

:::python
```python
t = [0]
for s in range(1, 7):
    x = []
    for v in (1, 3, 4):
        if v <= s:
            x.append(t[s - v] + 1)
    t.append(min(x))
print(t)
```
:::

:::point id=P2 type=nombre reponse="8"
On monte un escalier par pas de 1 ou 2 marches. Combien de façons d'atteindre la marche 5 ?
:::

## Parcourir un graphe {#S4}

:::definition id=def-largeur titre="Parcours en largeur"
On part d'un point, placé dans une **file**. On sort le premier, et on ajoute ses voisins jamais vus. On avance par cercles : distance 1, puis 2… Le premier passage donne le plus petit nombre de liens.
:::

:::point id=P3 type=nombre reponse="2"
A est relié à B et à C. B est relié à D. Combien de liens, au minimum, entre A et D ?
:::

## Du graphe à la finance {#S5}

:::definition id=def-treillis titre="Treillis de prix"
Monter puis descendre mène au même prix que descendre puis monter : les chemins se rejoignent. Après $n$ pas, il n'y a que $n + 1$ prix. On écrit les gains à l'échéance, puis on remonte : chaque case est la moyenne des deux cases suivantes, si les deux mouvements ont la même chance et si le taux est nul.
:::

:::point id=P4 type=nombre reponse="10"
Un treillis de 3 pas a 1 case aujourd'hui, puis 2, 3 et 4. Combien de cases en tout ?
:::

## Comme un quant {#S6}

:::exemple titre="Un call sur deux pas"
L'action vaut 100 €, gagne ou perd 10 € à chaque pas. Le call a un prix d'exercice de 100 €. (Taux nul, données fictives.)

--- solution ---

Gains à la fin : 0, 0 et 20 €. Étage précédent : 0 et 10 €. Aujourd'hui : 5 €. Six cases, au lieu de quatre chemins : l'écart devient immense quand le nombre de pas augmente.
:::

:::methode titre="Une récursion trop lente ?"
1. Combien de questions différentes ?
2. Les mêmes reviennent-elles ?
3. Garde les réponses dans un dictionnaire.
4. Si les appels sont trop profonds, remplis une table.
5. Vérifie sur un petit cas, avec l'ancienne version.
:::

**Ton tour.** Compare la récursion du chapitre 3 et le treillis pour 5, 10, 15 et 20 pas. Lequel ralentit ?

## Récapitulatif {#S7}

:::resume
- Garder une réponse évite de la recalculer.
- Une case dépend de cases plus petites, déjà prêtes.
- Glouton : rapide, mais pas toujours juste.
- Parcours en largeur : une file et des points déjà vus.
- Treillis : quelques milliers de cases au lieu de $2^n$ chemins.
:::

:::references
- [python-tutoriel-fr] couvre : les dictionnaires.
- [mit-6-006] couvre : la programmation dynamique et les parcours de graphes ; en anglais.
:::

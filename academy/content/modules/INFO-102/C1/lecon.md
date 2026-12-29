## Des grains sur un échiquier {#S1}

:::presentation
Tu sais déjà répéter un calcul pour chaque prix d'une liste. Ce chapitre te rend maître de la boucle : choisir les valeurs, accumuler, garder un record, compter, croiser deux boucles, et t'arrêter quand tu as trouvé.
:::

:::objectifs
- Choisir les valeurs d'une boucle avec un départ, une fin et un pas.
- Construire une somme, un produit, un record ou un compteur.
- Prévoir le résultat de deux boucles imbriquées.
- Quitter une boucle avec `break`, ou sauter un tour avec `continue`.
:::

## Choisir ses valeurs {#S2}

:::definition id=def-range titre="Départ, fin, pas"
`range(a, b, p)` fournit les nombres `a`, `a + p`, `a + 2p`, et ainsi de suite, tant qu'on n'a pas atteint `b`. La fin `b` n'est **jamais** fournie. Sans troisième nombre, le pas vaut 1. Avec un seul nombre, le départ vaut 0. Un pas négatif fait descendre.
:::

:::python
```python
for i in range(10, 0, -4):
    print(i)
```
```sortie
10
6
2
```
:::

:::point id=P1 type=nombre reponse="6"
Combien de valeurs fournit `range(3, 9)` ?
:::

## Accumuler {#S3}

:::definition id=def-accumulateur titre="Accumulateur"
Un **accumulateur** est une variable préparée avant la boucle, et mise à jour à chaque tour à partir de son ancienne valeur. Une somme part de 0. Un produit part de 1.
:::

:::python
```python
g = 1
for case in range(63):
    g = g * 2
print(g)
```
```sortie
9223372036854775808
```
:::

La 64e case demande 63 doublements : la première case a déjà son grain.

:::point id=P2 type=nombre reponse="24"
Un produit `p` part de 1. À chaque tour de `for i in range(1, 5):`, il est multiplié par `i`. Que vaut `p` à la fin ?
:::

## Garder un record {#S4}

:::methode titre="Chercher le plus grand"
1. Prépare le record avec le premier élément : `m = v[0]`.
2. Parcours la liste.
3. Si l'élément dépasse `m`, il devient le nouveau `m`.
4. Affiche `m` après la boucle.
:::

:::point id=P3 type=nombre reponse="2"
`m` part de 4. On lit ensuite 9, 2 et 12, et `m` garde le plus grand. Combien de fois `m` change-t-il ?
:::

## Compter seulement certains {#S5}

:::methode titre="Compter ceux qui conviennent"
1. Prépare un compteur à 0.
2. Place un `if` dans la boucle.
3. Ajoute 1 au compteur, **décalé sous le `if`**.
:::

:::attention
Une ligne alignée avec le `if`, et non décalée sous lui, est exécutée à chaque tour. Python ne dit rien : le résultat est seulement faux.
:::

:::point id=P4 type=nombre reponse="2"
Dans la liste `[5, 8, 9]`, combien de nombres passent le test `x > 5` ?
:::

## Une boucle dans une boucle {#S6}

:::propriete id=prop-imbriquees titre="Boucles imbriquées"
Si la boucle du dehors fait $m$ tours, et si celle du dedans en fait $n$ à chaque fois, la ligne la plus décalée est exécutée $m \times n$ fois.
:::

:::python
```python
for i in range(1, 4):
    for j in range(1, 3):
        print(i, 'x', j, '=', i * j)
```
```sortie
1 x 1 = 1
1 x 2 = 2
2 x 1 = 2
2 x 2 = 4
3 x 1 = 3
3 x 2 = 6
```
:::

:::point id=P5 type=nombre reponse="12"
Une boucle de 3 tours contient une boucle de 4 tours. Combien de fois la ligne du milieu est-elle exécutée ?
:::

## S'arrêter à temps {#S7}

:::definition id=def-break titre="break et continue"
`break` quitte immédiatement la boucle qui l'entoure de plus près. `continue` abandonne la fin du tour et passe au suivant. Dans les deux cas, le programme ne s'arrête pas.
:::

:::point id=P6 type=nombre reponse="4"
Dans `for i in range(10):`, la première ligne est `if i == 4: break`, la seconde affiche `i`. Combien de nombres sont affichés ?
:::

## Comme un quant {#S8}

:::exemple titre="Le premier jour de perte"
Exemple fictif. Une liste contient les gains de cinq jours. On veut le numéro du premier jour de perte.

--- solution ---

1. On parcourt les **places**, car on veut un numéro : `for j in range(len(g)):`.
2. Le test porte sur la valeur : `if g[j] < 0:`.
3. On a trouvé : `break`.
4. Après la boucle, `j` contient le numéro cherché. S'il n'y a aucune perte, `j` contient le dernier numéro : il faut le vérifier.
:::

**Ton tour.** Dans le programme du riz, compte les grains de **tout** l'échiquier, pas seulement ceux de la dernière case. Il faut un second accumulateur. Compare le total avec la dernière case : que remarques-tu ?

## Récapitulatif {#S9}

:::resume
- `range(a, b, p)` : départ, fin jamais atteinte, pas.
- Somme : part de 0. Produit : part de 1.
- Record : part du premier élément.
- Compteur : décalé sous le `if`.
- Deux boucles : on multiplie les tours.
- `break` quitte la boucle, `continue` quitte le tour.
:::

:::references
- [mit-6-0001] couvre : les boucles et les itérations ; en anglais.
- [python-tutoriel-fr] couvre : `for`, `range`, `break` et `continue`, en français.
:::

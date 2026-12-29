## Des dossiers dans des dossiers {#S1}

:::presentation
Certains problèmes contiennent des copies d'eux-mêmes, en plus petit : un dossier contient des dossiers, un arbre a des branches qui ont des branches. Une fonction qui s'appelle elle-même les résout en quelques lignes, à condition de savoir s'arrêter.
:::

:::objectifs
- Écrire une fonction récursive avec son cas de base.
- Suivre les appels ouverts et les réponses qui remontent.
- Couper un problème en deux, puis assembler.
- Reconnaître quand une boucle suffit.
:::

## S'appeler, puis s'arrêter {#S2}

:::definition id=def-recursion titre="Fonction récursive"
Une fonction récursive s'appelle elle-même. Elle a un **cas de base**, où elle répond sans s'appeler, et chaque appel porte sur un problème **plus petit**, qui finit par atteindre ce cas.
:::

:::point id=P1 type=nombre reponse="6"
`f(0)` rend 0, et `f(n)` rend `n + f(n - 1)`. Que rend `f(3)` ?
:::

## Suivre les appels {#S3}

:::definition id=def-pile titre="Pile d'appels"
Un appel qui en lance un autre reste **ouvert** et attend. Les appels s'empilent, et le dernier ouvert est le premier à finir. Python en accepte environ mille en même temps, puis lève `RecursionError`.
:::

:::point id=P2 type=nombre reponse="5"
`f(4)` s'appelle jusqu'à `f(0)`. Combien d'appels sont ouverts en même temps, au plus profond ?
:::

## Diviser pour régner {#S4}

:::definition id=def-diviser titre="Diviser pour régner"
On coupe le problème en morceaux, on résout chaque morceau de la même façon, puis on assemble. Une seule moitié gardée : $\log n$. Deux moitiés et un assemblage qui relit tout : $n \log n$.
:::

:::python
```python
def puis(a, n):
    if n == 0:
        return 1
    p = puis(a, n // 2)
    if n % 2 == 0:
        return p * p
    return a * p * p

print(puis(2, 10))
```
:::

:::point id=P3 type=nombre reponse="4"
On calcule $2^{16}$ en élevant au carré, encore et encore, à partir de 2. Combien de multiplications ?
:::

## Boucle ou récursion ? {#S5}

:::definition id=def-choix titre="Choisir la forme"
Une suite d'étapes en ligne droite : une boucle. Un problème qui se divise en branches : la récursion. Si chaque appel en lance deux sur presque la même taille, le nombre d'appels **double** à chaque étage.
:::

:::attention
Une réponse calculée mais jamais rendue avec `return` est perdue.
:::

:::point id=P4 type=nombre reponse="32"
Chaque appel en lance deux. Le premier appel est l'étage 0. Combien d'appels à l'étage 5 ?
:::

## Comme un quant {#S6}

:::exemple titre="Un arbre de prix"
Une action vaut 100 €. À chaque pas, elle gagne ou perd 10 €, une fois sur deux. Que vaut, dans deux pas, le droit de l'acheter 100 € ? (Taux nul, données fictives.)

--- solution ---

Quatre chemins : 120, 100, 100, 80. Les gains sont 20, 0, 0 et 0. La moyenne vaut 5 €. La fonction récursive fait ce calcul en remontant de l'échéance vers aujourd'hui.
:::

:::methode titre="Écrire une fonction récursive"
1. Quel est le plus petit cas, et sa réponse ?
2. Quel est le problème plus petit ?
3. Si sa réponse est juste, que reste-t-il à faire ?
4. Se rapproche-t-on du cas de base à chaque appel ?
5. Le même calcul est-il refait plusieurs fois ?
:::

**Ton tour.** Écris une fonction récursive qui affiche les lignes d'un sapin, de la pointe à la base.

## Récapitulatif {#S7}

:::resume
- Cas de base, problème plus petit, assemblage.
- Le dernier appel ouvert finit le premier.
- Diviser pour régner : couper, résoudre, assembler.
- Deux appels par appel : le travail double à chaque étage.
- Ligne droite : boucle. Arbre : récursion.
:::

:::references
- [python-tutoriel-fr] couvre : la définition des fonctions.
- [mit-6-100l] couvre : la récursivité ; en anglais.
:::

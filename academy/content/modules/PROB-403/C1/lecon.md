## Trois heures de plus {#S1}

:::presentation
Une simulation donne toujours un nombre. Reste à savoir ce qu'il vaut, combien de temps il a coûté, et s'il ne se trompe pas toujours dans le même sens.
:::

:::objectifs
- Choisir le nombre de tirages pour une précision donnée.
- Comparer deux méthodes par variance × temps.
- Séparer le biais et le hasard.
- Repérer une fourchette trompeuse.
:::

## Viser une précision {#S2}

:::propriete id=prop-erreur titre="Erreur standard"
Avec $n$ tirages indépendants d'écart-type $\sigma$, la moyenne a une erreur standard :

$$\frac{\sigma}{\sqrt{n}}$$
:::

:::demonstration de=prop-erreur
Les variances de tirages indépendants s'additionnent : la somme a pour variance $n \sigma^2$. La moyenne divise la somme par $n$, donc sa variance par $n^2$ : il reste $\sigma^2 / n$. On prend la racine.
:::

:::propriete id=met-essai titre="Du petit essai au grand calcul"
1. Lancer un petit essai et mesurer l'écart-type $s$ des résultats.
2. Pour une erreur standard visée $e$, prendre $n = (s / e)^2$ tirages.
3. Lancer le grand calcul avec une nouvelle graine.
:::

:::point id=P1 type=nombre reponse="5000"
Un essai de 200 tirages donne une erreur de 0,5 €. Combien de tirages faut-il pour 0,1 € ?
:::

## Variance fois temps {#S3}

:::definition id=def-efficacite titre="Efficacité"
Pour une précision donnée, le temps de calcul est proportionnel à la variance d'un tirage, multipliée par le temps d'un tirage. La méthode la plus efficace a le plus petit produit.
:::

:::attention
Diviser l'erreur par 2, c'est diviser la variance par 4.
:::

:::point id=P2 type=nombre reponse="3"
Méthode 1 : variance 60, 2 µs par tirage. Méthode 2 : variance 10, 4 µs. Combien de fois la seconde est-elle plus efficace ?
:::

## Deux erreurs différentes {#S4}

:::definition id=def-biais titre="Biais"
L'écart entre ce que la simulation donne en moyenne et la vraie valeur. Il ne dépend pas du nombre de tirages.
:::

:::propriete id=prop-totale titre="Erreur totale"
$$\text{erreur totale} = \sqrt{\text{biais}^2 + \text{erreur standard}^2}$$
:::

:::demonstration de=prop-totale
L'écart à la vraie valeur est la somme du biais, fixe, et d'un écart au hasard de moyenne nulle. Au carré et en moyenne, le double produit disparaît : il reste le carré du biais plus la variance.
:::

:::point id=P3 type=nombre reponse="1"
Biais : 0,8 €. Erreur standard : 0,6 €. Erreur totale, en € ?
:::

## Quand la fourchette ment {#S5}

:::propriete id=prop-trois titre="La règle des trois"
Aucun cas observé en $n$ tirages : à 95 %, la probabilité est inférieure à environ $\dfrac{3}{n}$.
:::

:::demonstration de=prop-trois
Avec une probabilité $p$, ne rien voir en $n$ tirages arrive avec probabilité $(1-p)^n \approx e^{-np}$. Cela vaut 5 % quand $np = \ln(20) \approx 3$.
:::

:::attention
Quand un gain énorme et rare compte beaucoup, l'erreur standard calculée avant de l'avoir vu est trop petite.
:::

:::point id=P4 type=nombre reponse="0.002" forme=probabilite
1 500 tirages, aucun cas observé. Limite à 95 % sur la probabilité, avec la règle des trois ?
:::

## Comme un quant {#S6}

La variance aussi peut se suivre sans rien stocker :

```python
def suivre(y):
    n, m, q = 0, 0, 0
    for a in y:
        n += 1
        d = a - m
        m += d / n
        q += d * (a - m)
    return m, q / (n - 1)

m, v = suivre([2, 4, 6, 8])
print(m, round(v, 2))
```

:::exemple titre="Un prix livrable"
Un essai donne un écart-type de 20 €. On veut une fourchette à 95 % de ± 0,10 €, soit deux erreurs standard. Un million de tirages prend 4 s. Combien de temps ?

--- solution ---

Erreur standard visée : 0,05 €. $n = (20 / 0{,}05)^2 = 160\,000$ tirages, soit 0,64 s.
:::

## Récapitulatif {#S7}

:::resume
- Erreur ÷ 10 : tirages × 100.
- Un petit essai prévoit le coût du grand calcul.
- Comparer variance × temps.
- Le biais ne diminue pas avec les tirages.
- Aucun cas vu : probabilité sous $3 / n$, pas nulle.
:::

:::references
- [oxford-giles-monte-carlo] couvre : erreur standard et intervalle de confiance d'une estimation ; diapositives non ouvertes.
- [hull-options] couvre : simulation de Monte-Carlo en finance ; ouvrage non vérifié en ligne.
- [python-tutoriel-fr] couvre : les boucles et les fonctions des programmes.
:::

## Style ou talent ? {#S1}

:::presentation
Un gérant peut battre son indice pendant des années avec une simple habitude d'achat. L'attribution factorielle retire ces habitudes une à une. Ce qui reste, s'il reste quelque chose, mérite des frais de gestion.
:::

:::objectifs
- Lire l'exposition d'un fonds à un facteur.
- Découper un rendement entre facteurs et alpha.
- Juger un alpha avec son erreur type.
- Repérer un facteur oublié ou mal choisi.
:::

## Des habitudes d'achat {#S2}

:::definition id=def-facteur titre="Facteur"
C'est le rendement d'un portefeuille qui achète un type de titres et en vend un autre. Les plus connus :

- **marché** : les actions, moins le taux sans risque ;
- **taille** : les petites sociétés, moins les grandes ;
- **valeur** : les sociétés bon marché, moins les chères ;
- **tendance** : celles qui ont monté, moins celles qui ont baissé.

L'**exposition** dit de combien le fonds bouge quand le facteur gagne 1 %.
:::

:::point id=P1 type=nombre reponse="3"
Exposition de 0,6 à un facteur qui rapporte 5 %. Contribution au fonds, en points ?
:::

## Découper un rendement {#S3}

:::definition id=def-modele titre="Modèle factoriel"
$$R - R_f = \alpha + \beta_1 F_1 + \beta_2 F_2 + \cdots + \varepsilon$$

Les expositions $\beta$ et l'alpha s'estiment par régression sur des rendements passés. $\varepsilon$ est ce qui bouge sans explication, et vaut zéro en moyenne.
:::

:::point id=P2 type=nombre reponse="1"
Gain au-dessus du taux : 9 points. Le marché en explique 6, la taille 2. Alpha, en points ?
:::

## Un alpha solide ? {#S4}

:::definition id=def-t titre="Statistique t d'un alpha"
$$t = \frac{\text{alpha estimé}}{\text{erreur type}}$$

Un $t$ proche de 2 ou plus rend le hasard peu probable, **pour un fonds choisi d'avance**. L'erreur type baisse comme la racine de la durée.
:::

:::attention
Si l'on regarde mille fonds et que l'on garde les meilleurs, un seuil de 2 ne suffit plus. C'est le problème des tests multiples.
:::

:::point id=P3 type=nombre reponse="3"
Alpha : 1,8 %. Erreur type : 0,6 %. Statistique t ?
:::

## Ce que la régression cache {#S5}

:::propriete id=prop-oubli titre="Un facteur oublié"
Si le fonds a une exposition $b$ à un facteur absent de la liste, et si ce facteur n'est pas corrélé aux autres, l'alpha estimé contient en plus $b$ fois le rendement moyen de ce facteur.
:::

:::demonstration de=prop-oubli
Le vrai modèle est $y = \alpha + \beta F + b G + \varepsilon$. On écrit $G = \bar{G} + (G - \bar{G})$. Alors $y = (\alpha + b \bar{G}) + \beta F + [b (G - \bar{G}) + \varepsilon]$. Le crochet a une moyenne nulle et n'est pas corrélé à $F$ : la régression sur $F$ seul trouve $\beta$, et la constante $\alpha + b \bar{G}$.
:::

:::point id=P4 type=nombre reponse="80" unite=%
Variance du fonds : 50. Variance inexpliquée : 10. Part expliquée par les facteurs, en % ?
:::

## Comme en entretien {#S6}

Un fonds sans aucun talent, exposé au marché et à la taille. On oublie d'abord la taille, puis on l'ajoute :

```python
import numpy as np
g = np.random.default_rng(3)
n = 240
m = g.normal(0.5, 4, n)
s = g.normal(0.4, 2, n)
e = g.normal(0, 1, n)
r = m + 0.8 * s + e
un = np.ones(n)
for X in [[un, m], [un, m, s]]:
    A = np.column_stack(X)
    c = np.linalg.lstsq(A, r)[0]
    print([round(float(x), 2)
           for x in c])
```

Le premier nombre de chaque ligne est l'alpha mensuel. Il paraît beau sans la taille, et fond quand on l'ajoute. Le fonds n'a pas changé : seule la liste a changé.

:::exemple titre="Répondre à un client"
« Mon fonds bat le marché de 3 points par an depuis dix ans. Le gérant est-il bon ? » Expositions : marché 1, valeur 0,7. La valeur a rapporté 3 % par an. Erreur type de l'alpha : 0,8 %.

--- solution ---

La valeur explique $0{,}7 \times 3 = 2{,}1$ points. Alpha : 0,9 point, donc $t \approx 1{,}1$. Sur les 3 points, plus des deux tiers viennent d'un style, et le reste n'est pas prouvé. On peut comparer ses frais à ceux d'un fonds indiciel de sociétés bon marché.
:::

## Récapitulatif {#S7}

:::resume
- Contribution : exposition × rendement du facteur.
- Alpha : ce que la liste de facteurs n'explique pas.
- t : l'alpha compté en erreurs types.
- Un facteur oublié se déguise en talent.
- Une exposition moyenne peut cacher de grands écarts.
:::

:::references
- [bkm-investments] couvre : les modèles à plusieurs facteurs ; en anglais, ouvrage non ouvert.
- [cfa-programme] couvre : l'attribution par facteurs ; en anglais.
- [numpy-debutants] couvre : les tableaux et l'algèbre linéaire du programme ; en anglais.
:::

## Cinquante actions, un nombre {#S1}

:::presentation
Au lieu de choisir des facteurs, on peut demander aux rendements eux-mêmes ce qui les fait bouger ensemble. L'analyse en composantes principales répond, sans donner de nom ni de raison. Il faut donc savoir la lire, et s'en méfier.
:::

:::objectifs
- Calculer la part de variance d'une composante.
- Lire des poids, sans se laisser tromper par un signe ou un nom.
- Séparer les composantes utiles du bruit.
- Vérifier qu'une composante est stable.
:::

## Trouver les grands axes {#S2}

:::definition id=def-acp titre="Composantes principales"
On ramène chaque série de rendements à une variance de 1, puis on calcule la matrice de corrélation $C$.

- Ses **vecteurs propres** donnent les poids des composantes.
- Ses **valeurs propres** donnent leurs variances.
- Les composantes n'ont aucune corrélation entre elles.
:::

:::propriete id=prop-max titre="La première composante"
Parmi tous les poids $v$ de longueur 1, le vecteur propre de la plus grande valeur propre est celui qui donne la plus grande variance $v^{T} C v$.
:::

:::demonstration de=prop-max
On maximise $v^{T} C v$ sous la contrainte $v^{T} v = 1$. Lagrange : $2 C v - 2 \lambda v = 0$, donc $C v = \lambda v$. Le maximum est atteint en un vecteur propre, et la variance y vaut $v^{T} C v = \lambda v^{T} v = \lambda$. On prend donc la plus grande valeur propre.
:::

:::point id=P1 type=nombre reponse="60" unite=%
Valeurs propres : 6, 3 et 1. Part de la première, en % ?
:::

## Lire une composante {#S3}

:::methode titre="Trois réflexes de lecture"
1. Le signe global ne compte pas : on peut tout retourner.
2. Tous les poids de même signe : un mouvement commun. Des signes mélangés : un groupe contre un autre.
3. Un nom est une hypothèse. On la teste avec une série connue, comme l'indice ou les taux.
:::

:::point id=P2 type=nombre reponse="11"
Poids : 0,8 et 0,6. Rendements du jour : 10 et 5. Valeur de la composante ?
:::

## Signal ou bruit ? {#S4}

:::propriete id=prop-bruit titre="Seuil du bruit"
Pour $n$ séries indépendantes de variance 1, observées sur $T$ dates, avec $n$ et $T$ grands, les valeurs propres de la matrice de corrélation ne dépassent guère

$$\left(1 + \sqrt{\frac{n}{T}}\right)^2$$
:::

Ce résultat vient des travaux de Marchenko et Pastur (1967). C'est un repère, pas un juge : une petite composante bien réelle peut se cacher dessous.

:::point id=P3 type=nombre reponse="1,44"
4 séries, 100 dates. Seuil du bruit ?
:::

## Ce que l'ACP ne dit pas {#S5}

:::definition id=def-ressemblance titre="Ressemblance de deux composantes"
Pour deux vecteurs de poids $u$ et $v$ : la valeur absolue de leur produit scalaire, divisée par leurs longueurs. 1 : même direction. 0 : rien de commun.
:::

:::attention
L'ACP regarde des mouvements, pas des gains. Une grande composante peut ne rien rapporter, et une petite avoir une vraie prime.
:::

:::point id=P4 type=nombre reponse="0,8"
Composantes de longueur 1 : (0,8 ; 0,6) avant, (1 ; 0) après. Produit scalaire ?
:::

## Comme en entretien {#S6}

Quarante actions, avec un marché et deux secteurs qui s'opposent :

```python
import numpy as np
g = np.random.default_rng(6)
T, N = 500, 40
m = g.normal(0, 1, (T, 1))
s = g.normal(0, 1, (T, 1))
b = np.repeat([0.5, -0.5], 20)
u = g.normal(0, 1, (T, N))
r = 0.7 * m + s * b + u
c = np.corrcoef(r.T)
v = np.linalg.eigvalsh(c)[::-1]
h = (1 + (N / T) ** 0.5) ** 2
print('seuil', round(h, 2))
print([round(float(x), 2)
       for x in v[:5]])
```

Deux valeurs dépassent nettement le seuil : l'ACP a retrouvé le marché et l'opposition des secteurs, sans qu'on lui en parle. Les suivantes sont du bruit.

:::exemple titre="« Combien de composantes gardes-tu ? »"
100 actions, 400 jours. Valeurs propres : 31 ; 5,2 ; 2,9 ; 2,1 ; 1,8…

--- solution ---

Seuil : $(1 + \sqrt{0{,}25})^2 = 2{,}25$. Trois valeurs dépassent, soit $(31 + 5{,}2 + 2{,}9) \div 100 \approx 39$ % de la variance. Je vérifierais ensuite que ces trois composantes se retrouvent sur les 400 jours précédents avant de m'en servir.
:::

## Récapitulatif {#S7}

:::resume
- Valeur propre : importance. Vecteur propre : recette.
- Première composante : souvent le marché.
- Le signe est arbitraire, le nom est une hypothèse.
- Le hasard aussi donne des composantes : compare au seuil.
- Stable d'une période à l'autre, ou inutile.
:::

:::references
- [mit-18-06] couvre : les valeurs propres et la décomposition en valeurs singulières ; en anglais.
- [mit-18-s096] couvre : les facteurs statistiques et l'analyse en composantes principales ; en anglais, cours avancé.
- [numpy-debutants] couvre : les tableaux du programme ; en anglais.
:::

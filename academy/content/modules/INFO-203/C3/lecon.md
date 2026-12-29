## Cent jours à pile ou face {#S1}

:::presentation
Au chapitre précédent, un scénario tenait en un seul nombre. Un vrai prix suit un chemin, et certains contrats dépendent de tout ce chemin. Ce chapitre construit des marches aléatoires, puis des prix qui restent positifs, et vérifie le tout avec une formule exacte.
:::

:::objectifs
- Simuler des milliers de marches aléatoires sans boucle.
- Passer des rendements logarithmiques à un chemin de prix.
- Adapter la moyenne et la volatilité à la longueur du pas.
- Contrôler une moyenne simulée avec une formule exacte.
:::

Les prix, les volatilités et les contrats de ce chapitre sont inventés.

## Des milliers de marches {#S2}

:::definition id=def-marche titre="Marche aléatoire"
On part de $a$ et on ajoute des pas $x_1, x_2, \dots$ tirés au hasard. La position après $n$ pas est $a + x_1 + \dots + x_n$.

En Python : `a + np.cumsum(x)`. Pour un tableau avec un scénario par ligne : `np.cumsum(x, axis=1)`.
:::

Avec des pas indépendants d'écart-type $s$, la position après $n$ pas a un écart-type de $s\sqrt{n}$ : les variances s'ajoutent, et l'écart-type est la racine de leur somme.

:::point id=P1 type=nombre reponse="2"
Quelle est la dernière case de `np.cumsum([1, 1, -1, 1])` ?
:::

## Des rendements aux prix {#S3}

:::definition id=def-lognormal titre="Prix log-normal"
Le **rendement logarithmique** entre deux prix $a$ et $b$ est $\ln(b \div a)$. Les rendements logarithmiques de plusieurs jours s'additionnent.

Quand ils suivent une loi normale, le prix $S_t = S_0\,e^{r_1 + \dots + r_t}$ suit une loi **log-normale**. Il reste positif.
:::

:::python
```python
import numpy as np
r = np.array([0.1, -0.1, 0.2])
p = 100 * np.exp(r.cumsum())
print(p.round(1))
```
```sortie
[110.5 100.  122.1]
```
:::

:::point id=P2 type=nombre reponse="80"
Un prix part de 80 €. Ses rendements logarithmiques sont 0,2 puis −0,2. Où finit-il, en € ?
:::

## Le temps et la volatilité {#S4}

:::propriete id=prop-pas titre="Un pas de temps"
Sur un pas de durée $d$ (en années), un rendement logarithmique de moyenne annuelle $a$ et de volatilité annuelle $\sigma$ s'écrit :

$$r = a\,d + \sigma\sqrt{d}\;z$$

où $z$ est un tirage normal de moyenne 0 et d'écart-type 1.
:::

:::propriete id=prop-correction titre="La correction"
Si $z$ suit une loi normale centrée réduite, la moyenne de $e^{\sigma z}$ vaut $e^{\sigma^2 \div 2}$. Pour que le prix moyen grandisse au rythme $m$, on prend donc $a = m - \sigma^2 \div 2$.
:::

:::demonstration de=prop-correction
La densité de $z$ est proportionnelle à $e^{-z^2 \div 2}$. La moyenne de $e^{\sigma z}$ fait apparaître l'exposant $\sigma z - z^2 \div 2$, qui s'écrit $\sigma^2 \div 2 - (z - \sigma)^2 \div 2$. Le premier terme sort de l'intégrale. Le second est une cloche décalée de $\sigma$, dont l'aire totale vaut 1. Il reste $e^{\sigma^2 \div 2}$.
:::

:::point id=P3 type=nombre reponse="4" unite="%"
La volatilité annuelle vaut 40 %. L'année est découpée en 100 pas. Quelle est la volatilité d'un pas, en % ?
:::

## Le chemin et son contrôle {#S5}

Un contrat qui regarde tout le chemin demande un tableau entier. `(p <= b).any(axis=1)` dit, pour chaque scénario, s'il a touché la barrière `b` au moins une fois.

:::propriete id=met-controle titre="Contrôler une simulation de prix"
1. La moyenne des prix finaux doit être proche de $S_0\,e^{mT}$, à deux erreurs standard près.
2. L'écart-type des rendements logarithmiques doit être proche de $\sigma\sqrt{T}$.
3. Le plus petit prix doit rester positif.
4. Avec des pas deux fois plus courts, le résultat ne doit presque pas changer.
:::

:::point id=P4 type=nombre reponse="100000"
Combien de tirages pour 2 000 scénarios de 50 pas ?
:::

## Comme un quant {#S6}

:::exemple titre="Dix mille prix dans un an"
Un prix part de 100 €. Sa moyenne grandit au rythme 0,08, avec une volatilité de 0,4. Comment simuler son prix dans un an, et que doit-on trouver ?

--- solution ---

La moyenne du rendement logarithmique est $0{,}08 - 0{,}4^2 \div 2 = 0$. On tire 10 000 valeurs de $z$, et chaque prix vaut $100\,e^{0{,}4z}$.

La moyenne des prix doit être proche de $100\,e^{0{,}08} \approx 108{,}3$, alors qu'un scénario sur deux finit sous 100. Quelques très fortes hausses tirent la moyenne vers le haut.
:::

**Ton tour.** Simule 10 000 chemins de 12 mois avec ces nombres. Quelle part passe sous 80 au moins une fois ? Recommence avec 250 pas.

## Récapitulatif {#S7}

:::resume
- Marche : `np.cumsum(x, axis=1)`.
- Prix : le départ, fois l'exponentielle du cumul.
- La moyenne suit le temps, la volatilité sa racine.
- Correction : $m - \sigma^2 \div 2$.
- Contrôle : la moyenne finale et sa formule exacte.
:::

:::references
- [hull-options] couvre : la simulation de chemins de prix, dans le chapitre sur les procédures numériques ; ouvrage non vérifié en ligne.
:::

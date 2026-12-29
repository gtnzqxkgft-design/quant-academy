## Vingt-cinq, ou deux ? {#S1}

:::presentation
Une caractéristique rapporte-t-elle quelque chose ? On peut comparer toutes les actions, un même mois, avec une droite. On recommence chaque mois, puis on fait la moyenne des pentes. Cette méthode simple évite une erreur de précision énorme.
:::

:::objectifs
- Calculer et lire la pente d'un mois.
- Appliquer la méthode de Fama et MacBeth.
- Comprendre pourquoi beaucoup d'actions ne font pas beaucoup d'informations.
- Critiquer une prime annoncée.
:::

## Un mois à la fois {#S2}

:::definition id=def-coupe titre="Régression en coupe"
Pour un mois $t$, on relie les rendements des actions à une caractéristique $x$ connue **avant** ce mois :

$$r_{i,t} = a_t + \gamma_t \, x_{i,t-1} + \varepsilon_{i,t}$$

$\gamma_t$ dit combien un point de $x$ a rapporté ce mois-là.
:::

:::point id=P1 type=nombre reponse="1,5"
Pente du mois : 0,5 % par point. Action A : 4 points. Action B : 1 point. Avantage de A, en points de pourcentage ?
:::

## Puis la moyenne {#S3}

:::definition id=def-fmb titre="Méthode de Fama et MacBeth"
1. Une régression en coupe par mois : on garde $\gamma_1, \gamma_2, \dots, \gamma_T$.
2. La prime est leur moyenne $\bar{\gamma}$.
3. Son erreur type est l'écart type des pentes, divisé par $\sqrt{T}$.
:::

:::propriete id=prop-erreur titre="Pourquoi cette erreur type"
Si les pentes sont indépendantes d'un mois à l'autre, de même variance $s^2$, alors $\mathrm{Var}(\bar{\gamma}) = s^2 / T$.
:::

:::demonstration de=prop-erreur
$\mathrm{Var}(\bar{\gamma}) = \frac{1}{T^2} \mathrm{Var}(\gamma_1 + \cdots + \gamma_T)$. Les pentes étant indépendantes, la variance de la somme vaut $T s^2$. On obtient $s^2 / T$. Le lien entre les actions d'un même mois est déjà dans $s$ : on n'a rien eu à supposer sur lui.
:::

:::point id=P2 type=nombre reponse="2"
Moyenne des pentes : 0,6 %. Écart type : 3 %. 100 mois. Statistique t ?
:::

## Combien d'informations ? {#S4}

:::definition id=def-equivalent titre="Nombre équivalent d'actions"
$n$ actions de corrélation moyenne $\rho$ apportent, pour une moyenne, autant que

$$\frac{n}{1 + (n - 1) \rho}$$

actions indépendantes. Ce nombre ne dépasse jamais $1 / \rho$.
:::

:::attention
Si les pentes se ressemblent d'un mois à l'autre, l'erreur type de Fama et MacBeth est trop petite à son tour. Des corrections existent, comme celle de Newey et West.
:::

:::point id=P3 type=nombre reponse="5,5"
11 actions, corrélation moyenne 0,1. Nombre équivalent d'actions indépendantes ?
:::

## Lire une prime {#S5}

:::propriete id=prop-attenuation titre="Atténuation"
Si $x$ est mesuré avec un bruit indépendant, la pente trouvée tend vers la vraie pente multipliée par $\dfrac{\text{variance vraie}}{\text{variance vraie} + \text{variance du bruit}}$.
:::

:::methode titre="Cinq vérifications"
1. La caractéristique était-elle connue avant le mois ?
2. Que devient la prime avec d'autres caractéristiques dans la régression ?
3. Et sur les grandes sociétés seulement ?
4. Combien vaut-elle par an, après frais ?
5. Quand a-t-elle été gagnée ?
:::

:::point id=P4 type=nombre reponse="3" unite=%
Vraie prime : 6 %. Variance vraie des bêtas : 3. Variance de l'erreur : 3. Prime trouvée, en % ?
:::

## Comme en entretien {#S6}

Une caractéristique sans aucune prime, mais des actions qui bougent ensemble selon elle :

```python
import numpy as np
g = np.random.default_rng(2)
T, N = 120, 200
x = g.normal(0, 1, N)
f = g.normal(0, 3, (T, 1))
u = g.normal(0, 8, (T, N))
r = f * x + u
p = (r * x).sum(1) / (x @ x)
m = p.mean()
e = r - m * x
k = T * (x @ x)
s = e.std() / k ** 0.5
t = p.std() / T ** 0.5
print('tout mélangé : t =',
      round(float(m / s), 1))
print('mois par mois : t =',
      round(float(m / t), 1))
```

Les deux lignes utilisent la même prime moyenne. Seule la précision annoncée change.

:::exemple titre="Relire une étude"
« 3 000 actions, 10 ans, une seule régression : prime de 0,3 % par mois, $t = 14$. » On refait mois par mois : écart type des pentes 2,4 %.

--- solution ---

Erreur type : $2{,}4 \div \sqrt{120} \approx 0{,}22$ %. Donc $t \approx 1{,}4$, dix fois moins. La prime estimée n'a pas changé, mais elle n'est plus démontrée. Il faudrait plus d'années, pas plus d'actions.
:::

## Récapitulatif {#S7}

:::resume
- En coupe : un point par action, un seul mois.
- Fama et MacBeth : une pente par mois, puis la moyenne.
- La précision vient des mois, pas des actions.
- Du bruit sur la caractéristique aplatit la pente.
- Un grand t ne veut pas dire une grande prime.
:::

:::references
- [bkm-investments] couvre : les tests empiriques et la méthode de Fama et MacBeth ; en anglais, ouvrage non ouvert.
- [mit-18-s096] couvre : la régression et les modèles de facteurs ; en anglais, cours avancé.
- [numpy-debutants] couvre : les tableaux du programme ; en anglais.
:::

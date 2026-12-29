## Une fois tous les 14 000 ans {#S1}

:::presentation
Une chute de cinq écarts types devrait être un événement de légende. Les marchés en voient passer plusieurs par siècle. Ce chapitre donne des lois mieux adaptées, et mesure ce qui se passe quand tout chute en même temps.
:::

:::objectifs
- Repérer des queues épaisses en comptant.
- Calculer une perte rare avec une loi de Student.
- Passer d'un seuil à un seuil plus lointain.
- Mesurer une corrélation en crise, sans se tromper.
:::

## Trop de jours extrêmes {#S2}

:::definition id=def-queue titre="Queue épaisse"
Une loi a des queues épaisses quand les valeurs très éloignées de la moyenne sont plus fréquentes que dans une loi normale de même écart type.

L'**excès d'aplatissement** le mesure : il vaut 0 pour la loi normale, et il est positif quand les queues sont épaisses.
:::

:::point id=P1 type=nombre reponse="4"
Sur 5 000 jours, 60 dépassent trois écarts types. La loi normale en prévoit 3 sur 1 000. Combien de fois plus en observe-t-on ?
:::

## La loi de Student {#S3}

:::definition id=def-student titre="Loi de Student"
Elle dépend de son nombre de degrés de liberté $\nu$. Pour $\nu > 2$, sa variance vaut $\dfrac{\nu}{\nu - 2}$. Pour un marché d'écart type $\sigma$ :

$$\text{perte} = \sigma \times q_\nu \times \sqrt{\frac{\nu - 2}{\nu}}$$

où $q_\nu$ est le quantile de la table.
:::

| Perte dépassée | Loi normale | Student, 4 degrés, ramenée au même écart type |
|---|---|---|
| 1 jour sur 20 | 1,64 | 1,51 |
| 1 jour sur 100 | 2,33 | 2,65 |
| 1 jour sur 1 000 | 3,09 | 5,07 |
| 1 jour sur 10 000 | 3,72 | 9,22 |

:::point id=P2 type=nombre reponse="600"
Position : 8 M€. Écart type : 1,5 % par jour. Quantile : 5 écarts types. Perte, en milliers d'euros ?
:::

## Encore plus loin {#S4}

:::propriete id=prop-puissance titre="Loi puissance"
Loin du centre, beaucoup de marchés suivent à peu près $P(X > x) = C x^{-\alpha}$. Alors :

- multiplier le seuil par $c$ divise la probabilité par $c^{\alpha}$ ;
- la perte moyenne au-delà d'un seuil $u$ vaut $\dfrac{\alpha}{\alpha - 1} u$, pour $\alpha > 1$.
:::

:::demonstration de=prop-puissance
$C (c x)^{-\alpha} = c^{-\alpha} \times C x^{-\alpha}$, d'où le premier point. Pour le second, la densité au-delà de $u$ vaut $\alpha u^{\alpha} x^{-\alpha - 1}$. Sa moyenne est $\displaystyle\int_u^{\infty} \alpha u^{\alpha} x^{-\alpha} \mathrm{d}x = \frac{\alpha}{\alpha - 1} u$.
:::

:::attention
Pour les rendements d'actifs, l'exposant mesuré se trouve le plus souvent entre 2 et 5. Il est très incertain : peu de jours extrêmes entrent dans le calcul.
:::

:::point id=P3 type=nombre reponse="30"
Loi puissance d'exposant 3. 240 jours perdent plus de 2 %. Combien perdent plus de 4 % ?
:::

## Tout tombe ensemble {#S5}

:::propriete id=prop-melange titre="Deux actifs, moitié-moitié"
Même volatilité $\sigma$, corrélation $\rho$. Volatilité du mélange :

$$\sigma \sqrt{\frac{1 + \rho}{2}}$$
:::

:::demonstration de=prop-melange
Variance : $\dfrac{\sigma^2}{4} + \dfrac{\sigma^2}{4} + 2 \times \dfrac{\rho \sigma^2}{4} = \dfrac{\sigma^2 (1 + \rho)}{2}$. On prend la racine.
:::

:::attention
Trier les jours change la corrélation mesurée, même si le lien est constant. Garder les jours très agités, dans les deux sens, la fait monter. Garder seulement les pires baisses d'un actif peut la faire descendre.
:::

:::point id=P4 type=nombre reponse="32" unite=%
Deux actifs de volatilité 40 %, moitié-moitié, corrélation 0,28. Volatilité du mélange, en % ?
:::

## Comme un quant {#S6}

Combien de jours au-delà de 4 écarts types, sur 200 000 jours simulés, avec une loi normale et avec une loi de Student de même écart type ?

```python
from random import gauss, seed

seed(8)
nu, n = 4, 200000
a = b = 0
for i in range(n):
    z = gauss(0, 1)
    k = 0
    for j in range(nu):
        k += gauss(0, 1) ** 2
    t = z / (k / nu) ** 0.5
    t *= ((nu - 2) / nu) ** 0.5
    a += abs(z) > 4
    b += abs(t) > 4
print('normale :', a)
print('Student :', b)
```

Le même écart type, et des dizaines de fois plus de jours extrêmes.

:::exemple titre="Un scénario de crise"
Un portefeuille moitié-moitié : deux actifs à 15 % de volatilité, corrélation 0,28. Quelle volatilité en temps normal ? Et si la volatilité double et la corrélation monte à 0,62 ?

--- solution ---

En temps normal : $15 \times 0{,}8 = 12$ %. En crise : $30 \times 0{,}9 = 27$ %. La volatilité des actifs a doublé, celle du portefeuille a plus que doublé.
:::

## Récapitulatif {#S7}

:::resume
- Trop de jours extrêmes : queues épaisses.
- Student : ramener la variance à 1 avant d'utiliser la table.
- Loi puissance : seuil fois $c$, fréquence divisée par $c^{\alpha}$.
- Jamais vu ne veut pas dire impossible : moins de $3/n$.
- En crise, volatilité et corrélations montent ensemble.
:::

:::references
- [cont-2001] couvre : faits observés sur les rendements, exposant des queues entre 2 et 5 ; en anglais, article non ouvert.
- [cfa-programme] couvre : mesures de risque extrême et tests de crise ; en anglais.
- [python-tutoriel-fr] couvre : les boucles et le tirage au hasard des programmes.
:::

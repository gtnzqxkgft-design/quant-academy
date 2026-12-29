## Le rebond qui ruine {#S1}

:::presentation
Le momentum gagne souvent un peu, et perd parfois énormément, en quelques semaines. Ces pertes ont une forme, une cause et des signes avant-coureurs. On apprend ici à les reconnaître, à réduire la taille à temps, et à choisir la règle de réduction sans se mentir.
:::

:::objectifs
- Reconnaître une stratégie à pertes rares et énormes.
- Expliquer pourquoi les perdantes bondissent.
- Réduire la taille selon l'agitation.
- Choisir une règle sans regarder la période de test.
:::

## Une forme dangereuse {#S2}

:::definition id=def-asymetrie titre="Asymétrie"
$$\frac{E[(r - \mu)^3]}{\sigma^3}$$

Négative : de rares pertes dominent. Positive : de rares gains dominent. Le ratio de Sharpe ne la voit pas.
:::

:::point id=P1 type=nombre reponse="-16" unite=%
Gagnantes achetées : +4 %. Perdantes vendues : +20 %. Gain de la stratégie, en % ?
:::

## Pourquoi les perdantes bondissent {#S3}

:::propriete id=prop-levier titre="L'effet de la dette"
Actifs $A$, dettes $D$. Si les actifs prennent $h$ %, la hausse des fonds propres vaut, en %,

$$\frac{A}{A - D} \times h$$
:::

:::demonstration de=prop-levier
Le gain vaut $A \times h / 100$. La dette ne change pas : tout le gain va aux fonds propres, qui valaient $A - D$. On divise le gain par $A - D$.
:::

Après un krach, les perdantes sont souvent des sociétés dont les fonds propres ont fondu. Leur bêta explose. Daniel et Moskowitz (2016) montrent que les pires pertes du momentum tombent pendant les rebonds, après une baisse du marché et une forte agitation.

:::point id=P2 type=nombre reponse="50" unite=%
Actifs : 100 M€. Dettes : 80 M€. Les actifs prennent 10 %. Hausse des fonds propres, en % ?
:::

## Réduire à temps {#S4}

:::definition id=def-reduction titre="Réduction selon l'agitation"
$$\text{taille} = \min\left(1 \,;\, \frac{\text{volatilité voulue}}{\text{volatilité récente de la stratégie}}\right)$$

La volatilité récente s'arrête **la veille** de la décision.
:::

:::point id=P3 type=nombre reponse="-12" unite=%
Volatilité voulue : 10 %. Récente : 25 %. À pleine taille, le mois fait −30 %. Résultat, en % ?
:::

## Une règle honnête {#S5}

:::methode titre="Choisir sans tricher"
1. Écrire deux ou trois règles **avant** de regarder les résultats.
2. Les comparer sur la période de validation.
3. En garder une, et compter ses frais.
4. La juger une fois sur la période de test.
5. Publier aussi celles que l'on a écartées.
:::

:::attention
Les retournements brutaux sont rares : il y en a peut-être deux ou trois dans tout l'historique. Une règle qui évite les trois peut l'avoir fait par chance.
:::

:::point id=P4 type=nombre reponse="0,2" unite=%
La taille passe de 0,9 à 0,4, des deux côtés. Frais : 0,2 %. Coût, en % du capital ?
:::

## Comme en entretien {#S6}

Une stratégie simulée, dont l'agitation change lentement :

```python
import numpy as np
g = np.random.default_rng(4)
T = 600
h = np.zeros(T)
for t in range(1, T):
    h[t] = 0.9 * h[t - 1]
    h[t] += g.normal(0, 0.35)
s = 4 * np.exp(h)
r = 0.8 + s * g.normal(0, 1, T)
w = np.ones(T)
for t in range(6, T):
    v = r[t - 6:t].std()
    w[t] = min(1, 4 / v)
for n, x in (('sans', r), ('avec', w * r)):
    q = x.mean() / x.std() * 12 ** 0.5
    print(n, ': pire mois',
          round(float(x.min()), 1),
          ', ratio', round(float(q), 2))
```

La règle ne connaît que les six mois précédents. Elle coupe pourtant la pire perte de façon nette, parce que l'agitation prévient. Elle réduit aussi le gain moyen : une assurance n'est jamais gratuite.

:::exemple titre="« Et si 2009 revenait ? »"
Momentum à 10 % de volatilité voulue. Le marché a perdu 35 % en un an. La stratégie a 40 % de volatilité récente, un bêta de −0,9 à pleine taille.

--- solution ---

La taille est réduite à $10 \div 40 = 0{,}25$. Un rebond de 20 % coûterait $0{,}25 \times 0{,}9 \times 20 = 4{,}5$ % par le marché, au lieu de 18 %. Je préviendrais que la perte réelle peut dépasser ce calcul, car le bêta des perdantes augmente encore pendant le rebond. Une couverture par un contrat sur indice le réduirait.
:::

## Récapitulatif {#S7}

:::resume
- Pertes rares, énormes, pendant les rebonds.
- Cause : des perdantes endettées, très sensibles, et vendues.
- Taille réduite quand la stratégie s'agite.
- Une règle se choisit sans regarder le test.
- Le pire mois à venir peut dépasser le pire passé.
:::

:::references
- [daniel-moskowitz-2016] couvre : les retournements brutaux du momentum ; en anglais, article non ouvert.
- [jegadeesh-titman-1993] couvre : la stratégie de départ ; en anglais, article non ouvert.
- [bkm-investments] couvre : l'asymétrie et le ratio de Sharpe ; en anglais, ouvrage non ouvert.
- [numpy-debutants] couvre : les tableaux du programme ; en anglais.
:::

## Un quart de journée {#S1}

:::presentation
Tu as déjà rencontré le mouvement brownien et la formule d'Itô. Avant de t'en servir pour valoriser une option, on les relie à des choses que l'on mesure : le mouvement d'un jour, la volatilité réalisée, le gain d'une position tenue puis changée.
:::

:::objectifs
- Passer d'une durée à une autre, pour la dérive et pour le hasard.
- Mesurer une volatilité réalisée.
- Lire la dérive et la volatilité d'un processus d'Itô.
- Calculer le gain d'une position et sa variance.
:::

## Un tout petit pas {#S2}

:::propriete id=prop-echelle titre="Deux échelles"
Sur un pas de durée $h$, la dérive est de l'ordre de $h$, le hasard de l'ordre de $\sqrt{h}$. Quand $h$ devient petit, $\sqrt{h}$ est bien plus grand que $h$.
:::

:::point id=P1 type=nombre reponse="14" unite=%
Une action bouge d'environ 2 % par jour. Mouvement type sur 49 jours, en % ?
:::

## Les carrés {#S3}

:::definition id=def-vol titre="Volatilité réalisée"
Rendements $r_1, \dots, r_n$ sur $n$ jours, et $N$ jours de bourse par an :

$$\sigma_{\text{réalisée}} = \sqrt{\frac{N}{n} \sum_{i=1}^{n} r_i^2}$$
:::

Elle estime $\sigma$ parce que la somme des carrés d'un brownien est égale à la durée. Avec 256 jours, $\sqrt{256} = 16$ : une volatilité de 16 % par an, c'est environ 1 % par jour.

:::point id=P2 type=nombre reponse="2" unite=%
Sur 6 jours, la somme des carrés vaut 24 (en %²). Volatilité réalisée par jour, en % ?
:::

## Lire une équation {#S4}

:::definition id=def-processus titre="Processus d'Itô"
$$\mathrm{d}X_t = a_t\,\mathrm{d}t + b_t\,\mathrm{d}W_t$$

$a_t$ est la dérive, $b_t$ le coefficient du hasard. Les deux sont connus à la date $t$.
:::

:::attention
Dans $\mathrm{d}S = \mu S\,\mathrm{d}t + \sigma S\,\mathrm{d}W$, les nombres $\mu$ et $\sigma$ sont des taux. En euros, il faut les multiplier par $S$.
:::

:::point id=P3 type=nombre reponse="3" unite=€
Cours : 100 €. Volatilité : 0,3 par an. Mouvement type sur un pas de 0,01 année, en € ?
:::

## Le gain d'une position {#S5}

:::propriete id=prop-gain titre="Gain, moyenne et variance"
Position $H_t$, connue avant chaque mouvement. Sur un brownien, le gain est $\int H\,\mathrm{d}W$. Sa moyenne est nulle, sa variance vaut $\int E(H_t^2)\,\mathrm{d}t$.
:::

:::demonstration de=prop-gain
Rappel de l'idée, pas à pas. Le mouvement $D_i$ est indépendant de la position $H_i$, choisie avant lui : $E(H_i D_i) = 0$. Pour la variance, les produits croisés ont une moyenne nulle pour la même raison. Il reste $E(H_i^2)\,E(D_i^2)$, soit $E(H_i^2)$ fois la durée du pas.
:::

:::point id=P4 type=nombre reponse="32"
4 actions tenues pendant 2 ans. Le cours est un brownien. Variance du gain ?
:::

## Comme un quant {#S6}

La somme des carrés, pour un brownien et pour une courbe lisse :

```python
import numpy as np
g = np.random.default_rng(6)
n = 2 ** 16
d = g.normal(0, n ** -0.5, n)
w = np.append(0, d.cumsum())
x = np.sin(6 * np.linspace(0, 1, n + 1))
def carres(y, k):
    z = np.diff(y[::n // k])
    return round(float(z @ z), 3)
for k in (16, 256, 4096, n):
    print(k, 'pas : brownien',
          carres(w, k),
          ', lisse', carres(x, k))
```

Le brownien se stabilise autour de 1, la durée du chemin. La courbe lisse tend vers 0. C'est cette différence qui ajoute un terme dans la formule d'Itô.

:::exemple titre="« Une volatilité de 32 %, ça veut dire quoi ? »"
On te demande de l'expliquer sans formule, puis de dire ce que gagne ou perd une position de 10 000 €.

--- solution ---

$32 \div 16 = 2$ : l'action bouge d'environ 2 % par jour, dans un sens ou dans l'autre. Sur 10 000 €, cela fait 200 € un jour ordinaire, et plus du double un jour sur vingt. Sur un mois de 21 jours, $\sqrt{21} \approx 4{,}6$ : environ 9 %, soit 900 €.
:::

## Récapitulatif {#S7}

:::resume
- Dérive : fois $h$. Hasard : fois $\sqrt{h}$.
- La somme des carrés d'un brownien vaut la durée.
- Volatilité réalisée : carrés, moyenne, racine.
- $\mathrm{d}X = a\,\mathrm{d}t + b\,\mathrm{d}W$ : dérive et hasard.
- La position se choisit avant le mouvement.
:::

:::references
- [mit-18-s096] couvre : le brownien et le calcul d'Itô ; en anglais, cours avancé.
- [hull-options] couvre : les processus de prix ; ouvrage non ouvert.
- [numpy-debutants] couvre : les tableaux du programme ; en anglais.
- [python-tutoriel-fr] couvre : les listes et les tranches.
:::

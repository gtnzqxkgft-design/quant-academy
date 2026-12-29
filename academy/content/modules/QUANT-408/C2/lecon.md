## Le carré qui monte {#S1}

:::presentation
Une option est une fonction du prix et du temps. Pour savoir comment elle bouge, il faut la formule d'Itô à deux variables. On l'entraîne ici sur des fonctions simples, puis on en tire tout ce que l'on sait du prix final : sa loi, sa médiane, sa moyenne, sa variance.
:::

:::objectifs
- Appliquer la formule d'Itô à une fonction du prix et du temps.
- Trouver la dérive de $\ln S$, de $S^2$ et de $\frac{1}{S}$.
- Donner la loi du prix final.
- Calculer sa moyenne et sa variance.
:::

## La formule complète {#S2}

:::definition id=def-ito titre="Formule d'Itô pour f(t, S)"
Si $\mathrm{d}S = \mu S\,\mathrm{d}t + \sigma S\,\mathrm{d}W$, alors

$$\mathrm{d}f = \left(f_t + \mu S f_S + \frac{1}{2}\sigma^2 S^2 f_{SS}\right)\mathrm{d}t + \sigma S f_S\,\mathrm{d}W$$

$f_t$ : dérivée en temps. $f_S$ et $f_{SS}$ : dérivées première et seconde en prix.
:::

L'idée de la preuve : on écrit Taylor à l'ordre 2, puis on remplace $(\mathrm{d}S)^2$ par $\sigma^2 S^2\,\mathrm{d}t$. Les autres termes du second ordre sont négligeables. L'énoncé rigoureux est admis.

:::point id=P1 type=nombre reponse="0,14"
$\mu = 0{,}05$ et $\sigma = 0{,}2$. Dérive de $S^2$, en part de $S^2$ ?
:::

## Logarithme et puissances {#S3}

:::propriete id=prop-puissance titre="Puissances du prix"
$S^p$ a pour dérive relative $p\mu + \frac{p(p - 1)}{2}\sigma^2$, et pour volatilité $p\sigma$.
:::

:::demonstration de=prop-puissance
$f_S = p S^{p-1}$ et $f_{SS} = p(p - 1) S^{p-2}$. La dérive vaut $\mu S \times p S^{p-1} + \frac{1}{2}\sigma^2 S^2 \times p(p - 1) S^{p-2}$. Chaque terme contient $S^p$ : on le met en facteur.
:::

Pour le logarithme, $f_S = \frac{1}{S}$ et $f_{SS} = -\frac{1}{S^2}$ : la dérive vaut $\mu - \frac{1}{2}\sigma^2$, un nombre constant.

:::point id=P2 type=nombre reponse="0,04"
$\mu = 0{,}06$ et $\sigma = 0{,}2$. Dérive de $\ln S$ ?
:::

## Où finit le cours ? {#S4}

:::propriete id=prop-solution titre="Solution du brownien géométrique"
$$S_T = S_0 \exp\left(\left(\mu - \frac{1}{2}\sigma^2\right)T + \sigma W_T\right)$$

$\ln S_T$ suit une loi normale. La médiane de $S_T$ vaut $S_0\,e^{(\mu - \sigma^2/2)T}$.
:::

:::demonstration de=prop-solution
La dérive et la volatilité de $\ln S$ sont constantes. On additionne donc sans difficulté : $\ln S_T = \ln S_0 + \left(\mu - \frac{1}{2}\sigma^2\right)T + \sigma W_T$. On prend l'exponentielle. Pour la médiane, $W_T$ est positif une fois sur deux : on le remplace par 0.
:::

:::point id=P3 type=nombre reponse="0,6"
$\sigma = 0{,}3$. Écart type de $\ln S_T$ dans 4 ans ?
:::

## Moyenne et variance {#S5}

:::propriete id=prop-moments titre="Moyenne et variance du prix"
$$E(S_T) = S_0\,e^{\mu T} \qquad \mathrm{Var}(S_T) = S_0^2\,e^{2\mu T}\left(e^{\sigma^2 T} - 1\right)$$
:::

:::demonstration de=prop-moments
Le terme en $\mathrm{d}W$ a une moyenne nulle. La moyenne $m(t)$ de $S$ vérifie donc $m' = \mu m$, d'où $m(T) = S_0\,e^{\mu T}$. De même, $S^2$ a pour dérive relative $2\mu + \sigma^2$ : sa moyenne vaut $S_0^2\,e^{(2\mu + \sigma^2)T}$. On retire le carré de la première.
:::

:::point id=P4 type=nombre reponse="22" unite=€
Cours : 20 €. $e^{\mu T} = 1{,}1$. Volatilité : 30 %. Prix moyen final, en € ?
:::

## Comme un quant {#S6}

Un million de prix finaux, comparés aux formules :

```python
import numpy as np
g = np.random.default_rng(2)
s, m, v, T = 100, 0.08, 0.4, 5
z = g.normal(0, 1, 1_000_000)
a = (m - v * v / 2) * T
x = s * np.exp(a + v * T ** 0.5 * z)
print('moyenne', round(x.mean(), 1),
      ', formule',
      round(s * np.exp(m * T), 1))
print('médiane', round(np.median(x), 1),
      ', formule', round(s * np.exp(a), 1))
print('part sous 100 :',
      round((x < 100).mean(), 3))
print('part sous la moyenne :',
      round((x < x.mean()).mean(), 3))
```

La moyenne gagne près de 50 % en cinq ans. Pourtant, une trajectoire sur deux finit sous 100, et deux sur trois environ finissent sous la moyenne.

:::exemple titre="« Un fonds à levier deux, bonne idée ? »"
Indice : dérive 6 % par an, volatilité 25 %. Le fonds double les mouvements de chaque jour. On néglige les frais et les intérêts.

--- solution ---

Pour l'indice, la dérive du logarithme vaut $0{,}06 - 0{,}031 = 0{,}029$. Pour le fonds, la dérive est 0,12 et la volatilité 0,5 : $0{,}12 - 0{,}125 = -0{,}005$. Sa moyenne monte deux fois plus vite, mais sa trajectoire du milieu recule un peu. Un tel produit se garde quelques jours, pas dix ans.
:::

## Récapitulatif {#S7}

:::resume
- $f_t$, $f_S$ et un demi de $f_{SS}$ : trois dérivées.
- Creusé vers le haut : le hasard ajoute. Vers le bas : il retire.
- $\ln S$ dérive de $\mu - \frac{1}{2}\sigma^2$.
- La moyenne ignore la volatilité, la médiane non.
- $e^{-rt}S$ est une martingale si $\mu = r$.
:::

:::references
- [mit-18-s096] couvre : la formule d'Itô et le brownien géométrique ; en anglais, cours avancé.
- [hull-options] couvre : la loi lognormale des prix ; ouvrage non ouvert.
- [numpy-debutants] couvre : les tableaux du programme ; en anglais.
- [python-tutoriel-fr] couvre : les fonctions et le module `math`.
:::

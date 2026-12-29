## Un aller et retour qui coûte {#S1}

:::presentation
Le mouvement brownien n'a pas de pente : on ne peut ni le dériver, ni intégrer par rapport à lui comme au lycée. Itô a trouvé comment faire. On définit d'abord une intégrale qui respecte le calendrier, puis on corrige la règle de dérivation d'un terme. Ce terme explique le freinage d'un placement volatil et le prix des options.
:::

:::objectifs
- Calculer une intégrale d'Itô d'une quantité constante par morceaux.
- Donner sa moyenne et sa variance.
- Appliquer la formule d'Itô à une fonction du brownien.
- L'appliquer à un processus qui a une dérive.
- Distinguer la moyenne et la valeur typique d'un placement.
:::

## Additionner des gains {#S2}

:::definition id=def-ito titre="Intégrale d'Itô d'un processus simple"
On découpe la durée aux dates $t_0 < t_1 < \dots < t_n$. $H$ garde la valeur $H_i$ entre $t_i$ et $t_{i+1}$, et $H_i$ est connue à la date $t_i$. Alors $\int H\,\mathrm{d}W = \sum H_i\,(W_{t_{i+1}} - W_{t_i})$.
:::

Pour une quantité qui change sans arrêt, on l'approche par des processus simples de plus en plus fins, et l'on passe à la limite en moyenne quadratique (résultat admis).

:::propriete id=prop-wdw titre="Un exemple à connaître"
$\int_0^t W\,\mathrm{d}W = \frac{W_t^2 - t}{2}$.
:::

:::demonstration de=prop-wdw
Pour deux valeurs $a$ et $b$ qui se suivent, $a(b - a) = \frac{1}{2}\left(b^2 - a^2 - (b - a)^2\right)$. On additionne sur tous les pas. Les $b^2 - a^2$ se simplifient et laissent $W_t^2$. Les $(b - a)^2$ donnent la somme des carrés, qui tend vers $t$.
:::

:::point id=P1 type=nombre reponse="2" unite="€"
Tu détiens 2 actions pendant une hausse de 3 €, puis 4 actions pendant une baisse de 1 €. Quel est ton gain ?
:::

## Moyenne et variance {#S3}

:::propriete id=prop-iso titre="Isométrie d'Itô"
Pour une quantité $H$ connue avant chaque mouvement, $E\left(\int_0^T H\,\mathrm{d}W\right) = 0$ et $E\left(\left(\int_0^T H\,\mathrm{d}W\right)^2\right) = \int_0^T E(H_t^2)\,\mathrm{d}t$.
:::

:::demonstration de=prop-iso
On la fait pour un processus simple. Notons $D_i$ les mouvements et $d_i$ les durées. $H_i$ est connue avant $D_i$, qui est indépendant du passé et de moyenne nulle : $E(H_iD_i) = 0$. Pour le carré de la somme, prenons $i < j$ : dans $H_iD_iH_jD_j$, tout est connu avant $D_j$, donc la moyenne est nulle. Il ne reste que les carrés : $E(H_i^2D_i^2) = E(H_i^2)\,d_i$. Leur somme est $\int_0^T E(H_t^2)\,\mathrm{d}t$.
:::

:::point id=P2 type=nombre reponse="36"
On détient 3 pendant une durée de 4. Le cours est un brownien. Quelle est la variance du gain ?
:::

## Le terme en plus {#S4}

:::propriete id=prop-ito titre="Formule d'Itô pour le brownien"
Si $f$ est deux fois dérivable, de dérivées continues, alors $\mathrm{d}f(W_t) = f'(W_t)\,\mathrm{d}W_t + \frac{1}{2}f''(W_t)\,\mathrm{d}t$.
:::

:::demonstration de=prop-ito
Voici l'idée. Sur un petit pas, Taylor donne $f(W + \mathrm{d}W) - f(W) \approx f'(W)\,\mathrm{d}W + \frac{1}{2}f''(W)(\mathrm{d}W)^2$. On additionne sur tous les pas. La première somme tend vers une intégrale d'Itô. Dans la seconde, les carrés s'additionnent comme les durées, donc on peut remplacer $(\mathrm{d}W)^2$ par $\mathrm{d}t$. Les termes suivants de Taylor sont en $(\mathrm{d}W)^3$ : leur somme tend vers 0. Les détails du passage à la limite sont admis.
:::

:::point id=P3 type=nombre reponse="6"
$f(x) = x^4$, et le brownien vaut 1. Quel est le coefficient de $\mathrm{d}t$ dans la formule d'Itô ?
:::

## Avec une dérive {#S5}

:::propriete id=prop-itog titre="Formule d'Itô générale"
Si $\mathrm{d}X_t = m_t\,\mathrm{d}t + s_t\,\mathrm{d}W_t$, alors $\mathrm{d}f(X_t) = \left(f'(X_t)\,m_t + \frac{1}{2}f''(X_t)\,s_t^2\right)\mathrm{d}t + f'(X_t)\,s_t\,\mathrm{d}W_t$.
:::

On la retrouve avec trois règles : $(\mathrm{d}W)^2 = \mathrm{d}t$, $\mathrm{d}t\,\mathrm{d}W = 0$, $(\mathrm{d}t)^2 = 0$. Si le coefficient de $\mathrm{d}t$ est nul, le processus est une martingale, sous une condition de taille sur $f'(X_t)\,s_t$.

:::point id=P4 type=nombre reponse="10"
$\mathrm{d}X = 3\,\mathrm{d}t + 2\,\mathrm{d}W$, et $X$ vaut 1. Quelle est la dérive de $X^2$ ?
:::

## Moyenne et valeur typique {#S6}

:::propriete id=prop-log titre="Logarithme d'un cours"
Si $\mathrm{d}S = m S\,\mathrm{d}t + \sigma S\,\mathrm{d}W$, alors $\mathrm{d}(\ln S) = \left(m - \frac{\sigma^2}{2}\right)\mathrm{d}t + \sigma\,\mathrm{d}W$. La moyenne de $S_t$ est $S_0\,e^{mt}$, et sa médiane est $S_0\,e^{(m - \sigma^2/2)t}$.
:::

:::demonstration de=prop-log
On applique la formule générale à $f(x) = \ln x$, avec $f'(x) = \frac{1}{x}$ et $f''(x) = -\frac{1}{x^2}$. La dérive vaut $\frac{1}{S}mS - \frac{1}{2S^2}\sigma^2S^2 = m - \frac{\sigma^2}{2}$. Donc $\ln S_t$ suit une loi normale centrée sur $\ln S_0 + \left(m - \frac{\sigma^2}{2}\right)t$ : une trajectoire sur deux finit au-dessus. La moyenne de $e^{\sigma W_t}$ vaut $e^{\sigma^2 t/2}$, ce qui efface exactement le freinage dans la moyenne de $S_t$.
:::

:::point id=P5 type=nombre reponse="0.04"
Un cours a une dérive de 0,06 et une volatilité de 0,2. Quelle est la dérive de son logarithme ?
:::

## Comme un quant {#S7}

:::exemple titre="Comparer deux fonds, sur un exemple fictif"
Le fonds A a une dérive de 8 % et une volatilité de 10 %. Le fonds B a une dérive de 10 % et une volatilité de 40 %. Lequel fait le mieux, pour un client typique sur dix ans ?

--- solution ---

1. **Freinage de A** : $\frac{0{,}10^2}{2} = 0{,}005$. Il reste 0,075 par an.
2. **Freinage de B** : $\frac{0{,}40^2}{2} = 0{,}08$. Il reste 0,02 par an.
3. **Valeur typique, pour 100** : $100\,e^{0{,}75} \approx 212$ pour A, $100\,e^{0{,}2} \approx 122$ pour B.
4. **Moyenne** : $100\,e^{0{,}8} \approx 223$ pour A, $100\,e^{1} \approx 272$ pour B.
5. **Conclusion** : B gagne en moyenne, grâce à quelques cas immenses. Le client typique préfère A.
:::

**Ton tour.** Pars de 100 et lance une pièce vingt fois : ×1,2 sur pile, ×0,8 sur face. Où finis-tu ? Recommence cinq fois, et range les résultats. Compare le troisième à 100.

## Récapitulatif {#S8}

:::resume
- Itô : la quantité du début du pas.
- Moyenne nulle, variance : somme des carrés pesés par le temps.
- Formule : le calcul habituel, plus la moitié de la dérivée seconde.
- Avec une dérive : une seule règle, le carré du hasard compte.
- Freinage : moitié du carré de la volatilité.
:::

:::references
- [mit-18-s096] couvre : l'intégrale d'Itô, l'isométrie et la formule d'Itô ; en anglais.
:::

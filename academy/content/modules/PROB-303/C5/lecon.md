## Des jours en grappes {#S1}

:::presentation
Personne ne sait si le marché montera demain. Mais après une journée violente, tout le monde s'attend à une autre journée agitée. Cette mémoire de l'ampleur se mesure et se prévoit. C'est elle qui sert à calculer un risque, à fixer une limite de perte ou à choisir combien investir.
:::

:::objectifs
- Repérer une volatilité en grappes.
- Calculer la variance de demain avec un ARCH et un GARCH(1,1).
- Trouver la variance de long terme et la durée d'un choc.
- Prévoir la variance à plusieurs jours.
- Vérifier le modèle, puis l'utiliser sans lui faire dire trop.
:::

## Ce qui a de la mémoire {#S2}

:::definition id=def-grappes titre="Volatilité en grappes"
Les grands mouvements suivent les grands, les petits suivent les petits. Les rendements ont une autocorrélation presque nulle, mais celle de leurs carrés est nettement positive.
:::

La variance d'un an est 252 fois celle d'un jour, si les jours ne sont pas corrélés entre eux. La volatilité est multipliée par $\sqrt{252} \approx 15{,}9$.

:::point id=P1 type=nombre reponse="1.5"
La variance des rendements d'un jour vaut 2,25, en % au carré. Combien vaut la volatilité d'un jour, en % ?
:::

## La variance de demain {#S3}

:::definition id=def-arch titre="Modèle ARCH(1)"
$\sigma_t^2 = c + a\,r_{t-1}^2$ : la variance d'aujourd'hui dépend du carré du rendement d'hier, avec $c > 0$ et $a \geq 0$. Le rendement s'écrit $r_t = \sigma_t e_t$, où $e_t$ est un bruit de variance 1.
:::

:::definition id=def-garch titre="Modèle GARCH(1,1)"
$\sigma_t^2 = c + a\,r_{t-1}^2 + b\,\sigma_{t-1}^2$, avec $c > 0$, $a \geq 0$ et $b \geq 0$. Les livres notent souvent ces trois nombres oméga, alpha et bêta.
:::

:::point id=P2 type=nombre reponse="3.2"
$c = 0{,}2$ ; $a = 0{,}1$ ; $b = 0{,}7$. Hier, le rendement était de 4 % et la variance de 2. Quelle est la variance pour aujourd'hui ?
:::

## Le niveau normal {#S4}

:::propriete id=prop-long titre="Variance de long terme"
Si $a + b < 1$, la variance de long terme vaut $V = \frac{c}{1 - a - b}$. Après un choc, l'écart à $V$ est multiplié par $a + b$ chaque jour, en moyenne.
:::

:::demonstration de=prop-long
Le carré $r_{t-1}^2$ vaut $\sigma_{t-1}^2$ en moyenne. En prenant l'espérance des deux côtés, $V = c + aV + bV$, donc $V(1 - a - b) = c$. Pour l'écart : la prévision de $\sigma_t^2 - V$ vaut $c + (a + b)\sigma_{t-1}^2 - V$. Comme $c = V(1 - a - b)$, il reste $(a + b)(\sigma_{t-1}^2 - V)$.
:::

:::point id=P3 type=nombre reponse="3"
$c = 0{,}3$ ; $a = 0{,}1$ ; $b = 0{,}8$. Que vaut la variance de long terme ?
:::

## Plus loin que demain {#S5}

:::propriete id=met-prevoir-var titre="Prévision à plusieurs jours"
Si la variance prévue pour demain vaut $\sigma^2$, celle prévue $n$ jours plus tard vaut $V + (a + b)^n (\sigma^2 - V)$. La variance d'une période est la somme des variances de ses jours.
:::

Quand $a + b = 1$ et $c = 0$, il n'y a plus de niveau de long terme. C'est la moyenne mobile exponentielle, avec souvent des poids de 0,94 et 0,06 pour des données quotidiennes.

:::point id=P4 type=nombre reponse="6"
La variance de long terme vaut 2 et $a + b = 0{,}8$. La variance prévue pour demain est de 7. Que prévois-tu pour le jour d'après ?
:::

## Vérifier, puis utiliser {#S6}

:::definition id=def-standard titre="Rendement standardisé"
$\frac{r_t}{\sigma_t}$ : le rendement divisé par la volatilité prévue. Si le modèle est bon, ces nombres et leurs carrés n'ont plus de mémoire.
:::

On estime les coefficients par maximum de vraisemblance, car la variance ne s'observe pas. La valeur en risque à 95 % vaut 1,65 volatilité si les hasards sont normaux. Avec des queues plus épaisses, les pertes au-delà de ce seuil sont plus lourdes que prévu.

:::point id=P5 type=nombre reponse="-2"
Un rendement vaut −3 %. La volatilité prévue était de 1,5 %. Que vaut le rendement standardisé ?
:::

## Comme un quant {#S7}

:::exemple titre="Lire une sortie de logiciel"
GARCH(1,1) sur un indice : $c = 0{,}02$, $a = 0{,}08$, $b = 0{,}90$. Variance prévue pour demain : 3.

--- solution ---

1. **Long terme** : $0{,}02 \div 0{,}02 = 1$. Demain, la variance est trois fois plus haute que la normale.
2. **Durée** : $a + b = 0{,}98$, soit une demi-vie de $\ln 0{,}5 \div \ln 0{,}98 \approx 34$ jours.
3. **Dans 34 jours** : l'écart passe de 2 à 1, la variance prévue est proche de 2.
4. **Volatilité annuelle** : $\sqrt{252 \times 3} \approx 27{,}5$ % au rythme de demain, contre 15,9 % en temps normal.
:::

:::attention
Le modèle réagit après un choc, il ne l'annonce pas. Il traite une hausse et une baisse de la même façon, alors que les baisses agitent davantage le marché des actions. Des versions asymétriques corrigent ce défaut.
:::

**Ton tour.** Note chaque soir la variation d'un indice pendant trois semaines. Entoure les cinq plus grandes, en oubliant le signe. Sont-elles proches les unes des autres ?

## Récapitulatif {#S8}

:::resume
- L'ampleur a de la mémoire, le sens presque pas.
- GARCH : plancher, nouvelle, mémoire.
- Long terme : $\frac{c}{1 - a - b}$.
- Durée d'un choc : $a + b$.
- La prévision rejoint le niveau normal.
- Le modèle suit les chocs, il ne les annonce pas.
:::

:::references
- [mit-18-s096] couvre : la volatilité, les modèles ARCH et GARCH et leur usage en finance ; en anglais.
:::

## Deux files, une foule {#S1}

:::presentation
Trouver la loi d'une somme demandait une intégrale. Ce chapitre résume chaque loi dans une fonction, et cette fonction transforme les sommes en produits. Au passage, tu rencontres la loi de Poisson, celle qui compte les événements rares.
:::

:::objectifs
- Calculer $E(e^{tX})$ pour une loi simple.
- Tirer l'espérance et la variance de ses dérivées en zéro.
- Reconnaître les lois binomiale, de Poisson, exponentielle et normale à leur fonction.
- Trouver la loi d'une somme de variables indépendantes.
- Calculer la moyenne d'un prix log-normal et la variance d'une somme de chocs.
:::

Une pièce équilibrée vaut $0$ ou $1$. $E(2^X) = \frac{1 + 2}{2} = 1{,}5$, alors que $2^{E(X)} = \sqrt{2} \approx 1{,}41$.

## Une loi dans une fonction {#S2}

:::definition id=def-generatrice titre="Fonction génératrice des moments"
La fonction génératrice de $X$ est $M(t) = E(e^{tX})$, pour tous les $t$ où cette moyenne est finie. Si $X$ prend les valeurs $x_i$ avec les probabilités $p_i$, alors $M(t)$ est la somme des $p_i e^{t x_i}$.
:::

Toujours, $M(0) = 1$. Et comme $e^{X \ln 2} = 2^X$, on a $M(\ln 2) = E(2^X)$.

:::propriete id=prop-unicite titre="Une fonction, une loi (admis)"
Si deux variables ont la même fonction génératrice, finie sur un intervalle ouvert contenant $0$, elles ont la même loi.
:::

:::exemple titre="Lire une loi"
$M(t) = 0{,}2 + 0{,}5e^{2t} + 0{,}3e^{4t}$.

--- solution ---

1. $M(0) = 0{,}2 + 0{,}5 + 0{,}3 = 1$ : les poids sont positifs, tout va bien.
2. $X$ vaut $0$, $2$ ou $4$, avec les probabilités $0{,}2$, $0{,}5$ et $0{,}3$.
3. $E(X) = 0{,}5 \times 2 + 0{,}3 \times 4 = 2{,}2$.
:::

:::point id=P1 type=nombre reponse="4.5"
$X$ vaut $0$ ou $3$, avec les mêmes chances. Que vaut $E(2^X)$ ?
:::

## La pente en zéro {#S3}

:::propriete id=prop-moments titre="Les moments"
Si $M$ est finie autour de $0$, alors $M'(0) = E(X)$ et $M''(0) = E(X^2)$. Donc la variance vaut $M''(0) - M'(0)^2$.
:::

:::demonstration de=prop-moments
Pour un nombre fini de valeurs : $M'(t)$ est la somme des $p_i x_i e^{t x_i}$, et $M''(t)$ celle des $p_i x_i^2 e^{t x_i}$. En $t = 0$, chaque exponentielle vaut $1$ : il reste $E(X)$ et $E(X^2)$. Le cas général est admis.
:::

:::propriete id=prop-log titre="Le raccourci du logarithme"
Soit $K(t) = \ln M(t)$. Alors $K'(0) = E(X)$ et $K''(0)$ est la variance de $X$.
:::

:::demonstration de=prop-log
$K' = \frac{M'}{M}$, donc $K'(0) = E(X)$ car $M(0) = 1$. Ensuite $K'' = \frac{M''M - M'^2}{M^2}$, et $K''(0) = E(X^2) - E(X)^2$.
:::

:::attention
$M''(0)$ n'est pas la variance : c'est $E(X^2)$. Seul le logarithme donne la variance directement.
:::

:::point id=P2 type=nombre reponse="5"
$M'(0) = 2$ et $M''(0) = 9$. Que vaut la variance ?
:::

## Compter {#S4}

:::propriete id=prop-binomiale titre="Loi binomiale"
Si $X$ compte les succès de $n$ essais indépendants de probabilité $p$, alors $M(t) = (1 - p + pe^t)^n$.
:::

:::definition id=def-poisson titre="Loi de Poisson"
$X$ suit la loi de Poisson de paramètre $\lambda > 0$ si, pour tout entier $k \ge 0$, $P(X = k) = e^{-\lambda}\frac{\lambda^k}{k!}$. Elle décrit le nombre d'événements rares et indépendants : fautes, pannes, clients.
:::

:::propriete id=prop-poisson titre="Fonction de la loi de Poisson"
Si $X$ suit la loi de Poisson de paramètre $\lambda$, alors $M(t) = e^{\lambda(e^t - 1)}$. Son espérance et sa variance valent toutes deux $\lambda$.
:::

:::demonstration de=prop-poisson
$M(t)$ est la somme des $e^{-\lambda}\frac{(\lambda e^t)^k}{k!}$, soit $e^{-\lambda} \times e^{\lambda e^t}$. Son logarithme vaut $\lambda(e^t - 1)$, dont les deux premières dérivées sont $\lambda e^t$ : elles valent $\lambda$ en $0$.
:::

Le lien avec la loi binomiale : avec $n$ essais de probabilité $\frac{\lambda}{n}$, la fonction vaut $\left(1 + \frac{\lambda(e^t - 1)}{n}\right)^n$. Quand $n$ grandit, elle tend vers $e^{\lambda(e^t - 1)}$.

:::exemple titre="Des fautes dans une page"
$500$ mots, $6$ chances sur mille de faute par mot.

--- solution ---

1. Moyenne : $500 \times 0{,}006 = 3$. On prend la loi de Poisson de paramètre $3$.
2. Aucune faute : $e^{-3} \approx 0{,}05$.
3. Une faute : $3e^{-3} \approx 0{,}15$.
:::

## Attendre et mesurer {#S5}

:::propriete id=prop-exponentielle titre="Loi exponentielle"
Si $X$ suit la loi exponentielle de paramètre $\lambda$, alors $M(t) = \frac{\lambda}{\lambda - t}$ pour $t < \lambda$. Pour $t \ge \lambda$, elle est infinie.
:::

:::demonstration de=prop-exponentielle
$E(e^{tX})$ est l'intégrale de $\lambda e^{-(\lambda - t)x}$ sur $[0 \,; +\infty[$. Si $t < \lambda$, elle vaut $\frac{\lambda}{\lambda - t}$. Sinon, la fonction ne décroît pas et l'aire est infinie.
:::

:::propriete id=prop-normale titre="Loi normale"
Si $X$ suit la loi normale d'espérance $\mu$ et d'écart-type $\sigma$, alors $M(t) = e^{\mu t + \frac{\sigma^2 t^2}{2}}$, pour tout $t$.
:::

:::demonstration de=prop-normale
Prenons d'abord $Z$ centrée réduite. Dans l'intégrale, l'exposant $tz - \frac{z^2}{2}$ s'écrit $\frac{t^2}{2} - \frac{(z - t)^2}{2}$. On sort $e^{t^2/2}$ ; il reste l'aire d'une cloche décalée, qui vaut $1$. Puis $X = \mu + \sigma Z$ donne $M(t) = e^{\mu t}e^{\frac{\sigma^2 t^2}{2}}$.
:::

| Loi | Fonction | Silhouette |
|---|---|---|
| binomiale | $(1 - p + pe^t)^n$ | une puissance |
| de Poisson | $e^{\lambda(e^t - 1)}$ | exponentielle dans une exponentielle |
| exponentielle | $\frac{\lambda}{\lambda - t}$ | une fraction |
| normale | $e^{\mu t + \sigma^2 t^2/2}$ | un trinôme dans l'exposant |

:::point id=P3 type=nombre reponse="1.2"
$X$ suit la loi exponentielle de paramètre $12$. Que vaut $E(e^{2X})$ ?
:::

## Une somme devient un produit {#S6}

:::propriete id=prop-somme titre="Somme de variables indépendantes"
Si $X$ et $Y$ sont indépendantes, $M_{X + Y}(t) = M_X(t) \times M_Y(t)$.
:::

:::demonstration de=prop-somme
$E(e^{t(X + Y)}) = E(e^{tX}e^{tY})$. Comme $X$ et $Y$ sont indépendantes, $e^{tX}$ et $e^{tY}$ aussi, et la moyenne du produit est le produit des moyennes.
:::

:::exemple titre="Trois sommes à connaître"
On additionne deux variables indépendantes.

--- solution ---

1. **Poisson** : $e^{\lambda(e^t - 1)} \times e^{\mu(e^t - 1)} = e^{(\lambda + \mu)(e^t - 1)}$. Le total est de Poisson, de paramètre $\lambda + \mu$.
2. **Normales** : les exposants s'ajoutent, donc les espérances et les variances aussi. Le total est normal.
3. **Exponentielles** de même paramètre : $\left(\frac{\lambda}{\lambda - t}\right)^2$. Ce n'est plus une loi exponentielle, mais une loi gamma.
:::

:::attention
Sans indépendance, la règle tombe. Si $Y = X$ suit une loi de Poisson, $X + Y = 2X$ est toujours pair : ce n'est pas une loi de Poisson.
:::

:::point id=P4 type=nombre reponse="13"
$X$ et $Y$ suivent des lois de Poisson indépendantes, de paramètres $4$ et $9$. Quelle est la variance de $X + Y$ ?
:::

## Étirer, décaler, soustraire {#S7}

:::propriete id=prop-affine titre="Transformation affine"
La fonction génératrice de $aX + b$ est $e^{bt}M_X(at)$.
:::

:::demonstration de=prop-affine
$E(e^{t(aX + b)}) = E(e^{bt}e^{(at)X}) = e^{bt}M_X(at)$, car $e^{bt}$ n'est pas au hasard.
:::

:::exemple titre="Une différence"
$X$ et $Y$ suivent des lois de Poisson indépendantes, de paramètres $6$ et $4$. On pose $D = X - Y$.

--- solution ---

1. $M_D(t) = M_X(t)M_Y(-t) = e^{6(e^t - 1) + 4(e^{-t} - 1)}$.
2. En dérivant le logarithme : espérance $6 - 4 = 2$, variance $6 + 4 = 10$.
3. $D$ peut être négative : elle ne suit pas une loi de Poisson.
:::

:::point id=P5 type=nombre reponse="36"
$X$ est normale, de variance $4$. Quelle est la variance de $3X + 1$ ?
:::

## Comme un quant {#S8}

:::propriete id=prop-prix titre="Moyenne d'un prix log-normal"
Si $X$ est normale d'espérance $\mu$ et d'écart-type $\sigma$, alors $E(e^X) = e^{\mu + \frac{\sigma^2}{2}}$.
:::

:::demonstration de=prop-prix
C'est $M(1)$.
:::

:::propriete id=prop-chocs titre="Somme d'un nombre de chocs au hasard"
$N$ suit la loi de Poisson de paramètre $\lambda$, et les chocs ont tous la loi de $J$, le tout indépendant. Le total $S$ a pour espérance $\lambda E(J)$ et pour variance $\lambda E(J^2)$.
:::

:::demonstration de=prop-chocs
Sachant $N = n$, la fonction de $S$ est $M_J(t)^n$. En moyenne sur $N$ : $M_S(t) = e^{\lambda(M_J(t) - 1)}$, par le même calcul que pour la loi de Poisson. Son logarithme $\lambda(M_J(t) - 1)$ a pour dérivées en $0$ : $\lambda E(J)$, puis $\lambda E(J^2)$.
:::

:::exemple titre="Les sinistres d'un assureur (exemple fictif)"
$20$ sinistres par mois en moyenne. Chacun coûte $3$ k€ en moyenne, avec un écart-type de $1$ k€.

--- solution ---

1. Coût moyen : $20 \times 3 = 60$ k€.
2. $E(J^2) = 3^2 + 1^2 = 10$, donc la variance vaut $200$.
3. Écart-type : $\sqrt{200} \approx 14$ k€. Presque tout vient du **nombre** de sinistres.
:::

:::attention
Une loi log-normale a tous ses moments, mais $E(e^{tS})$ est infinie dès que $t > 0$. Avoir des moments ne garantit pas une fonction génératrice.
:::

:::point id=P6 type=nombre reponse="0.06"
$X$ est normale, d'espérance $0{,}04$ et d'écart-type $0{,}2$. $E(e^X) = e^c$. Que vaut $c$ ?
:::

## Récapitulatif {#S9}

:::resume
- $M(t) = E(e^{tX})$, et toujours $M(0) = 1$.
- $M'(0) = E(X)$, $M''(0) = E(X^2)$. Avec $\ln M$, la seconde dérivée donne la variance.
- Quatre silhouettes : puissance, exponentielle double, fraction, trinôme en exposant.
- Loi de Poisson : événements rares, espérance et variance égales à $\lambda$.
- Indépendance : la fonction d'une somme est le produit des fonctions.
- Moyenne d'un prix : $e^{\mu + \sigma^2/2}$. Chocs au hasard : variance $\lambda E(J^2)$.
:::

:::references
- [mit-6-041] couvre : les fonctions génératrices, les sommes de variables indépendantes et la loi de Poisson ; en anglais.
- [bertsekas-tsitsiklis] couvre : les transformées et les sommes d'un nombre aléatoire de variables ; en anglais.
:::

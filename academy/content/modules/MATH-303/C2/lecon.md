## Devine mon nombre {#S1}

:::presentation
La plupart des équations n'ont pas de formule pour leur solution. On s'en approche pas à pas. Ce chapitre construit deux méthodes : la dichotomie, lente et sûre, et celle de Newton, très rapide et parfois perdue. Tu les programmes toutes les deux.
:::

:::objectifs
- Appliquer la dichotomie, et prévoir le nombre de coups.
- L'écrire en Python, avec une condition d'arrêt.
- Faire un pas de Newton à la main.
- Mesurer l'ordre d'une méthode à partir de ses erreurs.
- Reconnaître les situations où Newton échoue.
:::

## Couper en deux {#S2}

:::definition id=def-dichotomie titre="Dichotomie"
On part de $a$ et $b$, où $f$ est continue et change de signe. On calcule $f$ au milieu $m$. Si le signe change entre $a$ et $m$, on garde cette moitié. Sinon, on garde l'autre. Puis on recommence.
:::

:::propriete id=prop-longueur titre="Longueur après n coups"
Après $n$ coups, l'intervalle a pour longueur $\frac{b - a}{2^n}$. Trois décimales de plus coûtent environ dix coups.
:::

:::demonstration de=prop-longueur
Chaque coup garde exactement une moitié : la longueur est multipliée par $\frac{1}{2}$. Après $n$ coups, elle est multipliée par $\frac{1}{2^n}$. Comme $2^{10} = 1\,024$, dix coups divisent la longueur par un peu plus de mille.
:::

:::point id=P1 type=nombre reponse="1"
Un intervalle de longueur 4 est coupé deux fois en deux. Quelle est la longueur restante ?
:::

## Dix lignes de Python {#S3}

:::propriete id=met-dichotomie titre="Le programme"
Il garde deux bouts, $a$ et $b$. À chaque tour, il calcule le milieu $m$. Si $f(a) \times f(m) \leq 0$, le signe change à gauche : $m$ devient le bout droit. Sinon, $m$ devient le bout gauche.
:::

On s'arrête quand la longueur est assez petite, ou après un nombre maximal de tours.

:::point id=P2 type=nombre reponse="7"
On part d'un intervalle de longueur 1. Combien de coups faut-il, au moins, pour passer sous 0,01 ?
:::

## Suivre la tangente {#S4}

:::propriete id=prop-newton titre="Le pas de Newton"
On remplace la courbe par sa tangente en $x$, et l'on prend le point où elle coupe l'axe :
$$x' = x - \frac{f(x)}{f'(x)}$$
:::

:::demonstration de=prop-newton
La tangente en $x$ a pour équation $y = f(x) + f'(x)(t - x)$. Elle coupe l'axe quand $y = 0$, donc quand $t - x = -\frac{f(x)}{f'(x)}$. Il faut que $f'(x)$ ne soit pas nul.
:::

:::point id=P3 type=nombre reponse="2.25"
On cherche $\sqrt{5}$ avec $f(x) = x^2 - 5$. Quel point donne un pas de Newton depuis $x = 2$ ?
:::

## Qui va le plus vite ? {#S5}

:::definition id=def-ordre titre="Ordre de convergence"
Une méthode est d'ordre $q$ si, près de la solution, chaque erreur est à peu près proportionnelle à la précédente élevée à la puissance $q$. La dichotomie est d'ordre 1. Newton est d'ordre 2.
:::

:::propriete id=prop-quadratique titre="Le carré de l'erreur"
Si $f'$ ne s'annule pas en la solution $r$, l'erreur de Newton vérifie, près de $r$ :
$$x' - r \approx \frac{f''(r)}{2 f'(r)} \, (x - r)^2$$
:::

:::demonstration de=prop-quadratique
La formule de Taylor en $x$ donne $0 = f(r) = f(x) + f'(x)(r - x) + \frac{f''(c)}{2}(r - x)^2$, avec $c$ entre $x$ et $r$. On divise par $f'(x)$, et l'on reconnaît le pas de Newton : $x - \frac{f(x)}{f'(x)} - r = \frac{f''(c)}{2 f'(x)}(r - x)^2$. Quand $x$ approche de $r$, $c$ aussi.
:::

:::point id=P4 type=nombre reponse="-6"
L'erreur de Newton vaut $10^{-3}$. Au pas suivant, elle vaut environ 10 à la puissance combien ?
:::

## Quand Newton se perd {#S6}

Trois pannes à connaître. Une pente presque nulle envoie le pas très loin. Certains départs font tourner en rond. Une racine double ralentit la méthode.

:::definition id=def-secante titre="Sécante"
Sans la dérivée, on prend la droite qui passe par les deux derniers points. Son point de coupe avec l'axe est le pas suivant. L'ordre vaut environ 1,6.
:::

:::attention
Un $x$ qui ne bouge plus ne prouve rien. On regarde aussi la valeur de $f(x)$.
:::

:::point id=P5 type=nombre reponse="4"
$f(x) = x^2$ a une racine double en 0. Quel point donne un pas de Newton depuis $x = 8$ ?
:::

## Comme un quant {#S7}

:::exemple titre="Choisir une méthode"
Une obligation verse des coupons pendant dix ans. On connaît son prix, on cherche son taux.

--- solution ---

1. Le prix baisse toujours quand le taux monte : il y a une seule solution.
2. Entre 0 % et 100 %, l'écart de prix change de signe. La dichotomie est donc possible.
3. Pour une seule obligation, elle suffit : 40 coups, une fraction de seconde.
4. Pour cent mille obligations, on passe à Newton, en partant du taux de la veille.
5. Si un pas sort de l'intervalle connu, on revient à la dichotomie pour ce pas.
:::

**Ton tour.** Sans rien relire, écris le programme de dichotomie sur une feuille. Puis ajoute une condition d'arrêt et un nombre maximal de tours.

## Récapitulatif {#S8}

:::resume
- Changement de signe et continuité : une solution existe.
- Dichotomie : longueur divisée par 2 à chaque coup, toujours sûre.
- Newton : $x' = x - \frac{f(x)}{f'(x)}$, décimales doublées.
- Pannes : pente nulle, cycle, racine double.
- En pratique : Newton, avec la dichotomie en secours.
:::

:::references
- [driscoll-braun-fnc] couvre : la recherche de racines, Newton et la sécante ; en anglais.
- [mit-18-330] couvre : les équations non linéaires et la convergence ; en anglais.
:::

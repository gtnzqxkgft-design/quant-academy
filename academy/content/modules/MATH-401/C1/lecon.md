## Une courbe en poussière {#S1}

:::presentation
Riemann coupe l'axe des $x$ en tranches et coince l'aire entre deux totaux. Ce chapitre rappelle sa méthode, montre une fonction très simple sur laquelle elle échoue, puis présente l'idée de Lebesgue : ranger par valeur, et mesurer. Il se termine sur la vraie raison de changer : les limites.
:::

:::objectifs
- Calculer une somme haute, une somme basse et leur écart.
- Montrer que la fonction des fractions n'a pas d'aire au sens de Riemann.
- Intégrer en rangeant par valeur.
- Dire quand une fonction bornée est intégrable au sens de Riemann.
:::

## Couper en largeurs {#S2}

:::definition id=def-riemann titre="Intégrable au sens de Riemann"
Soit $f$ bornée sur un segment. Dans chaque tranche d'un découpage, on prend le plus petit majorant et le plus grand minorant de $f$. On les multiplie par la largeur de la tranche. En additionnant, on obtient la **somme haute** et la **somme basse**. La fonction est **intégrable au sens de Riemann** si l'écart entre les deux peut être rendu plus petit que tout nombre positif. La valeur commune est l'intégrale.
:::

:::propriete id=prop-monotone titre="Une fonction croissante est intégrable"
Si $f$ croît de $g$ à $h$ sur un segment de longueur $l$, coupé en $n$ tranches égales, l'écart entre les deux sommes vaut $\frac{(h - g)\, l}{n}$.
:::

:::demonstration de=prop-monotone
Dans chaque tranche, le haut est la valeur au bord droit, le bas est la valeur au bord gauche. Le bord droit d'une tranche est le bord gauche de la suivante. En additionnant les différences, tout s'annule, sauf la dernière valeur et la première : il reste $h - g$. On multiplie par la largeur commune, $\frac{l}{n}$. Quand $n$ grandit, l'écart tend vers 0.
:::

:::point id=P1 type=nombre reponse="0.1"
$f(x) = x$ sur $[0 ; 1]$, coupé en 10 tranches égales. Quel est l'écart entre la somme haute et la somme basse ?
:::

## La fonction des fractions {#S3}

:::definition id=def-dirichlet titre="La fonction D"
La fonction $D$ vaut 1 si $x$ est un nombre rationnel, c'est-à-dire une fraction de deux entiers. Elle vaut 0 sinon. On l'appelle aussi **fonction de Dirichlet**.
:::

:::propriete id=prop-dirichlet titre="D n'est pas intégrable au sens de Riemann"
Pour tout découpage de $[0 ; 1]$, la somme haute de $D$ vaut 1 et sa somme basse vaut 0.
:::

:::demonstration de=prop-dirichlet
Prenons une tranche, même très étroite. Elle contient un rationnel : le plus haut de $D$ y vaut 1. Elle contient un irrationnel : le plus bas y vaut 0. La somme haute est donc la somme des largeurs, soit 1. La somme basse est nulle. L'écart vaut 1, quel que soit le découpage.
:::

:::attention
Un programme qui évalue $D$ sur une grille de points trouve 1 partout : un nombre de la machine a un nombre fini de chiffres, donc c'est un rationnel. L'expérience numérique donne ici une réponse fausse, avec beaucoup d'assurance.
:::

:::point id=P2 type=nombre reponse="8"
Une fonction vaut 4 aux fractions et 1 ailleurs, sur $[0 ; 2]$. Que vaut sa somme haute ?
:::

## Couper en hauteurs {#S4}

:::definition id=def-idee-lebesgue titre="L'idée de Lebesgue"
On coupe l'axe des **valeurs** en étages. Pour chaque étage, on **mesure** l'ensemble des $x$ où la fonction s'y trouve. On multiplie la hauteur de l'étage par cette mesure, et l'on additionne.
:::

:::exemple titre="Une fonction en escalier"
$f$ vaut 2 sur $[0 ; 1[$, 5 sur $[1 ; 3[$, 2 sur $[3 ; 4[$ et 0 sur $[4 ; 6]$. Calculer son intégrale par valeurs.

--- solution ---

La valeur 2 est prise sur une longueur $1 + 1 = 2$. La valeur 5, sur une longueur de 2. L'intégrale vaut $2 \times 2 + 5 \times 2 = 14$.
:::

:::exemple titre="La fonction D, enfin"
Que donne ce calcul pour $D$ sur $[0 ; 1]$ ?

--- solution ---

$D$ vaut 1 sur l'ensemble des rationnels, et 0 ailleurs. Le chapitre 2 montrera que les rationnels ont une longueur nulle. L'intégrale vaut donc $1 \times 0 + 0 \times 1 = 0$.
:::

:::attention
Cette méthode demande de savoir mesurer des ensembles qui ne sont pas des segments. C'est le prix à payer, et c'est l'objet du chapitre 2.
:::

:::point id=P3 type=nombre reponse="2.9"
Une fonction vaut 3 sur un ensemble de longueur 0,5, vaut 7 sur un ensemble de longueur 0,2, et 0 ailleurs. Quelle est son intégrale ?
:::

## Quand la limite sort du cadre {#S5}

:::exemple titre="Une suite qui va vers D"
On numérote les rationnels de $[0 ; 1]$. Soit $f_n$ la fonction qui vaut 1 aux $n$ premiers, et 0 ailleurs. Que deviennent les aires ?

--- solution ---

$f_n$ ne vaut 1 qu'en $n$ points. Avec $m$ tranches, sa somme haute est au plus $\frac{2n}{m}$ : son aire est 0. En chaque point, $f_n(x)$ tend vers $D(x)$. Toutes les $f_n$ sont intégrables au sens de Riemann, et leur limite ne l'est pas.
:::

:::propriete id=prop-critere titre="Critère de Lebesgue"
Une fonction bornée sur un segment est intégrable au sens de Riemann exactement quand l'ensemble des points où elle n'est **pas continue** a une longueur nulle. Nous admettons ce résultat.
:::

:::exemple titre="La fonction en pointes"
$t(x)$ vaut $\frac{1}{q}$ si $x = \frac{p}{q}$ est une fraction simplifiée, et 0 sinon. Est-elle intégrable sur $[0 ; 1]$ ?

--- solution ---

Pour toute hauteur $\frac{1}{m}$, il n'y a qu'un nombre fini de points où $t$ est au moins aussi haute. Près d'un irrationnel, $t$ devient donc aussi petite que l'on veut : elle y est continue. Elle ne saute qu'aux rationnels, qui ont une longueur nulle. Elle est intégrable, et son intégrale vaut 0.
:::

:::python
```python
def pointes(m):
    vus = set()
    for q in range(1, m + 1):
        for p in range(q + 1):
            vus.add(p / q)
    return len(vus)

for m in (2, 3, 5, 10):
    print(m, pointes(m))
```
```sortie
2 3
3 5
5 11
10 33
```
:::

:::point id=P4 type=nombre reponse="0.06"
Une fonction vaut 1 en trois points de $[0 ; 1]$, et 0 ailleurs. On coupe en 100 tranches égales. Combien vaut sa somme haute, au plus ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« Riemann ou Lebesgue ? »"
On te demande : « Les deux intégrales donnent le même résultat pour toutes les fonctions du lycée. Pourquoi en apprendre une seconde ? »

--- solution ---

« Pour trois raisons. Elle s'applique à plus de fonctions, comme celle des rationnels. Elle donne des règles simples pour échanger une limite et une intégrale, que l'on verra au chapitre 4. Et elle ne demande qu'une chose à l'espace de départ : savoir mesurer ses parties. On peut donc intégrer sur un ensemble de tirages au sort, et cela s'appelle une espérance. »
:::

## Récapitulatif {#S7}

:::resume
- Riemann : haut et bas doivent se rejoindre.
- La fonction $D$ garde un écart de 1.
- Lebesgue : valeur fois mesure.
- Une limite de fonctions intégrables peut ne pas l'être.
- Critère : des discontinuités de longueur nulle.
:::

:::references
- [lebesgue-1901] couvre : la première présentation de l'idée.
- [mit-18-125] couvre : la comparaison entre les deux intégrales, séances 1 à 3.
:::

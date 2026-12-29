## « Prouve-le-moi » {#S1}

:::presentation
Trouver un bon plan ne suffit pas : il faut prouver que personne ne fera mieux. Ce chapitre reprend les conditions KKT avec des égalités et des limites ensemble, dit quand on peut leur faire confiance, puis construit le problème dual, qui fournit la preuve.
:::

:::objectifs
- Résoudre un problème avec une égalité et des limites.
- Dire quand les conditions KKT suffisent.
- Construire une borne avec une amende.
- Lire le problème dual d'un mélange, et ses prix.
:::

## Des murs et un rail {#S2}

:::propriete id=prop-kkt-mixte titre="Conditions KKT, contraintes mixtes"
On minimise $f$, avec des égalités $h_j = 0$ et des limites $g_i \leq 0$. Si la zone permise a de la marge, ou si toutes les contraintes sont linéaires, alors au minimum il existe des nombres $\mu_j$ et $\lambda_i$ tels que :

1. $\nabla f + \sum \mu_j \nabla h_j + \sum \lambda_i \nabla g_i = 0$ ;
2. toutes les contraintes sont respectées ;
3. $\lambda_i \geq 0$, tandis que $\mu_j$ a n'importe quel signe ;
4. $\lambda_i g_i = 0$ : la limite est touchée, ou son prix est nul.
:::

:::exemple titre="Une égalité et une limite"
Minimiser $x^2 + y^2 + z^2$ avec $x + y + z = 9$ et $z \leq 2$.

--- solution ---

Sans la limite, chaque variable vaut 3, et $z = 3$ est interdit. On fixe $z = 2$ : il reste 7, donc $x = y = 3{,}5$. Alors $\mu = -7$, et $\lambda = 7 - 4 = 3$, positif. Le contrôle est réussi.
:::

:::point id=P1 type=nombre reponse="2"
On cherche le point le plus proche de $(4 \,; 2)$ avec $x + y \leq 4$. Que vaut $\lambda$ ?
:::

## Quand peut-on faire confiance ? {#S3}

:::definition id=def-slater titre="Condition de Slater"
Un problème convexe vérifie la condition de Slater s'il existe un point qui respecte les égalités, et **strictement** toutes les limites.
:::

:::propriete id=prop-suffisant titre="Le cas convexe"
Si $f$ et les $g_i$ sont convexes, et si les $h_j$ sont linéaires, alors tout point qui vérifie les conditions KKT est un minimum sur **toute** la zone permise. Si la condition de Slater est vraie, tout minimum vérifie ces conditions.
:::

:::demonstration de=prop-suffisant
Notons $L = f + \sum \mu_j h_j + \sum \lambda_i g_i$, avec les multiplicateurs trouvés. $L$ est convexe, et son gradient est nul au point $a$ : donc $L(x) \geq L(a) = f(a)$ pour tout $x$. Si $x$ est permis, $h_j(x) = 0$ et $\lambda_i g_i(x) \leq 0$, donc $f(x) \geq L(x) \geq f(a)$.
:::

:::point id=P2 type=nombre reponse="-9"
On minimise $-x^2$ entre $-3$ et 2. Quelle est la plus petite valeur ?
:::

## Une amende à la place du mur {#S4}

:::propriete id=prop-dualite titre="La fonction duale"
Pour des amendes $\lambda_i \geq 0$, on pose $d(\lambda, \mu)$, le minimum de $f + \sum \mu_j h_j + \sum \lambda_i g_i$ sur **tous** les points. Alors $d(\lambda, \mu)$ ne dépasse pas le vrai minimum : c'est la **dualité faible**. Dans un problème convexe avec la condition de Slater, la meilleure borne est égale au vrai minimum : c'est la **dualité forte**.
:::

L'écart entre un plan et une borne s'appelle le **saut de dualité**. Il dit de combien, au plus, le plan peut encore être amélioré.

:::point id=P3 type=nombre reponse="8"
Pour minimiser $x^2$ avec $x \geq 3$, l'amende $\lambda$ donne la borne $3\lambda - \frac{\lambda^2}{4}$. Que vaut cette borne pour $\lambda = 4$ ?
:::

## Le problème d'en face {#S5}

| Problème de l'éleveur | Problème du vendeur |
|---|---|
| Quantités d'aliments | Prix des besoins |
| Minimiser le coût | Maximiser la recette |
| Une contrainte par besoin | Une contrainte par aliment |
| Tableau $A$ | Tableau $A^{T}$ |

Si une contrainte de l'éleveur est dormante, son prix chez le vendeur est nul.

:::point id=P4 type=nombre reponse="22.5" unite="€" tolerance="0.01"
Une protéine vaut 1,50 €, une énergie 0,50 €. Combien coûtent 10 protéines et 15 énergies ?
:::

## Comme un quant {#S6}

:::exemple titre="La question d'entretien"
« Votre optimiseur annonce qu'il a fini. Pourquoi le croirais-je ? » (exemple fictif)

--- solution ---

1. **Le plan.** Il respecte toutes les limites : cela se vérifie en les relisant.
2. **La borne.** Le problème dual donne un plancher : cela se vérifie par une addition.
3. **L'écart.** Les deux nombres sont égaux, à un millième d'euro près. Il n'y a plus rien à gagner.
4. **La réserve.** Cette preuve vaut pour les nombres que je lui ai donnés. Si les rendements prévus sont faux, le meilleur plan l'est aussi.
:::

**Ton tour.** Choisis un achat de cette semaine, et écris une phrase certaine : « je ne pouvais pas payer moins de…, parce que… ».

## Récapitulatif {#S7}

:::resume
- Égalité : signe libre. Limite : positif ou nul. Dormante : nul.
- Convexe : un point KKT est le meilleur partout.
- Amende positive : une borne certaine.
- Plan et borne égaux : preuve terminée.
- Dual : un prix par contrainte, le même tableau tourné.
:::

:::references
- [mit-18-02] couvre : les multiplicateurs de Lagrange, point de départ du chapitre ; en anglais.
- [mit-18-06] couvre : les systèmes linéaires et la transposée ; en anglais.
:::

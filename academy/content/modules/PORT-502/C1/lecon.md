## Deux sœurs, 10 000 € {#S1}

:::presentation
Avant de choisir une action, un gérant décide combien d'argent va dans chaque grande poche. Cette décision, l'**allocation stratégique**, fixe l'essentiel du risque. Elle ne part pas des marchés : elle part de la personne.
:::

:::objectifs
- Traduire les besoins d'un investisseur en contraintes chiffrées.
- Construire un portefeuille de référence et mesurer sa perte en crise.
- Dire ce que la durée change, et ce qu'elle ne change pas.
- Distinguer le plan, le pari et le retour au plan.
:::

:::attention
Toutes les personnes et tous les rendements de ce chapitre sont fictifs. Ce n'est pas un conseil de placement.
:::

## Écouter avant de placer {#S2}

:::definition id=def-politique titre="Politique d'investissement"
Un document écrit avec le client, avant d'investir. Il contient l'objectif, l'**horizon** (la date où l'argent servira), la **liquidité** (ce qui doit rester disponible), la **perte supportable**, les parts cibles et la règle pour y revenir.
:::

On distingue le **goût** du risque, qui se dit, et la **capacité** à perdre, qui se calcule : revenus, réserve, dépenses à venir. On suit la plus petite des deux.

Si les actions perdent une part $c$ en crise et que le reste ne bouge pas, une perte maximale $\ell$ impose une part d'actions d'au plus $\ell \div c$.

:::point id=P1 type=nombre reponse="30" unite=%
Perte maximale : 12 %. En crise, les actions perdent 40 % et le reste ne bouge pas. Part maximale d'actions, en % ?
:::

## Remplir les poches {#S3}

:::definition id=def-reference titre="Portefeuille de référence"
Les parts cibles $w_1, \dots, w_n$ de chaque classe d'actifs, dont la somme vaut 1. Rendement attendu : $\sum w_i\, m_i$, où $m_i$ est le rendement attendu de la classe $i$.
:::

:::exemple titre="Lire un 50/40/10"
Actions, obligations, liquidités. Rendements attendus : 6 %, 3 % et 1 %. En crise : −40 %, +5 % et 0 %.

--- solution ---

Attendu : $0{,}5 \times 6 + 0{,}4 \times 3 + 0{,}1 \times 1 = 4{,}3$ %. En crise : $-20 + 2 + 0 = -18$ %. Les obligations n'ont pas toujours monté pendant les crises : on teste aussi le cas où elles baissent.
:::

:::point id=P2 type=nombre reponse="6.2" unite=%
55 % d'actions à 8 % attendus, 45 % d'obligations à 4 %. Rendement attendu du portefeuille, en % ?
:::

## Le temps devant soi {#S4}

:::propriete id=prop-horizon titre="La moyenne va plus vite que les secousses"
Avec $T$ années indépendantes de moyenne $m$ et d'écart type $s$, la somme des rendements a pour moyenne $T m$ et pour écart type $s \sqrt{T}$. Leur rapport vaut $\dfrac{m}{s} \sqrt{T}$.
:::

:::demonstration de=prop-horizon
Les moyennes s'additionnent : $T m$. Les années étant indépendantes, les variances s'additionnent aussi : $T s^2$. L'écart type est la racine, $s \sqrt{T}$. Le rapport vaut $\dfrac{T m}{s \sqrt{T}} = \dfrac{m}{s} \sqrt{T}$.
:::

Avec $m = 6$ % et $s = 20$ %, une loi normale donne environ 38 % de risque de perte sur un an, et environ 7 % sur 25 ans. Deux limites : les années ne sont pas vraiment indépendantes, et l'écart entre les résultats possibles, lui, continue de grandir.

:::point id=P3 type=nombre reponse="42" unite=%
Écart type d'une année : 14 %. Écart type cumulé sur 9 années indépendantes, en % ?
:::

## Le plan et les paris {#S5}

:::definition id=def-tactique titre="Stratégique, tactique, rééquilibrage"
**Stratégique** : fixer la cible, pour des années. **Tactique** : s'en écarter exprès, pour quelques mois. **Rééquilibrage** : y revenir quand les marchés ont fait dériver les parts.
:::

Un écart de $d$ points vers les actions rapporte $d \times (r_a - r_o)$ : la différence entre le rendement des actions et celui des obligations. On le juge contre le plan, jamais contre zéro.

:::point id=P4 type=nombre reponse="140" unite=€
640 € d'actions et 360 € d'obligations. Cible : moitié-moitié. Combien d'actions vendre, en € ?
:::

## Comme en entretien {#S6}

:::exemple titre="« J'ai 50 000 €, que dois-je en faire ? »"
La question piège des entretiens en banque privée.

--- solution ---

Je ne cite aucun produit. Je demande d'abord quand l'argent servira, ce qui doit rester disponible, quels sont les revenus et les dettes, et quelle perte serait grave. Je mets de côté l'argent des prochaines années. Je propose ensuite des parts, avec leur perte en crise écrite en euros. Les fonds viennent en dernier.
:::

## Récapitulatif {#S7}

:::resume
- D'abord la personne : horizon, liquidité, perte supportable.
- Les parts des poches fixent l'essentiel du risque.
- Le temps rend la perte plus rare, pas plus petite.
- Plan, pari, retour au plan : trois décisions différentes.
:::

:::references
- [cfa-programme] couvre : place de l'allocation d'actifs dans la gestion de portefeuille ; en anglais.
- [bkm-investments] couvre : allocation d'actifs ; ouvrage non ouvert.
- [openstax-finance] couvre : rendement et risque d'un portefeuille ; en anglais.
:::

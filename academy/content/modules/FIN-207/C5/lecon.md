## Mille avec quatre cents {#S1}

:::presentation
Un fonds achète une société avec un peu d'argent à lui et beaucoup de dette. La société rembourse cette dette, année après année. Puis le fonds la revend. Ce chapitre apprend à compter ce qu'il gagne, et surtout à dire d'où vient ce gain.
:::

:::objectifs
- Calculer un effet de levier, dans les deux sens.
- Calculer un multiple de la mise et un rendement annuel.
- Séparer la dette remboursée, la croissance de l'EBITDA et la hausse du multiple.
- Dire ce qui se passe quand l'EBITDA stagne ou baisse.
:::

Ostrélis et Garance Outillage sont des sociétés fictives. Les frais de l'opération sont laissés de côté.

:::definition id=def-levier titre="Effet de levier"
On achète un bien de valeur $V$ avec une mise $M$ et une dette $D = V - M$. Si la valeur varie de $x$ %, et avant intérêts, la mise varie de $\frac{V}{M} \times x$ %. Plus la mise est petite, plus le mouvement est grand, à la hausse comme à la baisse.
:::

## La société rembourse {#S2}

:::definition id=def-lbo titre="LBO"
Rachat d'une société financé en grande partie par une dette, que la société achetée rembourse avec sa propre trésorerie. Ce qui reste chaque année pour rembourser : EBITDA, moins impôts, moins investissements, moins hausse du BFR, moins intérêts.
:::

:::point id=P1 type=nombre reponse="5"
Une société a $450$ M€ de dette et $90$ M€ d'EBITDA. Combien de fois son EBITDA la dette représente-t-elle ?
:::

## Combien de fois la mise ? {#S3}

:::definition id=def-multiple titre="Multiple de la mise"
$$\text{multiple} = \frac{\text{prix de vente} - \text{dette restante}}{\text{mise de départ}}.$$
Il ne dit rien de la durée.
:::

:::point id=P2 type=nombre reponse="3"
Une société est vendue $900$ M€, avec $300$ M€ de dette. Le fonds avait mis $200$ M€. Quel est le multiple de la mise ?
:::

:::propriete id=prop-rendement titre="Rendement annuel"
Sans aucun versement intermédiaire, une mise multipliée par $m$ en $n$ années a un rendement annuel de $m^{1/n} - 1$.
:::

:::demonstration de=prop-rendement
Avec un rendement $r$ par an, la mise est multipliée par $(1 + r)$ chaque année, donc par $(1 + r)^n$ en $n$ années. On cherche $r$ tel que $(1 + r)^n = m$, soit $1 + r = m^{1/n}$.
:::

Pour Ostrélis : $2{,}5^{1/5} - 1 \approx 20{,}1$ % par an.

:::point id=P3 type=nombre reponse="10" unite="%"
Une mise est multipliée par $1{,}21$ en deux ans. Quel est le rendement annuel, en % ?
:::

## Démonter le gain {#S4}

:::propriete id=prop-origine titre="Trois sources de gain"
Notons $E_0$ et $E_1$ l'EBITDA à l'achat et à la vente, $k_0$ et $k_1$ les multiples, $D_0$ et $D_1$ les dettes. Le gain du fonds vaut
$$(D_0 - D_1) + (E_1 - E_0)k_0 + (k_1 - k_0)E_1.$$
:::

:::demonstration de=prop-origine
Le fonds met $E_0k_0 - D_0$ et reçoit $E_1k_1 - D_1$. Son gain est donc $(D_0 - D_1) + E_1k_1 - E_0k_0$. On ajoute et on retire $E_1k_0$ : $E_1k_1 - E_0k_0 = (E_1 - E_0)k_0 + (k_1 - k_0)E_1$.
:::

:::attention
Le partage entre croissance et multiple dépend d'une convention : ici, la croissance est comptée au multiple d'achat. Une autre convention déplace quelques millions d'une marche à l'autre, sans changer le total.
:::

:::point id=P4 type=nombre reponse="180" unite="M€"
La dette passe de $500$ à $320$ M€ entre l'achat et la vente. Combien ce remboursement ajoute-t-il au gain du fonds, en M€ ?
:::

## Et si ça tourne mal ? {#S5}

:::definition id=def-covenant titre="Covenant"
Limite écrite dans un contrat de prêt, par exemple une dette inférieure à cinq fois l'EBITDA. Si elle est dépassée, les prêteurs peuvent exiger de renégocier, même quand tous les intérêts ont été payés.
:::

## Comme en entretien {#S6}

:::finance sans_donnees="société fictive, pour montrer le geste"
« Faites-moi un LBO sur une feuille » est un exercice courant en entretien de banque d'affaires ou de fonds. On attend trois choses : la mise, ce qui revient, et un rendement annuel approché de tête. La règle de $72$ aide : une somme double en à peu près $\frac{72}{r}$ années, à $r$ % par an.
:::

:::resume
- Levier : la mise bouge plus que la valeur, dans les deux sens.
- La société achetée rembourse la dette avec sa trésorerie.
- Multiple de la mise : prix moins dette restante, divisé par la mise.
- Rendement annuel : $m^{1/n} - 1$, jamais le gain divisé par les années.
- Gain : dette remboursée, EBITDA en plus, multiple en plus.
:::

:::references
- [macabacus-lbo] couvre : un rachat avec dette, pas à pas ; en anglais.
- [vernimmen-operations] couvre : des notes sur de vraies opérations financières.
:::

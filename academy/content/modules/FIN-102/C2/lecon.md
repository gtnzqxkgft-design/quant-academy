## De la vente à la marge brute {#S1}

:::presentation
« On baisse les prix de cinq pour cent, les clients seront contents. » Pour répondre à cette phrase, il faut savoir où part chaque euro de vente. Le compte de résultat raconte exactement cela : on part de tout ce qui a été vendu dans l'année, on retire une charge après l'autre, et l'on regarde ce qui reste. Ce chapitre t'apprend à descendre cette cascade sans te tromper d'étage, à comparer deux entreprises de tailles différentes et à chiffrer en une minute l'effet d'un prix ou d'un volume.
:::

:::objectifs
- Calculer une marge brute à partir de ce qui a été **vendu**, hors taxes.
- Calculer un EBE, et dire en quoi il ressemble à l'EBITDA sans lui être égal.
- Descendre des ventes au résultat net dans le bon ordre, impôt compris.
- Comparer deux marges en points et en pour-cent.
- Chiffrer l'effet d'un prix ou d'un volume sur le résultat.
:::

:::definition id=def-ventes titre="Chiffre d'affaires"
Le **chiffre d'affaires**, ou les **ventes**, est ce que l'entreprise a livré à ses clients pendant l'année, **hors taxes**. La TVA encaissée n'en fait pas partie : elle repart à l'État.
:::

Un prix toutes taxes comprises vaut $1{,}2$ fois le prix hors taxes quand le taux de TVA est de $20$ %. Pour $1\,200$ € payés, la vente est donc de $\dfrac{1\,200}{1{,}2} = 1\,000$ €. Une vente compte le jour de la livraison, pas le jour de la commande, ni le jour du paiement.

:::definition id=def-marge titre="Marge brute"
La **marge brute** est ce qui reste des ventes une fois payé le prix d'achat de ce qui a été vendu :
$$\begin{aligned}& \text{marge brute} = \text{ventes} \\ & - \text{coût d'achat des marchandises} \\ & \quad \text{vendues}.\end{aligned}$$
:::

:::propriete id=prop-cout titre="Le coût de ce qui a été vendu"
$$\begin{aligned}\text{coût vendu} = {} & \text{achats} \\ & - \text{hausse du stock}.\end{aligned}$$
:::

:::demonstration de=prop-cout
**Idée.** Un stock se comporte comme un réservoir : rien ne se perd.

1. Ce que l'on avait au début, plus ce que l'on achète, se partage entre ce qui part et ce qui reste : $\text{stock initial} + \text{achats} = \text{coût vendu} + \text{stock final}$.
2. On isole le coût vendu : $\text{coût vendu} = \text{achats} - (\text{stock final} - \text{stock initial})$.
3. La parenthèse est la hausse du stock. Si le stock a baissé, elle est négative et le coût dépasse les achats.
:::

:::exemple titre="Cadrelune en 2025"
Cadrelune (exemple fictif), grossiste en pièces et outillage de vélo, a vendu pour $6\,600$ milliers d'euros (k€), acheté pour $4\,405$, et son stock est passé de $700$ à $980$. Quelle est sa marge brute ?

--- solution ---

1. Hausse du stock : $980 - 700 = 280$.
2. Coût de ce qui a été vendu : $4\,405 - 280 = 4\,125$.
3. Marge brute : $6\,600 - 4\,125 = 2\,475$ k€.
:::

:::attention
Acheté n'est pas vendu. Les pièces encore dans l'entrepôt ne sont pas une charge de l'année : elles sont au bilan, dans le stock.
:::

:::point id=P1 type=nombre reponse="325" unite="k€"
Un magasin de meubles (exemple fictif, en k€) vend pour $900$ et achète pour $610$. Son stock passe de $120$ à $155$. Quelle est sa marge brute, en k€ ?
:::

## De la marge brute à l'EBE {#S2}

La marge brute paie tout le reste. Une agence de traduction n'achète rien à revendre : elle garde $100$ % de ses ventes en marge brute, et peut pourtant perdre de l'argent si ses traducteurs coûtent trop cher.

:::definition id=def-ebe titre="EBE, excédent brut d'exploitation"
$$\begin{aligned}\text{EBE} = {} & \text{marge brute} - \text{charges externes} \\ & - \text{impôts et taxes} \\ & - \text{charges de personnel}.\end{aligned}$$
Les **charges externes** sont les services achetés à d'autres entreprises : loyer, transport, énergie, entretien. Les **charges de personnel** sont les salaires et les cotisations. L'impôt sur les bénéfices n'est pas dans « impôts et taxes » : il vient tout en bas.
:::

L'EBE mesure ce que le métier dégage, avant trois choses qui ne dépendent pas de lui : l'usure du matériel, la façon de financer l'entreprise et l'impôt sur les bénéfices. C'est pourquoi un prêteur ou un acheteur le regarde en premier.

:::definition id=def-ebitda titre="EBITDA"
L'**EBITDA** est un sigle anglais : résultat avant intérêts, impôts, dotations aux amortissements et dépréciations. On le calcule en remontant : résultat d'exploitation $+$ dotations. Il est proche de l'EBE, mais ce n'est **pas une ligne normalisée** : chaque société écrit sa définition. Les écarts viennent le plus souvent des provisions, de charges dites exceptionnelles ou du traitement des loyers.
:::

Le résultat d'exploitation a aussi son sigle anglais, EBIT : résultat avant intérêts et impôts.

:::exemple titre="Un calcul à corriger"
Un collègue écrit (exemple fictif, en k€) : marge brute $900$, moins loyers et services $140$, moins personnel $485$, moins intérêts $30$, moins impôts et taxes $20$, donc EBE $225$. Que corriges-tu ?

--- solution ---

1. Les soustractions sont justes : $900 - 140 - 485 - 30 - 20 = 225$.
2. Les intérêts dépendent des emprunts, pas du métier : ils se retirent après l'EBE.
3. EBE corrigé : $225 + 30 = 255$ k€.
:::

:::point id=P2 type=nombre reponse="113" unite="k€"
Une agence d'événements (exemple fictif, en k€) : marge brute $540$, charges externes $150$, impôts et taxes $12$, personnel $265$, dotations aux amortissements $40$, intérêts $8$. Quel est son EBE, en k€ ?
:::

## De l'EBE au résultat net {#S3}

:::propriete id=prop-cascade titre="De l'EBE au résultat net"
Pour une entreprise bénéficiaire imposée au taux $t$,
$$\begin{aligned}\text{résultat net} = {} & (1 - t) \times (\text{EBE} \\ & - \text{dotations} - \text{intérêts}).\end{aligned}$$
:::

:::demonstration de=prop-cascade
**Idée.** Descendre marche par marche, sans en sauter une.

1. $\text{résultat d'exploitation} = \text{EBE} - \text{dotations}$ : on compte l'usure du matériel.
2. $\text{résultat avant impôt} = \text{résultat d'exploitation} - \text{intérêts}$ : on paie le prix des emprunts.
3. L'impôt vaut $t$ fois ce résultat avant impôt. Il reste donc $(1 - t)$ fois ce résultat.
:::

Voici la cascade complète de Cadrelune (exemple fictif), en k€.

| Compte de résultat (k€) | 2024 | 2025 |
|---|--:|--:|
| Chiffre d'affaires, hors taxes | $5\,400$ | $6\,600$ |
| − Coût des marchandises vendues | $3\,294$ | $4\,125$ |
| **= Marge brute** | $2\,106$ | $2\,475$ |
| − Charges externes | $700$ | $815$ |
| − Impôts et taxes | $34$ | $40$ |
| − Charges de personnel | $912$ | $1\,020$ |
| **= EBE** | $460$ | $600$ |
| − Dotations aux amortissements | $120$ | $180$ |
| **= Résultat d'exploitation** | $340$ | $420$ |
| − Charges d'intérêts | $24$ | $40$ |
| **= Résultat avant impôt** | $316$ | $380$ |
| − Impôt sur les sociétés | $79$ | $95$ |
| **= Résultat net** | $237$ | $285$ |

:::attention
Pas de bénéfice, pas d'impôt. Une société qui perd $80$ k€ avant impôt perd $80$ k€ après : en général, personne ne lui rend un quart de sa perte. Sous des règles précises, cette perte pourra réduire l'impôt d'années meilleures.
:::

Une société peut ajouter, entre le résultat d'exploitation et l'impôt, une ligne de **résultat exceptionnel**, réservée aux événements majeurs et inhabituels : un incendie, par exemple. Elle entre dans le résultat net, mais on la lit à part, car elle ne reviendra pas l'an prochain.

Quand un résultat baisse, la question utile est : à quel étage la baisse commence-t-elle ? Un fournisseur plus cher touche la marge brute, un loyer plus élevé touche l'EBE, un matériel qui s'use plus vite touche le résultat d'exploitation, un emprunt plus cher touche le résultat avant impôt. Tout ce qui est dessous baisse ensuite.

:::point id=P3 type=nombre reponse="108" unite="k€"
Un transporteur frigorifique (exemple fictif, en k€) : EBE $300$, dotations aux amortissements $130$, intérêts $26$, impôt sur les sociétés de $25$ %. Quel est son résultat net, en k€ ?
:::

## Comparer sans se tromper {#S4}

:::definition id=def-taux titre="Taux de marge"
Un **taux de marge** rapporte un résultat aux **ventes** :
$$\text{taux de marge} = \frac{\text{marge}}{\text{ventes}}.$$
On précise laquelle : taux de marge brute, d'exploitation ou nette. Dans le commerce, certains divisent par le coût d'achat ; dans l'analyse des comptes, on divise par les ventes.
:::

Entre deux taux, l'écart se dit en **points**. De $6$ % à $9$ %, un taux gagne $3$ points ; il a augmenté de $50$ %, car $\dfrac{9}{6} = 1{,}5$. Les deux phrases sont vraies, et elles ne disent pas la même chose.

:::propriete id=prop-remise titre="La remise qui efface tout"
À quantités et charges égales, la remise générale qui ramène le résultat d'exploitation à zéro est égale au taux de marge d'exploitation.
:::

:::demonstration de=prop-remise
**Idée.** Une remise de $x$ % retire $x$ % des ventes, et rien d'autre ne bouge.

1. Soit $V$ les ventes et $R$ le résultat d'exploitation. Après la remise : $R - \dfrac{x}{100} V$.
2. Ce nombre s'annule quand $\dfrac{x}{100} = \dfrac{R}{V}$, le taux de marge d'exploitation.
:::

:::exemple titre="Une remise contre du volume"
Exemple fictif, en k€ : ventes $500$, coût des marchandises $300$, autres charges $160$, résultat d'exploitation $40$. On accorde $2$ % de remise et l'on vend $6$ % de quantités en plus. Est-ce une bonne affaire ?

--- solution ---

1. Le coût suit les quantités : $300 \times 1{,}06 = 318$.
2. Les ventes suivent les quantités et le prix : $500 \times 1{,}06 \times 0{,}98 = 519{,}4$.
3. Résultat : $519{,}4 - 318 - 160 = 41{,}4$ k€. On gagne $1{,}4$ k€ de plus, pour $6$ % de travail en plus : c'est mince.
:::

:::finance faits="is_taux_normal_pct,tva_taux_normal_pct,thermador_ca_2024_keur,thermador_ca_2025_keur,thermador_ca_var_2025_pct,thermador_resultat_operationnel_2025_keur,thermador_marge_operationnelle_2025_pct,thermador_resultat_net_2025_keur,thermador_marge_nette_2025_pct"
En France, le taux normal de l'impôt sur les sociétés est de $25$ % et celui de la TVA de $20$ % (pages officielles lues en décembre 2026). Thermador, société cotée qui distribue du matériel pour le bâtiment, publie ses comptes. Ses ventes passent de $503\,885$ k€ en 2024 à $501\,744$ k€ en 2025, soit $-0{,}42$ %. Son résultat opérationnel, le nom qu'elle donne à cette ligne, est de $59\,445$ k€, soit $11{,}85$ % des ventes ; son résultat net, de $44\,056$ k€, soit $8{,}78$ %. On lit ces comptes pour apprendre, pas pour recommander un achat.
:::

:::point id=P4 type=nombre reponse="0.9" unite="points"
Une imprimerie (exemple fictif) fait $27$ k€ de résultat net sur $750$ k€ de ventes, puis $36$ k€ sur $800$ k€ l'année suivante. De combien de **points** son taux de marge nette a-t-il augmenté ?
:::

## Comme en entretien {#S5}

Une remise, un vol, une baisse des volumes : ces questions se règlent toutes avec la même idée. On cherche quelles lignes suivent les quantités, et lesquelles ne bougent pas.

:::exemple titre="La remise de 5 %"
Cadrelune (exemple fictif) vend pour $6\,600\,000$ € et garde $420\,000$ € de résultat d'exploitation. On propose de baisser tous les prix de $5$ %, à quantités égales. Tu signes ?

--- solution ---

1. **Comment y penser.** Une remise porte sur les ventes, et aucune charge ne baisse avec le prix.
2. $0{,}05 \times 6\,600\,000 = 330\,000$ €. Il reste $420\,000 - 330\,000 = 90\,000$ €.
3. **À voix haute.** « Cinq pour cent de remise, c'est trois cent trente mille euros, soit près de quatre-vingts pour cent de notre résultat d'exploitation. Je refuse la remise générale, et je propose de la réserver aux clients qui s'engagent sur un volume. »
:::

:::exemple titre="Dix pour cent de ventes en moins"
Même entreprise : l'an prochain, les quantités baissent de $10$ %, aux mêmes prix. Seul le coût des marchandises suit. Que devient le résultat d'exploitation ?

--- solution ---

1. **Comment y penser.** On perd $10$ % de la marge brute, pas $10$ % du résultat : les loyers et les salaires restent.
2. $0{,}1 \times 2\,475 = 247{,}5$ k€ de marge en moins. Il reste $420 - 247{,}5 = 172{,}5$ k€.
3. **À voix haute.** « Dix pour cent de ventes en moins font près de soixante pour cent de résultat en moins, parce que les charges fixes ne bougent pas. »
:::

:::resume
- Les ventes se comptent hors taxes, à la livraison. Le coût vendu, c'est les achats moins la hausse du stock.
- Marge brute, EBE, résultat d'exploitation, résultat avant impôt, résultat net : cinq étages, toujours dans cet ordre.
- L'EBE ignore l'usure du matériel, les intérêts et l'impôt sur les bénéfices. L'EBITDA lui ressemble, mais chaque société le définit à sa façon.
- L'impôt se calcule après les intérêts ; pas de bénéfice, pas d'impôt.
- Un taux de marge se rapporte aux ventes. L'écart entre deux taux se dit en points.
- Une remise frappe les ventes entières : elle efface tout le résultat dès qu'elle atteint le taux de marge d'exploitation.
:::

:::references
- [vernimmen] couvre : les soldes du compte de résultat à la française, l'EBE et la lecture des marges.
- [openstax-finance] couvre : le compte de résultat et ses taux de marge ; manuel gratuit, en anglais.
- [thermador-annuel-2025] couvre : les comptes 2025 cités dans la section sur les taux.
- [service-public-taux-is] couvre : les taux de l'impôt sur les sociétés en France.
:::

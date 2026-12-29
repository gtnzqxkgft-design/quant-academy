## Un vieux contrat au fond du tiroir {#S1}

:::presentation
Un swap ne coûte rien le jour de sa signature. Ensuite, sa valeur bouge avec les taux. Ce chapitre donne deux méthodes pour la calculer, puis étend l'idée à deux monnaies.
:::

:::objectifs
- Dire qui gagne et qui perd quand les taux bougent.
- Valoriser un swap de taux avec deux obligations.
- Le valoriser aussi avec les taux à terme, et trouver le même prix.
- Décrire et valoriser un swap de devises simple.
:::

Toutes les entreprises, tous les taux et tous les facteurs de ce chapitre sont inventés. Rien ici n'est un conseil d'achat ou de vente.

## Qui gagne quand les taux bougent ? {#S2}

:::definition id=def-valeur titre="Valeur d'un swap"
La valeur d'un swap est la différence entre ce que tu recevras et ce que tu paieras, le tout ramené à aujourd'hui. Elle est nulle à la signature. Si tu paies le fixe, elle monte quand les taux montent.
:::

:::point id=P1 type=nombre reponse="10000" unite="€"
Tu paies 3 % fixe, sur 1 000 000 €. Un swap neuf serait à 4 %. Combien économises-tu par an ? (exemple fictif)
:::

## Un euro plus tard {#S3}

:::definition id=def-facteur titre="Facteur d'actualisation"
Le facteur d'actualisation $f_n$ est le prix, aujourd'hui, de 1 € reçu dans $n$ années. Avec un taux $z$ par an, $f_n = \frac{1}{(1 + z)^n}$.
:::

:::point id=P2 type=nombre reponse="190" unite="€"
Le facteur à deux ans vaut 0,95. Combien valent aujourd'hui 200 € reçus dans deux ans ?
:::

## Deux obligations {#S4}

:::propriete id=prop-variable titre="Une obligation variable vaut son montant"
Juste après un paiement, une obligation qui rapporte le taux du marché vaut exactement son montant.
:::

:::demonstration de=prop-variable
Sur une année, au taux $z$, elle donnera $1 + z$ pour 1 €. Ramené à aujourd'hui : $(1 + z) \div (1 + z) = 1$. S'il reste plusieurs années, on recommence depuis la fin : à l'avant-dernier paiement, elle vaut 1, donc au paiement d'avant aussi, et ainsi de suite.
:::

:::propriete id=prop-deux titre="Valeur par deux obligations"
Pour celui qui paie le fixe, la valeur du swap est celle de l'obligation variable, moins celle de l'obligation fixe. Pour l'autre, c'est l'opposé.
:::

:::attention
Les deux remboursements ajoutés à la fin s'annulent. Ils ne sont là que pour simplifier le calcul.
:::

:::point id=P3 type=nombre reponse="2" unite="€"
Tu paies le fixe : cette jambe vaut 98 €. Tu reçois le variable, qui vaut 100 €. Combien vaut le swap, pour toi ? (exemple fictif)
:::

## Le taux juste {#S5}

:::definition id=def-annuite titre="Annuité"
L'annuité $A$ est la valeur, aujourd'hui, de 1 € reçu à chaque date de paiement : $A = f_1 + f_2 + \dots + f_n$.
:::

:::propriete id=prop-juste titre="Taux juste et valeur rapide"
Le taux fixe d'un swap neuf est $s = \frac{1 - f_n}{A}$. Un ancien swap, où l'on paie $k$, vaut $(s - k) \times A$ pour 1 € de montant.
:::

:::demonstration de=prop-juste
La jambe variable, vue comme une obligation sans son remboursement, vaut $1 - f_n$. La jambe fixe vaut $sA$. Elles sont égales quand $s = (1 - f_n) \div A$. Pour l'ancien contrat, on garde la même jambe variable, qui vaut $sA$, et l'on paie $kA$ : la différence est $(s - k)A$.
:::

:::point id=P4 type=nombre reponse="3.16" tolerance="0.02" unite="%"
Facteurs : 0,96 à un an, 0,94 à deux ans. Quel est le taux juste d'un swap de deux ans, en pour cent ? Arrondis à deux décimales.
:::

## Les taux de demain {#S6}

:::propriete id=prop-terme titre="Taux à terme"
Le taux à terme de l'année $n$ est $\frac{f_{n-1}}{f_n} - 1$. Un swap a la même valeur si l'on remplace chaque taux variable futur par ce taux à terme.
:::

:::demonstration de=prop-terme
Prêter 1 € pendant $n$ années rapporte $1 \div f_n$. Prêter pendant $n - 1$ années, puis encore un an au taux à terme $t$, rapporte $(1 + t) \div f_{n-1}$. Les deux chemins doivent être égaux, sinon on gagnerait sans risque. Donc $1 + t = f_{n-1} \div f_n$.
:::

:::point id=P5 type=nombre reponse="2" tolerance="0.001" unite="%"
Facteurs : 0,969 à un an, 0,95 à deux ans. Quel est le taux à terme de la deuxième année, en pour cent ?
:::

## Deux monnaies {#S7}

:::definition id=def-devises titre="Swap de devises"
Dans un swap de devises, on échange deux montants de monnaies différentes au départ, puis des intérêts dans chaque monnaie, puis on rend les montants à la fin, au cours du **premier** jour.
:::

Sa valeur se calcule comme avant : deux obligations, une par monnaie. On convertit la jambe étrangère au cours du jour, puis on soustrait.

:::point id=P6 type=nombre reponse="3" tolerance="0.001"
Tu reçois une jambe de 110 millions de dollars. Tu paies une jambe de 97 millions d'euros. Un euro vaut 1,10 dollar. Combien vaut ton swap, en millions d'euros ? (exemple fictif)
:::

## Comme un quant {#S8}

:::exemple titre="La question d'entretien"
« Tu paies 3 % sur 50 millions d'euros, encore cinq ans. Le swap neuf à cinq ans est à 3,6 %. Combien vaut ton contrat ? » (exemple fictif, annuité de 4,5)

--- solution ---

1. **Le sens.** Je paie moins que le marché : la valeur est positive pour moi.
2. **Une année.** 0,6 % de 50 millions, soit 300 000 €.
3. **Toutes les années.** 300 000 × 4,5 = 1 350 000 €.
4. **La sensibilité.** Un point de base de plus rapporte 5 000 × 4,5 = 22 500 €.
5. **Le risque.** Si l'autre banque disparaît, c'est cette valeur que je risque, pas les 50 millions.
:::

**Ton tour.** Imagine une entreprise endettée à taux variable. Dessine deux flèches : ce qu'elle paie à sa banque, ce qu'elle échange dans le swap. Que lui reste-t-il à payer, quand le taux monte à 8 % ?

## Récapitulatif {#S9}

:::resume
- Valeur nulle à la signature, puis elle suit les taux.
- Valeur : ce que je reçois, moins ce que je paie, ramené à aujourd'hui.
- Juste après un paiement, la jambe variable vaut son montant.
- Taux juste : $(1 - f_n) \div A$.
- Valeur rapide : écart, fois annuité, fois montant.
- Deux monnaies : convertir, puis soustraire.
:::

:::references
- [hull-options] couvre : la valorisation des swaps de taux et de devises ; en anglais.
- [cfa-programme] couvre : une vue d'ensemble des swaps et de leurs usages ; en anglais.
:::

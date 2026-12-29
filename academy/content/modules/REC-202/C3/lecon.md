## La première question {#S1}

:::presentation
Deux sujets reviennent dans presque tous les entretiens de fusions-acquisitions : une fusion fait-elle monter le bénéfice par action, et combien gagne un fonds dans un LBO ? Tu sais déjà les traiter sur une feuille. Ici, tu apprends à répondre **de tête**, en commençant par la bonne question.
:::

:::objectifs
- Dire si une fusion fait monter le bénéfice par action, en demandant d'abord le mode de paiement.
- Comparer le coût d'un paiement en actions, en dette ou en trésorerie.
- Séparer cette hausse de la création de valeur.
- Raconter un LBO en cinq phrases et estimer son rendement.
- Critiquer un LBO comme le ferait un fonds.
:::

Le **PER** est le prix d'une action divisé par le bénéfice par action. Toutes les sociétés de ce chapitre sont fictives.

:::definition id=def-rendement titre="Rendement bénéficiaire"
C'est l'inverse du PER : le bénéfice obtenu pour $1$ € payé. Un PER de $20$ donne un rendement de $5$ %.
:::

:::point id=P1 type=nombre reponse="4" unite="%"
Une société se paie $25$ fois son bénéfice. Quel est son rendement bénéficiaire ?
:::

## Payer en actions {#S2}

:::propriete id=prop-actions titre="Paiement en actions"
Le bénéfice par action de l'acheteur monte si, et seulement si, son PER est plus grand que le PER payé pour la cible (sans synergies ni frais).
:::

:::demonstration de=prop-actions
Notons $B$ le bénéfice de l'acheteur et $V$ sa valeur en Bourse, $b$ le bénéfice de la cible et $p$ son prix. L'acheteur crée des actions pour une valeur $p$ : leur nombre est multiplié par $\frac{V + p}{V}$. Le bénéfice est multiplié par $\frac{B + b}{B}$. Le bénéfice par action monte donc quand $\frac{b}{B} > \frac{p}{V}$, c'est-à-dire quand $\frac{V}{B} > \frac{p}{b}$.
:::

:::exemple titre="Des actions contre une société"
Acheteur : $90$ millions d'actions à $40$ €, bénéfice $180$ M€. Cible : prix $400$ M€, bénéfice $40$ M€.

--- solution ---

1. PER de l'acheteur : $\frac{90 \times 40}{180} = 20$. PER payé : $\frac{400}{40} = 10$. Il monte.
2. Actions nouvelles : $400 / 40 = 10$ millions.
3. Après : $\frac{220}{100} = 2{,}2$ €, contre $2$ € avant. Hausse de $10$ %.
:::

:::point id=P2 type=nombre reponse="2.2" unite="€"
L'acheteur a $40$ millions d'actions à $30$ € et gagne $88$ M€. Il achète $300$ M€, en actions, une cible qui gagne $22$ M€. Quel est son bénéfice par action après l'opération ?
:::

## Payer en dette {#S3}

:::propriete id=prop-dette titre="Paiement en dette"
Le bénéfice par action monte si le rendement bénéficiaire de la cible dépasse le coût de la dette **après impôt** : $\text{taux} \times (1 - \text{impôt})$.
:::

:::demonstration de=prop-dette
Le nombre d'actions ne change pas. Le bénéfice augmente de $b$ et diminue de $p \times c$, où $c$ est le coût après impôt. Il monte si $b > pc$, donc si $\frac{b}{p} > c$.
:::

| Paiement | Coût à comparer | Exemple |
|---|---|---|
| trésorerie | placement perdu, après impôt | $3\,\% \times 0{,}75 = 2{,}25$ % |
| dette | intérêts, après impôt | $6\,\% \times 0{,}75 = 4{,}5$ % |
| actions | inverse du PER de l'acheteur | $\frac{1}{12} \approx 8{,}3$ % |

Pour un paiement mixte, on fait la moyenne de ces coûts, avec le poids de chaque source.

:::exemple titre="Huit cents millions empruntés"
Acheteur : $100$ millions d'actions, bénéfice $250$ M€. Dette de $800$ M€ à $5$ %, impôt $25$ %. Cible : bénéfice $60$ M€.

--- solution ---

1. Intérêts après impôt : $30$ M€.
2. Bénéfice par action : $\frac{250 + 60 - 30}{100} = 2{,}8$ €, contre $2{,}5$ €.
3. Hausse de $12$ %.
:::

:::point id=P3 type=nombre reponse="5.25" unite="%"
Une dette coûte $7$ % par an, l'impôt est de $25$ %. Quel est son coût après impôt ?
:::

## Et la valeur ? {#S4}

:::attention
Un bénéfice par action qui monte ne prouve pas une bonne affaire. Avec une dette bon marché, on peut surpayer une société et le voir monter quand même. La valeur se juge en comparant le **prix** à ce qu'on reçoit, synergies comprises.
:::

:::propriete id=met-synergies titre="Synergies nécessaires"
Pour conserver le bénéfice par action $e$ avec $n$ actions après l'opération, il faut un bénéfice total de $e \times n$. Ce qui manque est le montant des synergies, après impôt. Avant impôt, on divise par $1 - \text{impôt}$.
:::

:::exemple titre="Ramener au départ"
Avant : $2$ € par action. Après : $110$ millions d'actions et $210$ M€ de bénéfice.

--- solution ---

1. Il faudrait $2 \times 110 = 220$ M€.
2. Il manque $10$ M€ après impôt.
3. Avant impôt : $\frac{10}{0{,}75} \approx 13$ M€ d'économies.
:::

## Un LBO en cinq phrases {#S5}

:::propriete id=met-lbo titre="Le récit d'un LBO"
**Acheter** : un fonds met une petite mise et beaucoup de dette. **Rembourser** : la société paie cette dette avec sa trésorerie. **Revendre** : environ cinq ans plus tard. **Partager** : les prêteurs d'abord, le fonds ensuite. **Critiquer** : d'où vient le gain, et qu'est-ce qui le détruirait ?
:::

| Multiple de la mise, en cinq ans | Rendement annuel, environ |
|---|---|
| $2$ | $15$ % |
| $2{,}5$ | $20$ % |
| $3$ | $25$ % |

Pour doubler en $n$ années, compte environ $\frac{72}{n}$ % par an.

:::point id=P4 type=nombre reponse="2"
Un fonds a mis $300$ M€. La société est vendue $850$ M€, avec $250$ M€ de dette restante. Par combien la mise est-elle multipliée ?
:::

## De tête, jusqu'au bout {#S6}

:::exemple titre="Un LBO en trois calculs"
EBITDA $100$ M€, achat à $8$ fois, dette $500$ M€. Cinq ans après : EBITDA $120$, vente à $8$ fois, dette $210$ M€.

--- solution ---

1. Mise : $800 - 500 = 300$ M€.
2. Fin : $960 - 210 = 750$ M€.
3. $2{,}5$ fois en cinq ans : environ $20$ % par an.
:::

:::propriete id=prop-sources titre="Trois sources de gain"
Le gain du fonds est la somme de trois parts : la dette remboursée ; la hausse de l'EBITDA, multipliée par le multiple d'achat ; la hausse du multiple, multipliée par l'EBITDA final.
:::

:::demonstration de=prop-sources
Avec un EBITDA de $e$ à $f$, un multiple de $x$ à $y$ et une dette de $d$ à $g$ : le gain vaut $(fy - g) - (ex - d) = (d - g) + (fy - ex)$. Or $fy - ex = (f - e)x + (y - x)f$.
:::

:::propriete id=met-prix titre="Prix maximal pour un fonds"
On part de la fin : ce que touchera le fonds, divisé par le multiple exigé, donne la mise. En ajoutant la dette, on obtient le prix.
:::

:::point id=P5 type=nombre reponse="600" unite="M€"
Un fonds touchera $500$ M€ dans cinq ans et veut $2$ fois sa mise. Les prêteurs apportent $350$ M€. Quel prix maximal peut-il payer ?
:::

## Penser comme un fonds {#S7}

Une bonne cible a des flux réguliers, peu d'investissements à faire et une dette supportable même dans une mauvaise année.

:::attention
Revendre plus cher que le multiple d'achat est un pari sur le marché. Calcule d'abord à multiple constant, puis présente le reste comme une chance.
:::

:::point id=P6 type=nombre reponse="400" unite="M€"
Achat à $7$ fois l'EBITDA. À la sortie : EBITDA de $90$ M€, dette restante de $230$ M€. À multiple constant, que touche le fonds ?
:::

## Comme en entretien {#S8}

:::methode titre="Répondre sur le bénéfice par action"
1. Demande le mode de paiement.
2. Donne le coût de ce paiement, en pour cent.
3. Compare-le au rendement de la cible, et annonce le sens.
4. Ajoute que cela ne dit pas si le prix est bon.
:::

:::exemple titre="Une réponse complète"
« Un groupe au PER de $15$ achète une société $22$ fois son bénéfice. Qu'en pensez-vous ? »

--- solution ---

1. « Est-ce payé en actions ? » Oui.
2. « Ses actions coûtent $6{,}7$ %, la cible rapporte $4{,}5$ % : le bénéfice par action baisse. »
3. « Avec une dette à $5$ % avant impôt, donc $3{,}75$ % après, il monterait. »
4. « Reste la vraie question : les synergies justifient-elles $22$ fois le bénéfice ? »
:::

## Récapitulatif {#S9}

:::resume
- Première question : comment est-ce payé ?
- En actions : ça monte si le PER de l'acheteur dépasse le PER payé.
- En dette : ça monte si $\frac{1}{\text{PER}}$ dépasse le coût de la dette après impôt.
- Une hausse ne prouve pas une bonne affaire.
- LBO : acheter, rembourser, revendre, partager.
- En cinq ans : $2$ fois, $15$ % ; $2{,}5$ fois, $20$ % ; $3$ fois, $25$ %.
:::

:::references
- [mi-ib-questions] couvre : les questions sur la relution et le LBO ; en anglais, sur un site qui vend des formations.
- [macabacus-lbo] couvre : la construction détaillée d'un LBO ; en anglais.
- [vernimmen-operations] couvre : les fusions, les acquisitions et le LBO ; en français.
:::

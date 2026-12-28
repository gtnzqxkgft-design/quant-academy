## Cent millions de plus {#S1}

:::presentation
Les hypothèses sont choisies : il faut maintenant des formules. Ce chapitre construit les lignes qui partent des ventes : le résultat, le BFR et la caisse produite par l'activité. Il répond à une question simple : une entreprise qui grandit a-t-elle plus d'argent, ou moins ?
:::

:::objectifs
- Relier les ventes, la marge et le résultat net sur trois ans.
- Prévoir le BFR en jours de ventes, puis l'effet de sa variation sur la caisse.
- Calculer le délai au-delà duquel la croissance consomme de la caisse.
- Écrire ces lignes au tableur, sans aucun nombre caché dans une formule.
:::

Orvaline et toutes les entreprises de ce chapitre sont fictives. Montants en millions d'euros ; année de $360$ jours ; impôt de $25$ %. Les taxes sur les ventes sont laissées de côté.

:::definition id=def-cascade titre="Cascade du résultat"
$$\text{EBITDA} = \text{ventes} \times \text{marge}$$
$$\text{résultat net} = (\text{EBITDA} - \text{dotations} - \text{intérêts}) \times (1 - \text{taux d'impôt}).$$

Si le résultat avant impôt est négatif, l'impôt de l'année est mis à zéro dans ce modèle simple.
:::

:::exemple titre="Les trois années d'Orvaline"
Ventes $500$, $600$, $660$ ; marge $20$ % ; dotations $30$, $32$, $34$ ; intérêts $10$, $8$, $6$.

--- solution ---
EBITDA : $100$, $120$, $132$. Avant impôt : $60$, $80$, $92$. Net : $45$, $60$, $69$.
:::

:::point id=P1 type=nombre reponse="30" unite="M€"
Exemple fictif : ventes $300$ M€, marge d'EBITDA $20$ %, dotations $15$, intérêts $5$, impôt $25$ %. Quel est le résultat net, en M€ ?
:::

## L'argent qui attend {#S2}

:::definition id=def-bfr-prevu titre="BFR prévu"
$$\text{BFR} = \frac{\text{ventes}}{360} \times \text{jours}.$$

Le BFR est un niveau, à la clôture. Son effet sur la caisse de l'année est l'opposé de sa variation : ancien BFR moins nouveau BFR.
:::

Le premier BFR a été payé un jour. Tant qu'il reste au même niveau, il ne coûte plus rien. S'il monte, la différence sort de la caisse. S'il baisse, elle y revient, même si l'entreprise va mal.

:::point id=P2 type=nombre reponse="10" unite="M€"
Exemple fictif : le BFR fait $40$ jours de ventes. Les ventes passent de $360$ à $450$ M€. De combien le BFR augmente-t-il, en M€ ?
:::

## Du résultat à la caisse {#S3}

:::definition id=def-flux titre="Caisse produite par l'activité"
$$\text{résultat net} + \text{dotations} - \text{variation du BFR}.$$

On rajoute les dotations, car aucun argent n'est sorti cette année. On retire la hausse du BFR, car cet argent n'est pas encore rentré.
:::

:::attention
Les dotations apparaissent deux fois dans le modèle : en charge dans le résultat, puis rajoutées ici. Oublier la seconde rend la caisse trop basse, et le bilan ne s'équilibrera plus.
:::

:::point id=P3 type=nombre reponse="29" unite="M€"
Exemple fictif : résultat net $25$ M€, dotations $12$ M€, hausse du BFR $8$ M€. Quelle caisse l'activité produit-elle, en M€ ?
:::

## La croissance se paie-t-elle ? {#S4}

:::definition id=def-limite titre="Délai limite"
Quand les ventes augmentent, avec des dotations et des intérêts inchangés, la croissance ne consomme pas de caisse si :
$$\text{jours de BFR} \leq 360 \times \text{marge d'EBITDA} \times (1 - \text{taux d'impôt}).$$
:::

Pour $\Delta$ de ventes en plus, il reste $\Delta \times \text{marge} \times (1 - \text{impôt})$ après impôt. Le BFR en retient $\Delta \times \frac{\text{jours}}{360}$. On compare les deux, et $\Delta$ se simplifie : la limite ne dépend pas de la taille de la commande.

Pour Orvaline : $360 \times 0{,}20 \times 0{,}75 = 54$ jours. C'est exactement son délai : sa croissance se paie, sans rien laisser pour les machines.

:::point id=P4 type=nombre reponse="2" unite="M€"
Exemple fictif : $100$ M€ de ventes en plus, marge $16$ %, impôt $25$ %, BFR de $36$ jours. De combien la caisse augmente-t-elle, en M€, dotations et intérêts inchangés ?
:::

## Tes premières formules {#S5}

:::methode titre="Une colonne, puis la copie"
1. Écris la colonne de l'année $1$ : chaque formule lit l'année précédente ou la feuille des hypothèses.
2. Relis les signes : une hausse du BFR se retire.
3. Copie la colonne vers la droite.
4. Teste un cas connu : croissance nulle, variation du BFR nulle.
:::

## Comme en entretien {#S6}

Pour expliquer un effet, descends d'abord le résultat, puis remonte vers la caisse. Annonce le signe avant le montant.

:::resume
- Les ventes tirent l'EBITDA et le BFR ; les dotations suivent les machines.
- L'impôt se calcule après les dotations et les intérêts.
- Le BFR est un niveau ; la caisse ne sent que sa variation.
- Caisse de l'activité : net, plus dotations, moins hausse du BFR.
- Délai limite : $360$ × marge × (1 − impôt).
:::

:::references
- [vernimmen-feuilles] couvre : des plans de financement et des tableaux de flux au tableur.
- [icaew-modelling] couvre : les règles d'écriture des formules et de leurs contrôles ; guide gratuit, en anglais.
- [openstax-finance] couvre : les prévisions financières et le besoin de financement ; manuel gratuit, en anglais.
:::

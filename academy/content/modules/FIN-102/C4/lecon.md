## Étaler un coût {#S1}

:::presentation
« Dix d'amortissement en plus : que se passe-t-il ? » Cette question classique oblige à suivre une seule charge dans le résultat, dans la trésorerie et au bilan. Le réflexe est de répondre que l'argent sort. Il ne sort pas : il rentre un peu. Ce chapitre t'apprend à le démontrer, à le chiffrer, et à reconnaître le cas où ce n'est plus vrai.
:::

:::objectifs
- Calculer une dotation, y compris pour un achat en cours d'année.
- Suivre la valeur nette d'un bien au bilan, année après année.
- Chiffrer l'effet d'une charge sans sortie d'argent sur le résultat, l'impôt, la trésorerie et le bilan.
- Dire ce qui change quand l'entreprise ne paie pas d'impôt.
- Compter une perte probable, puis la corriger quand on connaît la vraie dépense.
- Trouver ce que rapporte vraiment la revente d'un matériel.
:::

:::definition id=def-dotation titre="Dotation aux amortissements"
$$\text{dotation} = \frac{\text{coût} - \text{valeur résiduelle}}{\text{durée d'utilisation}}.$$
C'est la part du prix d'un bien durable comptée en charge pour une année pleine. La **valeur résiduelle** est le prix auquel on pense le revendre à la fin.
:::

Trois règles suffisent pour ne pas se tromper :

- la durée est celle de l'**utilisation prévue** par l'entreprise, pas un réglage du bénéfice ;
- la première année se compte au nombre de mois, à partir de la mise en service ;
- un terrain ne s'use pas : il ne s'amortit pas.

:::attention
**Amortir** a deux sens. Amortir un camion, c'est étaler son prix : aucun argent ne sort. Amortir un emprunt, c'est le rembourser : l'argent sort.
:::

:::definition id=def-valeur-nette titre="Valeur nette"
$$\begin{aligned}& \text{valeur nette} = \text{coût} \\ & \quad - \text{somme des dotations déjà comptées}.\end{aligned}$$
C'est ce que l'on lit à l'actif du bilan. Ce n'est pas un prix de marché : c'est la part du coût qui n'est pas encore passée en charge.
:::

:::exemple titre="Une machine achetée en avril"
Exemple fictif, en milliers d'euros (k€). Une machine coûte $100$, servira cinq ans et sera revendue $20$. Elle est mise en service le 1er avril. Quelle dotation la première année, et quelle valeur nette au 31 décembre ?

--- solution ---

1. Année pleine : $\dfrac{100 - 20}{5} = 16$ k€.
2. Première année, neuf mois : $16 \times \dfrac{9}{12} = 12$ k€.
3. Valeur nette au 31 décembre : $100 - 12 = 88$ k€.
:::

:::point id=P1 type=nombre reponse="45" unite="k€"
Une boulangerie (exemple fictif) achète un four $54$ k€. Il servira $8$ ans, puis sera revendu $6$ k€. Il est mis en service le 1er juillet. Que vaut-il au bilan le 31 décembre de l'année **suivante**, en k€ ?
:::

## Moins de bénéfice, plus d'argent {#S2}

:::propriete id=prop-effet titre="Effet d'une charge sans sortie d'argent"
Une entreprise paie l'impôt au taux $t$. Une charge de montant $D$, admise pour l'impôt et versée à personne, change :

- le résultat net de $-(1 - t)\,D$ ;
- la trésorerie de $+t\,D$ ;
- le total de l'actif, et celui du passif, de $-(1 - t)\,D$.

Si l'entreprise ne paie pas d'impôt, $t = 0$ : le résultat perd $D$ en entier et la trésorerie ne bouge pas.
:::

:::demonstration de=prop-effet
**Idée.** Suivre la charge étage par étage, puis vérifier l'égalité du bilan.

1. Le résultat avant impôt baisse de $D$. L'impôt baisse de $t D$. Le résultat net varie de $-D + tD = -(1 - t)D$.
2. La charge n'est versée à personne. Le seul paiement qui change est l'impôt : la trésorerie gagne $tD$ (impôt payé dans l'année).
3. À l'actif, le bien perd $D$ et la banque gagne $tD$ : $-D + tD = -(1 - t)D$.
4. Au passif, les capitaux propres varient comme le résultat net : $-(1 - t)D$. Les deux colonnes restent égales.
:::

:::exemple titre="60 de dotation en plus"
Exemple fictif, en k€, entreprise bénéficiaire, impôt de $25$ %. Que deviennent le résultat, la trésorerie et le bilan ?

--- solution ---

1. Résultat net : $-60 \times 0{,}75 = -45$.
2. Trésorerie : $+60 \times 0{,}25 = +15$.
3. Actif : machine $-60$, banque $+15$, soit $-45$. Passif : capitaux propres $-45$.
4. À voix haute : « Le bénéfice baisse de quarante-cinq et le compte monte de quinze, parce que la dotation ne sort pas et que l'impôt diminue. »
:::

:::attention
Ne dis pas que l'amortissement « crée » de l'argent. Il retarde une partie de l'impôt. Sur toute la vie du bien, le total des dotations et de l'impôt économisé est le même, quelle que soit la durée.
:::

:::point id=P2 type=nombre reponse="13" unite="k€"
Une entreprise bénéficiaire (exemple fictif), imposée à $25$ %, compte $52$ k€ de dotation de plus que prévu. De combien sa **trésorerie** de l'année varie-t-elle, en k€ ? Écris un nombre négatif si elle baisse.
:::

## Quand on s'attend à perdre {#S3}

:::definition id=def-perte titre="Dépréciation et provision"
Une **dépréciation** compte la perte de valeur d'un actif : un stock démodé, une créance sur un client en difficulté. Une **provision** compte une dépense probable, née d'un fait déjà arrivé et que l'on sait estimer : un procès, des travaux à rendre. Les deux sont des charges, et aucune n'est un paiement.
:::

:::exemple titre="Un client en difficulté"
Exemple fictif. Un client doit $12\,000$ € toutes taxes comprises (TVA de $20$ %). On pense perdre $30$ % de la facture. Quelle dépréciation compter ?

--- solution ---

1. Hors taxes : $\dfrac{12\,000}{1{,}2} = 10\,000$ €. La TVA d'une facture jamais payée se récupère.
2. Perte probable : $0{,}3 \times 10\,000 = 3\,000$ €.
3. Au bilan, la créance baisse de $3\,000$ €. Sur le compte, rien n'est sorti.
:::

Quand la vraie dépense arrive, on annule la provision et l'on compte la dépense réelle. Le résultat ne porte plus que l'écart : provision de $30$, dépense de $30$, effet nul ; provision de $30$, dépense de $26$, effet de $+4$ avant impôt.

:::attention
Une provision n'est pas de l'argent mis de côté. Elle est écrite à droite du bilan ; l'argent disponible se lit à gauche, sur la ligne banque. Toutes les provisions ne sont pas admises pour l'impôt : ici, l'énoncé le dit.
:::

:::point id=P3 type=nombre reponse="-10.8" unite="k€"
Un éditeur (exemple fictif) garde en stock $3\,000$ exemplaires d'un guide, à $6$ € pièce de coût. Une nouvelle édition sort : il pense ne plus en tirer que $20$ % de leur coût. L'éditeur fait des bénéfices et paie $25$ % d'impôt ; la charge est admise pour l'impôt. De combien son **résultat net** varie-t-il, en k€ ? Écris un nombre négatif s'il baisse.
:::

## Sans impôt, plus d'effet {#S4}

L'économie d'impôt suppose un impôt. Une société en perte n'en paie pas : une dotation de plus creuse sa perte d'autant, et son compte ne bouge pas. Elle pourra peut-être déduire cette perte de bénéfices futurs ; l'économie est alors retardée, sans être certaine.

:::finance faits="is_taux_normal_pct,is_taux_reduit_pct,is_plafond_taux_reduit_eur"
En France, le taux normal de l'impôt sur les sociétés est de $25$ %. Une petite société peut payer $15$ % sur ses premiers $42\,500$ € de bénéfice, si ses ventes ne dépassent pas dix millions d'euros et si son capital, entièrement versé, est détenu à trois quarts au moins par des personnes physiques (page officielle lue en décembre 2026). Pour $80\,000$ € de bénéfice, elle paie $6\,375 + 9\,375 = 15\,750$ €. Une charge de plus enlève la **dernière** tranche, celle à $25$ %.
:::

:::exemple titre="Revendre un camion"
Exemple fictif, en k€, impôt de $25$ %. Un camion acheté $60$, amorti sur six ans, est revendu $26$ après quatre ans. Que gagne-t-on ?

--- solution ---

1. Valeur nette : $60 - 4 \times 10 = 20$.
2. Gain : $26 - 20 = 6$. Impôt : $1{,}5$.
3. Trésorerie : $26 - 1{,}5 = 24{,}5$.
4. Contrôle au bilan : le camion perd $20$, la banque gagne $24{,}5$, soit $+4{,}5$ ; le résultat net gagne $6 - 1{,}5 = 4{,}5$.
:::

:::attention
Le gain n'est pas le prix de vente, et il ne se compare pas au prix d'achat : une partie du prix d'achat a déjà été comptée en charges.
:::

:::point id=P4 type=nombre reponse="7" unite="k€"
Une imprimerie (exemple fictif) a acheté une presse $70$ k€, amortie sur cinq ans sans valeur résiduelle. Elle la revend $35$ k€ après trois années pleines. Quel gain compte-t-elle au résultat, avant impôt, en k€ ? Écris un nombre négatif si c'est une perte.
:::

## Comme en entretien {#S5}

Commence toujours par la question : « L'entreprise paie-t-elle un impôt ? » Puis suis la charge dans l'ordre, résultat, trésorerie, bilan, et vérifie que les deux colonnes bougent d'autant.

:::exemple titre="Dix d'amortissement en plus"
Impôt de $25$ %, charge admise pour l'impôt. Que deviennent le résultat net, la trésorerie et le total de l'actif ?

--- solution ---

1. **Comment y penser.** La seule chose qui touche la banque est l'impôt.
2. Résultat net : $-10 + 2{,}5 = -7{,}5$. Trésorerie : $+2{,}5$. Actif : $-10 + 2{,}5 = -7{,}5$.
3. **À voix haute.** « Avec un impôt de vingt-cinq pour cent, le résultat net baisse de sept et demi et la trésorerie monte de deux et demi. Au bilan, les machines perdent dix, la banque gagne deux et demi, et les capitaux propres perdent sept et demi : les deux colonnes restent égales. »
4. Et sans impôt : $-10$ ; $0$ ; $-10$.
:::

:::exemple titre="Une provision trop grosse"
Exemple fictif, en k€, impôt de $25$ %. Provision de $80$ cette année, dépense réelle de $56$ l'an prochain. Que deviennent les deux résultats nets ?

--- solution ---

1. Cette année : $-80 \times 0{,}75 = -60$.
2. L'an prochain : $(80 - 56) \times 0{,}75 = +18$.
3. Total : $-42$, soit la vraie dépense après impôt, $56 \times 0{,}75$.
:::

:::resume
- Dotation = (coût − valeur résiduelle) ÷ durée d'utilisation ; la première année se compte en mois.
- Valeur nette = coût − dotations déjà comptées. Ce n'est pas un prix de marché.
- Une charge sans sortie d'argent baisse le résultat net de $(1 - t)$ fois la charge et augmente la trésorerie de $t$ fois la charge.
- Sans impôt à payer, la trésorerie ne bouge pas.
- Dépréciation : un actif vaut moins. Provision : une dépense est probable. Ni l'une ni l'autre n'est un paiement.
- Gain de cession = prix de vente − valeur nette ; l'impôt porte sur ce gain, pas sur le prix.
- La dotation est sous l'EBE : la durée choisie ne change pas l'EBE.
:::

:::references
- [vernimmen] couvre : les amortissements, les dépréciations, les provisions et leurs effets sur les comptes.
- [openstax-finance] couvre : l'effet d'une charge sans sortie d'argent sur les flux ; manuel gratuit, en anglais.
- [service-public-taux-is] couvre : le taux normal, le taux réduit et ses conditions, en France.
:::

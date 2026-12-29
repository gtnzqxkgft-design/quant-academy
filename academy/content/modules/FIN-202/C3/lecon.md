## Trois ans plus tard {#S1}

:::presentation
Tu sais déjà relier trois états dans un classeur. Ici, tu apprends à **choisir** les nombres qu'on y met : des ventes construites par briques, une marge qui respecte les coûts fixes, un flux qui n'oublie rien, et des contrôles qui repèrent ce que ton modèle suppose sans le dire.
:::

:::objectifs
- Construire des ventes par le bas, et les contrôler par le haut.
- Prévoir une marge en séparant coûts fixes et coûts variables.
- Descendre de l'EBITDA au flux, puis à la dette.
- Trouver l'hypothèse qui pèse le plus sur le bénéfice par action.
:::

Kessara est une société fictive, et tous les nombres sont inventés. Rien ici n'est un conseil d'achat ou de vente.

## Les ventes, brique par brique {#S2}

:::definition id=def-brique titre="Brique de ventes"
Une quantité qu'on peut vérifier, multipliée par un prix : des fusées, des vols, un prix par vol. Le modèle **par le bas** additionne les briques. Le modèle **par le haut** part du marché et d'une part de marché.
:::

:::methode titre="Croiser les deux chemins"
1. Par le bas : combien de vols les fusées permettent-elles ?
2. Par le haut : combien de vols la part de marché suppose-t-elle ?
3. Un écart ? Une des hypothèses est fausse. Cherche laquelle.
4. Fais ralentir la croissance au fil des ans, vers celle du marché.
:::

:::point id=P1 type=nombre reponse="126" unite="M€"
Une société prévoit $9$ lancements à $14$ M€. Quelles ventes prévoit-elle ?
:::

## La marge {#S3}

:::definition id=def-levier titre="Coûts fixes et levier opérationnel"
Un coût **variable** suit les ventes : carburant, pièces. Un coût **fixe** ne bouge pas : siège, pas de tir. Plus les coûts fixes sont lourds, plus le résultat amplifie les ventes, à la hausse comme à la baisse.
:::

:::methode titre="Prévoir l'EBITDA"
1. Ce que laisse une unité : prix moins coût variable.
2. Multiplie par le nombre d'unités.
3. Retire les coûts fixes. Augmentent-ils par paliers ? Un nouveau pas de tir en ajoute.
:::

:::point id=P2 type=nombre reponse="30" unite="M€"
$10$ vols à $12$ M€, qui coûtent $5$ M€ chacun. Coûts fixes : $40$ M€. Quel EBITDA ?
:::

## L'argent, pas le bénéfice {#S4}

:::definition id=def-bfr titre="Besoin en fonds de roulement"
L'argent avancé aux clients et bloqué dans les stocks, moins ce qu'on doit aux fournisseurs. Il grandit avec les ventes : seule sa **hausse** sort de la caisse cette année.
:::

:::methode titre="De l'EBITDA au flux disponible"
1. Retire l'impôt.
2. Retire les investissements.
3. Retire la hausse du besoin en fonds de roulement.
4. Ne retire pas les amortissements : l'argent est déjà parti.
:::

:::point id=P3 type=nombre reponse="12" unite="M€"
EBITDA : $50$ M€. Impôt : $8$. Investissements : $25$. Hausse du besoin en fonds de roulement : $5$. Quel flux disponible ?
:::

## Boucler {#S5}

:::propriete id=prop-dette titre="D'une clôture à l'autre"
- Dette nette de fin $=$ dette nette de départ $-$ flux disponible après intérêts $+$ dividendes.
- Capitaux propres de fin $=$ capitaux propres de départ $+$ résultat net $-$ dividendes.
:::

:::demonstration de=prop-dette
La dette nette est la dette moins la caisse. Tout euro qui entre augmente la caisse ou rembourse la dette : dans les deux cas, la dette nette baisse d'un euro. Un dividende sort de la caisse : elle monte d'autant. Et ce dividende sort aussi des capitaux propres, où le résultat vient d'entrer.
:::

:::point id=P4 type=nombre reponse="68" unite="M€"
Dette nette au départ : $80$ M€. Flux disponible : $12$ M€. Aucun dividende. Quelle dette nette à la fin ?
:::

## Est-ce crédible ? {#S6}

:::methode titre="Cinq questions à ton propre modèle"
1. Quelle part de marché suppose-t-il, à la fin ?
2. Quelle marge ? A-t-elle déjà été atteinte, ici ou chez un pair ?
3. Quel ROCE ? Pourquoi la concurrence le laisserait-elle monter ?
4. Les machines suffisent-elles pour les volumes prévus ?
5. La croissance ralentit-elle un jour ?
:::

:::point id=P5 type=nombre reponse="40" unite="%"
Ton modèle prévoit $600$ M€ de ventes, sur un marché de $1\,500$ M€. Quelle part de marché suppose-t-il ?
:::

## L'hypothèse qui pèse {#S7}

:::methode titre="Trouver l'hypothèse qui commande"
1. Bouge une seule hypothèse, d'un pour cent.
2. Note l'effet sur le bénéfice par action.
3. Recommence avec les autres, puis classe-les.
4. Passe ton temps sur la première.
:::

Le prix pèse souvent plus que le volume : un prix plus haut ne coûte rien, un volume plus grand se paie en coûts variables.

:::point id=P6 type=nombre reponse="3" unite="M€"
Une société vend pour $300$ M€. Elle monte ses prix de $1$ %, sans perdre un client. De combien monte son résultat avant impôt ?
:::

## Comme en entretien {#S8}

:::exemple titre="Kessara, l'an prochain, sur une feuille"
$14$ vols à $12$ M€. Un vol coûte $5$ M€. Coûts fixes : $56$ M€. Amortissements : $10$ M€. Intérêts : $4$ M€. Impôt : $25$ %. Investissements : $20$ M€. Hausse du besoin en fonds de roulement : $3$ M€. Il y a $6$ millions d'actions. Que réponds-tu ?

--- solution ---

1. Ventes : $168$ M€. EBITDA : $168 - 70 - 56 = 42$ M€.
2. Résultat avant impôt : $42 - 10 - 4 = 28$ M€. Impôt : $7$ M€. Résultat net : $21$ M€.
3. Bénéfice par action : $\frac{21}{6} = 3{,}50$ €.
4. Flux après intérêts : $42 - 7 - 4 - 20 - 3 = 8$ M€. Bien moins que le résultat.
5. Hypothèse qui commande : le nombre de vols. Un vol de moins retire $7$ M€ avant impôt, soit $0{,}88$ € par action.
:::

**Ton tour.** Choisis une société que tu connais. Écris ses ventes comme un produit de deux ou trois briques, avec une source pour chacune. Puis fais bouger une brique de $10$ %. Laquelle fait le plus mal ?

## Récapitulatif {#S9}

:::resume
- Ventes : des briques, contrôlées par le marché.
- Marge : fixe d'un côté, variable de l'autre.
- Flux : EBITDA, impôt, investissements, besoin en fonds de roulement.
- Boucler ne prouve que l'addition.
- Lis ce que le modèle suppose sans le dire.
- Cherche l'hypothèse qui pèse.
:::

:::references
- [vernimmen] couvre : la construction d'un plan prévisionnel, le levier opérationnel et les flux de trésorerie.
- [cfa-programme] couvre : la place des prévisions dans l'analyse d'une action ; en anglais.
- [bkm-investments] couvre : l'analyse fondamentale et la prévision des bénéfices ; en anglais.
:::

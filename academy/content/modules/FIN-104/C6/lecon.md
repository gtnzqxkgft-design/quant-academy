## Deux courbes qui se croisent {#S1}

:::presentation
Un vendeur demande huit fois son dernier bénéfice. Ce bénéfice monte, mais l'argent rentre de moins en moins. Avant de parler de prix, il faut savoir trois choses : ce que l'activité gagne vraiment, où est passé l'argent, et ce que personne ne sait encore.
:::

:::objectifs
- Comparer bénéfice net et flux d'exploitation sur plusieurs années, et expliquer l'écart.
- Refaire un bénéfice sans les gains d'un jour et à règles constantes.
- Écrire un avis d'une page qui sépare faits, hypothèses et opinion.
:::

Ventarelle est une société fictive qui fabrique des ventilateurs industriels. Tous les montants sont en millions d'euros, notés M€. L'impôt est pris égal à $25$ % : c'est une hypothèse de travail, à remplacer par le taux de la société étudiée.

:::definition id=def-ecart titre="Écart et taux de conversion"
**Écart** $=$ flux d'exploitation $-$ bénéfice net.

Si le bénéfice est positif : **taux de conversion** $=$ flux d'exploitation $/$ bénéfice net, en %.
:::

D'autres définitions du taux de conversion existent : certains partent de l'EBITDA, d'autres du flux disponible. Écris donc la tienne à côté du chiffre. Ne le confonds pas non plus avec le cycle de conversion, qui se compte en jours.

:::exemple titre="Ventarelle sur trois ans"
Exemple fictif, en M€.

| | 2023 | 2024 | 2025 | Total |
|---|---|---|---|---|
| Bénéfice net | $4{,}2$ | $4{,}8$ | $6{,}0$ | $15{,}0$ |
| Flux d'exploitation | $6{,}3$ | $4{,}8$ | $2{,}4$ | $13{,}5$ |

--- solution ---
1. Écarts : $+2{,}1$, puis $0$, puis $-3{,}6$. Au total, $-1{,}5$.
2. Conversions : $150$ %, $100$ %, $40$ %.
3. Cumulée : $13{,}5 / 15{,}0 = 90$ %. Le cumul rassure ; la pente, non.
:::

Le cumul efface les décalages d'un mois ou deux autour de la clôture. La série montre la direction. Il faut les deux.

:::propriete id=prop-normale titre="À quoi ressemble un flux normal"
Si le BFR ne bouge pas, si rien n'est vendu hors de l'activité et si l'usure est la seule charge sans sortie d'argent : taux de conversion $= 1 +$ usure $/$ bénéfice.
:::

:::demonstration de=prop-normale
**Idée.** Partir du bénéfice et corriger ce qui n'a pas bougé en argent.

1. L'usure a réduit le bénéfice sans sortie d'argent : flux $=$ bénéfice $+$ usure.
2. On divise par le bénéfice, supposé positif : $1 +$ usure $/$ bénéfice.
:::

Une usine stable convertit donc plus de $100$ % de son bénéfice. Attention : cet argent en plus servira, tôt ou tard, à remplacer les machines.

:::attention
Le taux de conversion n'a pas de sens quand il y a une perte. Avec $-4$ de résultat et $-2$ de flux, donne l'écart : $+2$.
:::

:::point id=P1 type=nombre reponse="88" unite="%"
Exemple fictif, en M€. Une société gagne $7$, puis $8$, puis $10$. Ses flux d'exploitation sont de $9$, $8$ et $5$. Quel est son taux de conversion sur les trois ans, en % ?
:::

## Où est passé l'argent ? {#S2}

:::definition id=def-pont titre="Du bénéfice au flux"
Flux d'exploitation $=$ bénéfice net $+$ usure $-$ gains de cession $-$ hausse du BFR.

Hausse du BFR $=$ hausse des créances $+$ hausse des stocks $-$ hausse des dettes fournisseurs.
:::

Une vraie société a d'autres lignes : provisions, impôts différés, intérêts selon leur classement. Le tableau des flux publié les donne toutes. La formule courte suffit pour comprendre le mécanisme et trouver la ligne qui compte.

:::exemple titre="Ventarelle en 2025"
Exemple fictif, en M€. Bénéfice $6{,}0$ ; usure $2{,}4$ ; gain sur un entrepôt vendu $1{,}2$ ; créances $+6{,}2$ ; stocks $+0{,}4$ ; dettes fournisseurs $+1{,}8$.

--- solution ---
1. Hausse du BFR : $6{,}2 + 0{,}4 - 1{,}8 = 4{,}8$.
2. Flux : $6{,}0 + 2{,}4 - 1{,}2 - 4{,}8 = 2{,}4$.
3. Sans la hausse du BFR, le flux aurait été de $7{,}2$. Le trou vient des clients.
:::

:::definition id=def-excedent titre="L'excédent de créances"
Créances attendues $=$ créances de l'an dernier $\times$ ventes de cette année $/$ ventes de l'an dernier.

**Excédent** $=$ créances au bilan $-$ créances attendues.
:::

Chez Ventarelle, les ventes passent de $66$ à $72$ et les créances de $15{,}4$ à $21{,}6$. Attendu : $15{,}4 \times 72 / 66 = 16{,}8$. Excédent : $4{,}8$ M€. En jours, avec $86{,}4$ M€ de ventes taxes comprises sur $360$ jours, chaque jour pèse $0{,}24$ M€ et le délai est passé de $70$ à $90$ jours.

:::methode titre="Lire un excédent de créances"
1. Les ventes ont-elles grandi au même rythme ? Si oui, il n'y a pas d'excédent : la croissance a besoin d'argent.
2. Les ventes sont-elles concentrées en fin d'année ? Un délai calculé au 31 décembre serait alors trop long.
3. Qui sont les clients en retard, et ont-ils payé depuis la clôture ?
4. Peuvent-ils rendre la marchandise ? Une vente reprise n'aurait pas dû être comptée.
:::

:::attention
Un excédent est un retard mesuré. Ce n'est ni une perte certaine, ni la preuve d'une vente inventée.
:::

:::point id=P2 type=nombre reponse="8" unite="M€"
Exemple fictif, en M€. Bénéfice net $13$, usure $6$, gain sur un entrepôt vendu $2$, hausse du BFR $9$. Quel est le flux d'exploitation, en M€ ?
:::

:::point id=P3 type=nombre reponse="2" unite="M€"
Exemple fictif, en M€. Les ventes passent de $30$ à $36$, les créances clients de $5$ à $8$. Quel est l'excédent de créances, en M€ ?
:::

## Rien n'a bougé dans l'atelier {#S3}

:::definition id=def-estimation titre="Estimation et méthode"
**Changement d'estimation** : on révise un nombre incertain, comme la durée d'usage d'une machine. Seules l'année en cours et les suivantes changent.

**Changement de méthode** : on change la règle de calcul elle-même. En normes internationales, on recalcule en principe les années présentées.
:::

Dans le premier cas, la série publiée mélange deux façons de compter : c'est à l'analyste de la remettre à plat. L'annexe dit ce qui a changé et, sauf exception, de combien.

:::exemple titre="La note 14 de Ventarelle"
Exemple fictif, en M€. Depuis le 1er janvier 2025, les machines sont amorties sur huit ans au lieu de cinq. Effet : dotation réduite de $1{,}2$. Bénéfice net : $4{,}8$ en 2024, $6{,}0$ en 2025.

--- solution ---
1. Dotation à l'ancienne durée : $2{,}4 + 1{,}2 = 3{,}6$.
2. Effet après impôt : $1{,}2 \times 0{,}75 = 0{,}9$.
3. Bénéfice à durée inchangée : $5{,}1$, soit $+6{,}25$ % au lieu de $+25$ %.
4. Flux d'exploitation : inchangé, si l'impôt payé est le même. Aucun paiement n'a bougé.
:::

L'impôt payé suit souvent ses propres règles d'amortissement. L'effet sur le bénéfice net reste celui du calcul, car la société inscrit aussi l'impôt qu'elle paiera plus tard.

:::definition id=def-immobiliser titre="Une dépense inscrite au bilan"
**Immobiliser** une dépense, c'est l'inscrire au bilan comme un actif, puis la compter en charges sur plusieurs années.
:::

Des frais de développement peuvent, et parfois doivent, être immobilisés, si le projet est assez avancé et si des conditions strictes sont remplies. Les frais de recherche, eux, restent en charges. Une dépense qui crée un actif est rangée dans les flux d'investissement : le flux d'exploitation paraît donc meilleur que chez un concurrent qui compte tout en charges.

:::methode titre="Comparer deux sociétés, ou deux années"
1. Cherche dans l'annexe les durées, les méthodes et les dépenses immobilisées.
2. Choisis **une** règle, n'importe laquelle, et applique-la des deux côtés.
3. Écris l'effet avant et après impôt.
4. Regarde aussi flux d'exploitation moins investissements : le rangement n'y change rien.
:::

:::point id=P4 type=nombre reponse="8.9" unite="M€"
Exemple fictif, en M€. Une société publie un bénéfice net de $11$. En allongeant la durée de ses machines, elle a réduit sa dotation de $2{,}8$ avant impôt. Impôt : $25$ %. Quel aurait été son bénéfice net à l'ancienne durée, en M€ ?
:::

## Le bénéfice qui reviendra {#S4}

:::definition id=def-retraite titre="Le bénéfice retraité"
Bénéfice retraité $=$ bénéfice publié $-$ gains qui ne reviendront pas $+$ charges qui ne reviendront pas $\pm$ effet des changements de règle. Chaque terme est pris **après impôt**.
:::

Ce chiffre n'a pas de définition officielle. Il dépend de choix, donc il se montre avec eux : le publié, chaque correction, puis le retraité.

:::exemple titre="Ventarelle en 2025, refait"
Exemple fictif, en M€. Gain sur l'entrepôt : $1{,}2$ avant impôt. Effet de la durée : $1{,}2$ avant impôt. EBITDA $9{,}8$, intérêts $0{,}6$.

--- solution ---
1. Entrepôt après impôt : $0{,}9$. Durée après impôt : $0{,}9$.
2. Retraité : $6{,}0 - 0{,}9 - 0{,}9 = 4{,}2$, contre $4{,}8$ en 2024. Le bénéfice baisse de $12{,}5$ %.
3. Contrôle par le haut : $(9{,}8 - 3{,}6 - 0{,}6) \times 0{,}75 = 4{,}2$. Les deux chemins se rejoignent.
4. Prix à huit fois : $33{,}6$ M€ au lieu de $48$.
:::

Pourquoi $1{,}2$ sur le chemin vers le flux, et $0{,}9$ ici ? Là-bas, on change un encaissement de tiroir : on prend le gain tel qu'il est inscrit. Ici, on corrige un bénéfice net, qui a déjà payé l'impôt sur ce gain.

Le prix est ici un **multiple** du bénéfice net : prix $/$ bénéfice net. C'est la convention la plus simple. Les acheteurs raisonnent aussi en multiple de l'EBITDA, dette comprise, mais l'idée reste la même : un gain d'un jour ne se paie pas huit fois.

:::attention
- Un gain ou une charge peut ne pas être imposé au taux normal. L'annexe le dit parfois ; sinon, écris ton hypothèse.
- Des « frais exceptionnels » qui reviennent tous les ans font partie de l'activité.
- Un « bénéfice ajusté » fourni par un vendeur ou une société cotée retire souvent les charges plus volontiers que les gains. Relis les deux listes.
:::

:::point id=P5 type=nombre reponse="80.5" unite="M€"
Exemple fictif. Une société publie un bénéfice net de $16$ M€, dont un gain de $6$ M€ avant impôt qui ne reviendra pas. Impôt : $25$ %. Quel prix obtient-on à sept fois son bénéfice retraité, en M€ ?
:::

## La page de lundi {#S5}

:::definition id=def-diagnostic titre="Fait, hypothèse, opinion"
- **Fait** : se lit ou se recalcule. Il s'écrit avec sa source.
- **Hypothèse** : une explication possible, pas encore vérifiée. Elle s'écrit avec la pièce qui la trancherait.
- **Opinion** : ton jugement. Elle s'écrit avec les faits qui la portent.
:::

Un retraitement est entre les deux : le calcul est un fait, le choix de retirer telle ligne est un jugement. On l'écrit donc avec sa règle.

Tout le dossier Ventarelle, en un tableau. Exemple fictif, en M€ sauf mention contraire :

| | 2023 | 2024 | 2025 |
|---|---|---|---|
| Ventes hors taxes | $60$ | $66$ | $72$ |
| EBITDA | $9{,}0$ | $10{,}0$ | $9{,}8$ |
| Bénéfice net publié | $4{,}2$ | $4{,}8$ | $6{,}0$ |
| Bénéfice net retraité | $4{,}2$ | $4{,}8$ | $4{,}2$ |
| Flux d'exploitation | $6{,}3$ | $4{,}8$ | $2{,}4$ |
| Conversion, en % | $150$ | $100$ | $40$ |
| Créances clients | $12{,}0$ | $15{,}4$ | $21{,}6$ |
| Délai clients, en jours | $60$ | $70$ | $90$ |
| Dette nette | $6{,}4$ | $7{,}0$ | $9{,}0$ |

Et la comparaison avec un concurrent fictif, en 2025 :

| | Ventarelle | Concurrent |
|---|---|---|
| EBITDA / ventes, en % | $13{,}6$ | $14{,}9$ |
| Conversion, en % | $40$ | $115$ |
| Délai clients, en jours | $90$ | $64$ |
| Dette nette / EBITDA | $0{,}9$ | $2{,}3$ |

La marge, l'encaissement et le délai sont moins bons que chez le concurrent. La dette, elle, est bien plus légère : c'est le point fort à écrire.

:::methode titre="Une page, dans cet ordre"
1. **La recommandation**, en une phrase : que faire, à quel prix, à quelle condition.
2. **Le bénéfice** : publié, corrections, retraité.
3. **L'argent** : le chemin du bénéfice au flux, et la ligne qui explique l'écart.
4. **La comparaison** : avec les années d'avant et avec un concurrent, mêmes règles.
5. **Ce qui tient debout** : au moins un point fort, chiffré.
6. **Ce qu'on ne sait pas** : chaque hypothèse avec sa pièce.
:::

:::attention
« La direction a voulu tromper » n'est pas dans les comptes. « La durée d'amortissement a changé l'année de la mise en vente » y est. Écris la seconde phrase.
:::

## Comme en entretien {#S6}

Quatre pièges reviennent souvent :

- **La vente de créances en fin d'année.** Elle avance l'argent de l'année suivante. Si la société d'affacturage supporte le risque d'impayé, l'argent est en général rangé dans l'exploitation ; sinon, c'est un emprunt.
- **Le prix le plus bas.** Un prix se compare au bénéfice qui reviendra, pas au bénéfice affiché.
- **La production pour le stock.** Les coûts fixes de fabrication logés dans des pièces invendues ne sont pas encore des charges : le bénéfice monte, la caisse baisse.
- **Ce qu'on ne sait pas.** Un fait établi change le prix. Une incertitude change le contrat : une partie du prix peut attendre que les clients aient payé.

Réponds dans cet ordre : le chiffre, ce qui l'a fabriqué, ce que tu vérifierais.

:::resume
- Flux d'exploitation contre bénéfice net : regarde le cumul **et** la pente, sur trois ans au moins.
- Une société stable qui use des machines convertit plus de $100$ % de son bénéfice.
- Bénéfice $+$ usure $-$ gains de cession $-$ hausse du BFR $=$ flux d'exploitation. Cherche la ligne assez grosse pour expliquer l'écart.
- Des créances qui montent plus vite que les ventes : des clients paient plus tard. Une question, pas une preuve.
- Un changement de durée ou une dépense immobilisée change les comptes sans changer un paiement.
- Retraite les gains et les charges, après impôt, avec les mêmes règles d'une année à l'autre. Montre le publié à côté.
- Fait et source ; hypothèse et pièce ; opinion et faits qui la portent.
:::

:::references
- [vernimmen] couvre : l'analyse du résultat, des flux de trésorerie, des éléments non récurrents et le plan d'un diagnostic financier.
- [openstax-finance] couvre : les états financiers et les flux de trésorerie ; manuel gratuit, en anglais.
- [cfa-programme] couvre : la place de la qualité des résultats dans l'analyse des états financiers, vue d'ensemble, en anglais.
:::

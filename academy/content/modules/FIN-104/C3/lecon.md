## Ce que rapporte l'exploitation {#S1}

:::presentation
Un bénéfice ne dit pas, à lui seul, combien de ressources il a fallu mobiliser. Ce chapitre relie le compte de résultat et le bilan pour mesurer la rentabilité. Tu calculeras les marges, la rentabilité de l’actif, celle des capitaux employés et celle des actionnaires. Tu décomposeras ensuite cette dernière avec la méthode de DuPont, avant d’examiner comment la dette amplifie les résultats favorables comme défavorables.
:::

:::objectifs
- Calculer une marge d’exploitation, une marge nette, un ROA, un ROCE et un ROE.
- Décomposer le ROE en marge nette, rotation de l’actif et multiplicateur des capitaux propres.
- Expliquer l’effet de levier financier et ses limites sans confondre ROE élevé et création de valeur.
:::

Toutes les entreprises et toutes les données chiffrées du chapitre sont des exemples fictifs. Les montants sont en milliers d’euros, notés k€. Sauf indication contraire, le ROE utilise les capitaux propres de clôture et le ROCE est présenté après impôt.

:::definition id=def-marges titre="Marge d'exploitation et marge nette"
La **marge d’exploitation** mesure la part du chiffre d’affaires conservée sous forme de résultat d’exploitation :
$$\text{marge d’exploitation} = \frac{\text{REX}}{\text{chiffre d’affaires}}.$$

La **marge nette** retient le résultat net, après notamment les intérêts et l’impôt :
$$\text{marge nette} = \frac{\text{résultat net}}{\text{chiffre d’affaires}}.$$

Un taux peut être écrit en nombre décimal ou en pourcentage : $0{,}06 = 6$ %.
:::

Le numérateur choisi répond à une question différente. Le REX décrit la performance de l’exploitation avant financement. Le résultat net intègre les effets du financement et de l’impôt. Le dénominateur reste le même : comparer les deux marges permet donc d’observer ce qui se passe entre le REX et le résultat net.

:::exemple titre="Norcéa : de l'exploitation au résultat net"
Norcéa (exemple fictif) réalise $4\,800$ k€ de chiffre d’affaires, $480$ k€ de REX, $40$ k€ d’intérêts et $110$ k€ d’impôt. Son résultat net est de $330$ k€.

--- solution ---
1. Marge d’exploitation : $480 / 4\,800 = 10$ %.
2. Résultat net : $480 - 40 - 110 = 330$ k€.
3. Marge nette : $330 / 4\,800 = 6{,}875$ %.
:::

:::definition id=def-roa-roce titre="ROA et ROCE"
Le **ROA**, rentabilité économique de l’actif dans la convention de ce chapitre, vaut :
$$ROA = \frac{\text{résultat net}}{\text{actif total}}.$$

Le **ROCE après impôt**, rentabilité des capitaux employés, vaut :
$$ROCE = \frac{\text{REX} \times (1 - \text{taux d’impôt})}{\text{capitaux employés}}.$$

Les **capitaux employés** sont les immobilisations nettes augmentées du besoin en fonds de roulement. Dans un bilan cohérent, on retrouve aussi capitaux propres + dette financière nette.
:::

Le ROA divise le résultat net par l’ensemble de l’actif. Le ROCE suit une autre logique : il isole le résultat d’exploitation après impôt et le rapporte aux capitaux engagés durablement dans l’exploitation. Les acronymes sont conservés pour lire les analyses financières, mais chaque formule doit être explicitée.

:::exemple titre="Retrouver les capitaux employés de Norcéa"
Chez Norcéa (exemple fictif), les immobilisations nettes valent $1\,400$ k€. Stocks et créances d’exploitation valent $1\,200$ k€, dettes d’exploitation $800$ k€ : le BFR est donc de $400$ k€. La trésorerie vaut $400$ k€. Au passif, capitaux propres $1\,200$ k€, dette financière brute $1\,000$ k€ et dettes d’exploitation $800$ k€.

--- solution ---
1. Capitaux employés : $1\,400 + 400 = 1\,800$ k€.
2. Dette nette : $1\,000 - 400 = 600$ k€.
3. Vérification par le financement : $1\,200 + 600 = 1\,800$ k€.
4. À un impôt de $25$ %, ROCE : $480 \times 0{,}75 / 1\,800 = 20$ %.
:::

:::propriete id=prop-rotation titre="Rotation de l'actif"
La **rotation de l’actif** mesure le chiffre d’affaires généré par euro d’actif :
$$\text{rotation de l’actif} = \frac{\text{chiffre d’affaires}}{\text{actif total}}.$$

Elle s’exprime en **fois**, non en pourcentage. Une rotation de deux signifie que chaque euro d’actif correspond à deux euros de ventes annuelles, sans indiquer le bénéfice conservé sur ces ventes.
:::

:::attention
Une marge élevée ne garantit pas une forte rotation, et inversement. Un commerce peut vendre beaucoup avec peu de marge ; une activité spécialisée peut dégager une marge élevée avec un actif important. La décomposition de DuPont réunira ces deux dimensions.
:::

:::point id=P1 type=nombre reponse="6" unite="%"
Exemple fictif : une entreprise réalise $2\,400$ k€ de chiffre d’affaires, $144$ k€ de résultat net et possède $1\,000$ k€ de capitaux propres. Quelle est sa marge nette, en % ?
:::

## La rentabilité des actionnaires {#S2}

:::definition id=def-roe titre="ROE"
Le **ROE**, rentabilité des capitaux propres, mesure le résultat net rapporté aux capitaux investis par les actionnaires. Dans ce chapitre :
$$ROE = \frac{\text{résultat net}}{\text{capitaux propres de clôture}}.$$

Certains ouvrages utilisent la moyenne des capitaux propres d’ouverture et de clôture. La convention doit donc toujours être annoncée avant de comparer des entreprises ou des exercices.
:::

Le résultat net revient aux actionnaires après les charges d’intérêts et l’impôt. Les capitaux propres comprennent notamment les apports et les résultats conservés dans l’entreprise. Le ROE est un rendement comptable sur une période, pas un taux de distribution ni un flux de trésorerie.

:::exemple titre="Norcéa : ROA et ROE"
Norcéa (exemple fictif) dégage $330$ k€ de résultat net, avec $3\,000$ k€ d’actif et $1\,200$ k€ de capitaux propres.

--- solution ---
1. ROA : $330 / 3\,000 = 11$ %.
2. ROE : $330 / 1\,200 = 27{,}5$ %.
3. Le numérateur est le même ; les dénominateurs diffèrent. L’écart ne prouve pas à lui seul une meilleure exploitation.
:::

:::attention
Il serait faux d’affirmer que le ROE est toujours supérieur au ROA. Avec un résultat positif et des capitaux propres inférieurs à l’actif, c’est le cas dans notre convention. Sans dette, actif et capitaux propres peuvent être égaux ; avec un résultat négatif, les inégalités changent de sens.
:::

:::point id=P2 type=nombre reponse="24" unite="%"
Exemple fictif : une société dégage $216$ k€ de résultat net, avec $900$ k€ de capitaux propres de clôture et $1\,800$ k€ d’actif. Quel est son ROE, en % ?
:::

## Décomposer avec DuPont {#S3}

:::propriete id=prop-dupont titre="Décomposition de DuPont"
La **décomposition de DuPont** écrit :
$$ROE = \underbrace{\frac{RN}{CA}}_{\text{marge nette}} \times \underbrace{\frac{CA}{Actif}}_{\text{rotation}} \times \underbrace{\frac{Actif}{CP}}_{\text{multiplicateur}}.$$

Le multiplicateur des capitaux propres est actif / capitaux propres. Il est supérieur à un lorsque l’actif est financé par d’autres ressources que les seuls capitaux propres.
:::

:::demonstration de=prop-dupont
**Idée.** Introduire deux rapports dont les termes se simplifient.

1. Pars de $RN / CP$.
2. Multiplie par $CA / CA = 1$ et $Actif / Actif = 1$, pour des montants non nuls.
3. Réorganise : $(RN / CA) \times (CA / Actif) \times (Actif / CP)$.
4. Après simplification du chiffre d’affaires et de l’actif, il reste $RN / CP$, donc le ROE.
:::

Cette identité donne trois questions : combien de résultat net par euro vendu, combien de ventes par euro d’actif, et combien d’actif par euro de capitaux propres. Elle ne dit pas pourquoi un facteur a changé ; elle organise le diagnostic avant l’analyse des prix, des coûts, des stocks ou du financement.

:::exemple titre="Norcéa : le produit des trois facteurs"
En N (exemple fictif), Norcéa a une marge nette de $6{,}875$ %, une rotation de $4\,800 / 3\,000 = 1{,}6$ et un multiplicateur de $3\,000 / 1\,200 = 2{,}5$.

--- solution ---
1. Produit : $6{,}875 \times 1{,}6 \times 2{,}5 = 27{,}5$ %.
2. Vérification directe : $330 / 1\,200 = 27{,}5$ %.
3. La marge étant exprimée en pourcentage, le produit donne directement un ROE en pourcentage.
:::

:::exemple titre="Comparer deux exercices"
En N−1 (exemple fictif), Norcéa avait un chiffre d’affaires de $4\,000$ k€, un résultat net de $240$ k€, un actif de $2\,500$ k€ et des capitaux propres de $1\,250$ k€.

--- solution ---
1. Marge nette : $240 / 4\,000 = 6$ % ; rotation : $4\,000 / 2\,500 = 1{,}6$ ; multiplicateur : $2\,500 / 1\,250 = 2$.
2. ROE N−1 : $6 \times 1{,}6 \times 2 = 19{,}2$ %.
3. En N, la marge progresse d’environ $14{,}6$ %, la rotation reste stable et le multiplicateur progresse de $25$ %.
4. Le financement contribue donc davantage que la marge à la hausse relative du ROE.
:::

:::attention
Un ROE élevé peut provenir d’un multiplicateur élevé plutôt que d’une excellente exploitation. Et un ROE positif ne suffit pas à démontrer une création de valeur : il faut le comparer au rendement exigé par les actionnaires, appelé coût des capitaux propres, qui ne se lit pas directement dans les comptes.
:::

:::point id=P3 type=nombre reponse="18" unite="%"
Exemple fictif : une entreprise a une marge nette de $3$ %, une rotation de l’actif de $3$ et un multiplicateur de $2$. Quel est son ROE, en % ?
:::

## L'effet de levier financier {#S4}

:::definition id=def-levier titre="Effet de levier financier"
L’**effet de levier financier** décrit l’influence de l’endettement sur la rentabilité des capitaux propres. On note :

- $D$ : dette financière nette ;
- $CP$ : capitaux propres ;
- $i$ : coût de la dette, soit intérêts / dette nette dans les exemples ;
- $ROCE_{avant}$ : REX / capitaux employés, avant impôt et avant financement.
:::

:::propriete id=prop-levier titre="Formule de levier avant impôt"
Dans le modèle simplifié du chapitre :
$$ROE_{avant} = ROCE_{avant} + (ROCE_{avant} - i) \times \frac{D}{CP}.$$

L’écart $ROCE_{avant} - i$ détermine le sens de la contribution de la dette. L’impôt est appliqué séparément au résultat avant impôt selon les hypothèses données.
:::

:::demonstration de=prop-levier
**Idée.** Écrire le résultat avant impôt à partir du REX et des intérêts.

1. Capitaux employés = $CP + D$, donc $REX = ROCE_{avant}(CP + D)$.
2. Résultat avant impôt = $REX - iD = ROCE_{avant}CP + (ROCE_{avant} - i)D$.
3. Divise par $CP$ : le quotient de gauche est le ROE avant impôt et celui de droite donne la formule annoncée.
:::

Si le ROCE avant impôt dépasse le coût de la dette, la contribution est positive. S’il est inférieur, elle est négative. Dans les deux cas, un rapport $D / CP$ plus élevé amplifie l’écart. Un levier défavorable ne rend cependant pas le ROE nécessairement négatif : le total dépend aussi du niveau du ROCE et de l’endettement.

:::exemple titre="Norcéa : levier avant puis après impôt"
Norcéa (exemple fictif) a un REX de $480$ k€, des capitaux employés de $1\,800$ k€, une dette nette de $600$ k€, des intérêts de $40$ k€ et $1\,200$ k€ de capitaux propres.

--- solution ---
1. $ROCE_{avant} = 480 / 1\,800 \approx 26{,}667$ % et $i = 40 / 600 \approx 6{,}667$ %.
2. $D / CP = 600 / 1\,200 = 0{,}5$.
3. $ROE_{avant} \approx 26{,}667 + (26{,}667 - 6{,}667) \times 0{,}5 = 36{,}667$ %.
4. Vérification : $(480 - 40) / 1\,200 \approx 36{,}667$ %.
5. À $25$ % d’impôt : $36{,}667 \times 0{,}75 = 27{,}5$ % de ROE après impôt.
:::

:::attention
La formule est un modèle à hypothèses explicites, pas une promesse. Emprunter peut modifier le REX, le coût de la dette, les capitaux propres et le risque. Il serait faux d’en déduire que la dette est toujours favorable, ou qu’un ROE supérieur au coût de la dette suffit à prouver une création de valeur pour les actionnaires.
:::

:::point id=P4 type=nombre reponse="23" unite="%"
Exemple fictif : le ROCE avant impôt vaut $15$ %, la dette coûte $5$ % et le rapport dette nette / capitaux propres vaut $0{,}8$. Quel est le ROE avant impôt, en % ?
:::

## Comme en entretien {#S5}

Face à un ROE, commence par le recalculer directement, puis par DuPont. Compare chaque facteur dans le temps ou entre sociétés. Termine par une phrase de prudence : qu’est-ce qui relève de l’exploitation, de l’utilisation de l’actif et du financement ? Quelles données manquent pour juger le risque et le rendement exigé ?

:::exemple titre="Deux chemins vers le même ROE"
Deux sociétés fictives présentent les facteurs suivants. A : marge nette $12$ %, rotation $1$, multiplicateur $1{,}2$. B : marge nette $4$ %, rotation $1{,}5$, multiplicateur $2{,}4$.

--- solution ---
1. A : $12 \times 1 \times 1{,}2 = 14{,}4$ %.
2. B : $4 \times 1{,}5 \times 2{,}4 = 14{,}4$ %.
3. Le ROE est identique. B dépend davantage du multiplicateur, donc d’une structure de financement plus tendue ; A conserve davantage de résultat par euro vendu.
:::

:::resume
- Marge d’exploitation = REX / CA ; marge nette = RN / CA.
- ROA = RN / actif ; ROCE après impôt = REX après impôt / capitaux employés ; ROE = RN / capitaux propres de clôture.
- DuPont : ROE = marge nette × rotation de l’actif × multiplicateur des capitaux propres.
- Avant impôt, la dette ajoute $(ROCE_{avant} - i) \times D / CP$ au ROCE : elle amplifie l’écart, sans garantir un résultat favorable.
- Un ROE seul ne prouve ni une exploitation supérieure, ni une création de valeur, ni une trésorerie distribuable.
:::

:::references
- [vernimmen] couvre : les ratios de rentabilité, la décomposition de DuPont et l’effet de levier financier dans l’analyse d’une entreprise.
- [openstax-finance] couvre : les ratios de rentabilité et la décomposition du rendement des capitaux propres ; manuel gratuit, en anglais.
:::

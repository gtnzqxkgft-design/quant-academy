## Une phrase dans un contrat {#S1}

:::presentation
Une société peut payer chaque échéance à l'heure et se retrouver en faute quand même. Il suffit d'une phrase de son contrat de prêt, et d'une mauvaise saison. Ce chapitre t'apprend à lire cette phrase, à la traduire en millions d'euros, à mesurer la place qu'elle laisse et à dire ce qui se passe quand elle devient fausse.
:::

:::objectifs
- Calculer l'EBITDA minimal qui respecte une clause, et la marge restante en pourcentage.
- Distinguer un plafond d'un plancher, et trouver la clause qui cassera la première.
- Vérifier une clause sur les douze derniers mois.
- Dire ce qui suit une clause cassée : discussion, coût, remboursement anticipé possible.
:::

Toutes les sociétés et tous les contrats du chapitre sont des exemples fictifs. Embruns, une chaîne d'hôtels de bord de mer, compte en millions d'euros (M€). Verrelune, une petite verrerie, compte en milliers d'euros (k€). On écrit $D$ la dette, $E$ l'EBITDA (le résultat avant intérêts, impôt et amortissements), $P$ le plafond et $I$ les intérêts de l'année. Attention si tu ouvres un autre livre : $D/E$ y désigne souvent la dette divisée par les capitaux propres (*equity*). Ici, $E$ est toujours l'EBITDA.

:::definition id=def-clause titre="Clause bancaire"
Une **clause bancaire** (*covenant*) est un engagement que l'emprunteur prend dans son contrat de prêt, en plus de rembourser et de payer les intérêts.

Une **clause sur ratio** fixe la limite d'un rapport entre deux montants, par exemple :
$$\frac{D}{E} \leq P.$$

Le contrat précise quatre choses : les montants comparés, la limite, le moment des vérifications et ce qui se passe si la limite est franchie.
:::

Une échéance se tient avec de l'argent. Une clause sur ratio se tient avec un résultat. C'est pourquoi elle peut devenir fausse alors que tout est payé. D'autres clauses demandent seulement un geste, comme envoyer ses comptes, ou en interdisent un, comme vendre un bien sans accord.

Lis chaque mot de la définition. « Dette brute » ne retire pas la trésorerie, « dette nette » la retire. Le rapport $D / E$ est alors le levier brut ou le levier net. L'EBITDA du contrat peut différer de celui des comptes publiés.

:::propriete id=prop-minimum titre="EBITDA minimal d'un plafond"
Si la clause impose une dette d'au plus $P$ fois l'EBITDA, l'**EBITDA minimal** est :
$$E_{min} = \frac{D}{P}.$$

Dans l'autre sens, pour un EBITDA donné, la **dette permise** est $P \times E$.
:::

:::demonstration de=prop-minimum
**Idée.** Isoler l'EBITDA dans l'inégalité.

1. La clause s'écrit $D \leq P \times E$, avec un EBITDA positif.
2. $P$ est positif : on divise les deux côtés sans changer le sens, $D / P \leq E$.
3. Le plus petit EBITDA qui convient est donc $D / P$.
:::

:::exemple titre="Embruns et son plafond"
Embruns doit $450$ M€, avec un plafond de $5$ fois l'EBITDA. Son EBITDA est de $100$ M€.

--- solution ---
1. Ratio actuel : $450 / 100 = 4{,}5$ fois. La clause tient.
2. EBITDA minimal : $450 / 5 = 90$ M€.
3. Avec un plafond de $4{,}5$, le minimum serait de $100$ M€ : aucune place. Avec un plafond de $6$, il serait de $75$ M€.
:::

:::attention
Un plafond plus bas est plus dur pour l'emprunteur. Un banquier qui propose « un chiffre plus prudent » protège d'abord la banque.
:::

:::point id=P1 type=nombre reponse="84" unite="M€"
Exemple fictif : un armateur doit $378$ M€. Son contrat plafonne la dette à $4{,}5$ fois l'EBITDA, et son EBITDA est de $100$ M€. Quel est l'EBITDA minimal qui respecte la clause, en M€ ?
:::

## Ce que l'EBITDA peut perdre {#S2}

:::definition id=def-marge titre="Marge restante"
La **marge restante** (*headroom*) est la part de l'EBITDA d'aujourd'hui que l'on peut perdre avant de casser la clause :
$$\text{marge restante} = \frac{E - E_{min}}{E}.$$
:::

:::propriete id=prop-marge titre="Le raccourci par le ratio"
Pour un plafond sur la dette :
$$\text{marge restante} = 1 - \frac{\text{ratio actuel}}{P}.$$
:::

:::demonstration de=prop-marge
**Idée.** Remplacer l'EBITDA minimal par $D / P$.

1. $\dfrac{E - E_{min}}{E} = 1 - \dfrac{E_{min}}{E} = 1 - \dfrac{D}{P \times E}$.
2. Or $D / E$ est le ratio actuel. Il reste $1 - \text{ratio} / P$.
:::

L'écart « en fois » trompe. Passer de $4{,}5$ à $5$ fois, c'est une demi-fois ; pour l'EBITDA, c'est une baisse de $10$ %. Avec un ratio de $1{,}6$ et un plafond de $2$, l'écart est de $0{,}4$ fois seulement, et l'EBITDA peut pourtant perdre $20$ %.

:::exemple titre="Du contrat au pourcentage"
Les Pins, une chaîne de campings (exemple fictif), doit $360$ M€, avec un plafond de $4{,}5$ fois et un EBITDA de $96$ M€.

--- solution ---
1. EBITDA minimal : $360 / 4{,}5 = 80$ M€.
2. Perte possible : $96 - 80 = 16$ M€.
3. Marge restante : $16 / 96 \approx 16{,}7$ %.
4. Contrôle : le ratio vaut $360 / 96 = 3{,}75$ et $1 - 3{,}75 / 4{,}5 \approx 16{,}7$ %.
:::

:::attention
La marge se rapporte à l'EBITDA d'aujourd'hui, pas au minimum. Et la dette a une autre place : chez Embruns, l'EBITDA peut perdre $10$ %, mais la dette peut monter de $50 / 450 \approx 11{,}1$ %.
:::

:::point id=P2 type=nombre reponse="20" unite="%"
Exemple fictif : une chaîne de parcs de loisirs doit $252$ M€, avec un plafond de $4{,}5$ fois l'EBITDA. Son EBITDA est de $70$ M€. Quelle est sa marge restante, en % ?
:::

## Une deuxième promesse {#S3}

:::definition id=def-plancher titre="Plafond et plancher"
Un **plafond** impose « au plus » : la dette vaut au plus $P$ fois l'EBITDA.

Un **plancher** impose « au moins » : l'EBITDA vaut au moins $k$ fois les intérêts. L'EBITDA minimal est alors :
$$E_{min} = k \times I.$$
:::

Le plafond divise, le plancher multiplie. Pour ne pas se tromper, on relit la promesse : « l'EBITDA vaut au moins $2$ fois les intérêts » donne directement le plus petit EBITDA.

:::propriete id=prop-serree titre="La clause la plus serrée"
Quand un contrat contient plusieurs clauses sur le même EBITDA, il faut les tenir toutes. L'EBITDA minimal du contrat est **le plus grand** des minimums.
:::

:::exemple titre="Les deux clauses d'Embruns"
Dette $450$ M€, intérêts $36$ M€, EBITDA $100$ M€. Plafond : $5$ fois l'EBITDA. Plancher : l'EBITDA vaut au moins $2$ fois les intérêts.

--- solution ---
1. Plafond : $450 / 5 = 90$ M€.
2. Plancher : $2 \times 36 = 72$ M€.
3. Le plus grand des deux est $90$ : le plafond casse le premier. La marge du contrat est de $10$ %.
:::

:::attention
« Ne dépasse pas » annonce un plafond. « Ne descend pas sous » annonce un plancher. La négation ne dit rien : c'est le côté du danger qui compte. Et la clause la plus serrée peut changer : si les intérêts montent, le seuil du plancher monte avec eux.
:::

:::point id=P3 type=nombre reponse="91" unite="M€"
Exemple fictif : un croisiériste paie $26$ M€ d'intérêts par an. Son EBITDA doit valoir au moins $3{,}5$ fois ses intérêts. Quel est l'EBITDA minimal, en M€ ?
:::

## Quatre trimestres, une fenêtre {#S4}

:::definition id=def-douze-mois titre="Douze derniers mois"
L'EBITDA des **douze derniers mois** (*last twelve months*, LTM) est la somme des quatre derniers trimestres à la date de vérification.

À la vérification suivante, le trimestre le plus ancien sort et le nouveau entre :
$$\text{nouveau total} = \text{ancien total} - \text{trimestre sorti} + \text{trimestre entré}.$$
:::

Quatre trimestres de suite contiennent une fois chaque saison. Le total ne dépend donc plus du moment de l'année, mais seulement de ce qui change d'une année à l'autre. Le rythme des vérifications, lui, est écrit dans le contrat : chaque trimestre, chaque semestre ou chaque année.

Certaines clauses se vérifient à dates fixes (*maintenance covenants*). D'autres ne se vérifient que lorsque l'emprunteur fait un geste précis, comme emprunter davantage ou verser un dividende (*incurrence covenants*). Celle de Verrelune, à la fin du chapitre, fait les deux.

:::exemple titre="L'année 2026 d'Embruns"
Dette $450$ M€, plafond $5$ fois. EBITDA par trimestre, en M€. En 2025 : $10$, $30$, $45$, $15$. En 2026 : $4$, $22$, $48$, $18$.

--- solution ---
1. Fin mars : $30 + 45 + 15 + 4 = 94$, ratio $4{,}79$. Tenue.
2. Fin juin : $94 - 30 + 22 = 86$, ratio $5{,}23$. Cassée.
3. Fin septembre : $86 - 45 + 48 = 89$, ratio $5{,}06$. Cassée, malgré un été meilleur que le précédent.
4. Fin décembre : $89 - 15 + 18 = 92$, ratio $4{,}89$. Tenue.
:::

:::attention
Un trimestre multiplié par quatre n'est pas une année quand l'activité a des saisons. Et un mauvais trimestre reste un an dans la fenêtre : la clause peut être de nouveau tenue avant qu'il en sorte, comme fin décembre, si les autres trimestres compensent.
:::

:::point id=P4 type=nombre reponse="124" unite="M€"
Exemple fictif : l'EBITDA des douze derniers mois d'une chaîne d'hôtels vaut $132$ M€ fin juin. L'été rapporte $36$ M€, contre $44$ M€ l'été précédent. Quel est l'EBITDA des douze derniers mois fin septembre, en M€ ?
:::

## Le téléphone sonne {#S5}

:::definition id=def-suite titre="Après la casse"
Une clause cassée donne à la banque un **droit** : en général, celui d'exiger le **remboursement anticipé**, c'est-à-dire tout le prêt avant son terme. Les délais et les corrections possibles dépendent du contrat et du pays.

La banque peut aussi signer une **renonciation** (*waiver*) : elle accepte, par écrit et le plus souvent jusqu'à une date fixée, de ne pas se servir de ce droit. Elle demande en échange des frais, un taux plus haut, un plafond revu ou une garantie.
:::

Une clause cassée n'est pas un paiement en retard. L'une se voit dans un calcul, l'autre sur un compte. La première arrive souvent avant la seconde : c'est tout son intérêt pour la banque, qui peut discuter pendant que l'emprunteur paie encore. Beaucoup de contrats rangent pourtant les deux parmi les cas qui permettent à la banque d'agir ; on parle de défaut technique (*technical default*) quand une clause est cassée et que tout est payé.

:::exemple titre="Le prix d'une renonciation"
Embruns doit $450$ M€. Sa banque demande $0{,}5$ % de frais, une fois, et un point de taux en plus.

--- solution ---
1. Frais : $0{,}5\ \% \times 450 = 2{,}25$ M€.
2. Intérêts en plus : $1\ \% \times 450 = 4{,}5$ M€ par an.
3. Première année : $2{,}25 + 4{,}5 = 6{,}75$ M€.
:::

:::exemple titre="Revenir sous le plafond en remboursant"
Une chaîne doit $450$ M€, plafond $5$ fois, EBITDA $84$ M€ (exemple fictif).

--- solution ---
1. Dette permise : $5 \times 84 = 420$ M€.
2. À rembourser : $450 - 420 = 30$ M€.
3. Un euro d'EBITDA porte cinq euros de dette : il manque $6$ M€ d'EBITDA, ou $30$ M€ de dette en moins.
:::

:::attention
Un nouveau prêt peut casser la clause d'un autre prêteur. Avant de prêter, lis les contrats des prêts qui existent déjà, ajoute ton prêt à la dette et refais chaque calcul.
:::

:::point id=P5 type=nombre reponse="24" unite="M€"
Exemple fictif : un groupe de casinos doit $320$ M€, avec un plafond de $4$ fois l'EBITDA. Son EBITDA est tombé à $74$ M€. Combien de dette doit-il rembourser, au moins, pour respecter de nouveau la clause, en M€ ?
:::

## Comme en entretien {#S6}

Devant une clause, avance dans le même ordre : lis la définition, calcule l'EBITDA minimal, donne la marge en pourcentage, puis dis ce qui pourrait la faire casser. S'il y a plusieurs clauses, retiens la plus serrée. Termine par une action et une date.

:::exemple titre="Une condition qui tient en une ligne"
Verrelune (exemple fictif) doit $400$ k€ à une ancienne banque. Son EBITDA est de $480$ k€. L'ancien contrat plafonne la dette brute à $2{,}0$ fois l'EBITDA. Elle demande $600$ k€.

--- solution ---
1. Dette permise : $2{,}0 \times 480 = 960$ k€. Prêt possible sans casser la clause : $960 - 400 = 560$ k€.
2. À $600$ k€, la dette serait de $1\,000$ k€, soit $2{,}08$ fois.
3. Avec un plafond relevé à $2{,}5$, l'EBITDA minimal serait de $1\,000 / 2{,}5 = 400$ k€, et la marge restante de $80 / 480 \approx 16{,}7$ %.
4. Ligne de la note : « Avant de signer $600$ : accord écrit de l'ancienne banque pour relever sa clause à $2{,}5$ fois. »
:::

:::attention
Respecter ses clauses ne prouve pas qu'une société va bien. Une clause large peut tenir longtemps pendant que la situation se dégrade.
:::

:::resume
- Une clause sur ratio peut casser alors que tout est payé.
- Plafond sur la dette : EBITDA minimal $= D / P$. Plancher sur les intérêts : EBITDA minimal $= k \times I$. On retient le plus grand.
- Marge restante : $(E - E_{min}) / E$, soit $1 - \text{ratio} / P$ pour un plafond.
- On vérifie souvent sur les douze derniers mois : un trimestre sort, un autre entre.
- Clause cassée : la banque a le droit d'agir. Souvent, elle renonce contre des frais, un taux plus haut ou de nouvelles limites.
- Avant de prêter, on vérifie les clauses des autres prêteurs.
:::

:::references
- [mi-corporate-banking] couvre : le métier de la banque de financement et l'analyse de crédit (en anglais).
- [openstax-finance] couvre : les ratios d'endettement et de couverture des intérêts (en anglais).
:::

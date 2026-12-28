## Un contrat entre la balance et le chat {#S1}

:::presentation
Un vendeur annonce que son groupe « vaut plus de soixante millions », et en demande cinquante pour toutes ses actions. Il dit vrai, et le contrat reste une mauvaise affaire. Pour le voir, il faut monter un calcul entier : quelques années prévues une par une, tout le reste en un seul nombre, puis le partage entre ceux qui attendent leur part. À la fin, une valeur par action, et la liste de ce qu'il faut croire pour la défendre.
:::

:::objectifs
- Choisir où s'arrête la prévision année par année.
- Calculer la valeur terminale à partir d'un flux d'année normale, et la ramener à aujourd'hui.
- Passer de la valeur d'entreprise à celle des fonds propres, puis à une action, promesses d'actions comprises.
- Traduire un multiple en taux de croissance, et dire ce qu'il suppose.
:::

Grand Museau (exemple fictif) est un groupe de cliniques vétérinaires. Son flux disponible pour l'entreprise sera de $3{,}0$ M€ dans un an, $3{,}6$ dans deux ans, $3{,}9$ dans trois ans, puis il montera de $2$ % par an, sans fin. Tous les flux tombent en fin d'année ; aujourd'hui est l'année $0$.

:::definition id=def-horizon titre="Horizon explicite"
Années dont on prévoit les flux une par une. L'horizon s'arrête à la fin de l'année $n$ quand le flux de l'année $n + 1$ ouvre une suite dont la croissance ne change plus. En pratique, souvent cinq à dix ans.
:::

Chez Grand Museau, le flux de l'année 3 est suivi d'une croissance constante. Il ouvre donc la suite : l'horizon est de deux ans. Une société dont le flux monte encore de $20$ % par an doit être prévue plus longtemps, jusqu'à ce que sa croissance soit tenable pour toujours.

## Tout le reste, en un nombre {#S2}

:::propriete id=prop-vt titre="Valeur terminale"
Si le flux $F_{n+1}$ est suivi d'une croissance constante $g$, avec $g < k$, alors à la fin de l'année $n$ toute la suite vaut $VT_n = \frac{F_{n+1}}{k - g}$. La valeur d'entreprise est $VE = \sum_{t=1}^{n} \frac{F_t}{(1 + k)^t} + \frac{VT_n}{(1 + k)^n}$.
:::

:::demonstration de=prop-vt
**Idée.** Se placer à la fin de l'année $n$ et regarder devant soi.

1. Ce jour-là, le premier flux à venir, $F_{n+1}$, est à un an. Les suivants montent de $g$ par an : c'est une rente à croissance constante, dont la valeur est $\frac{F_{n+1}}{k - g}$ dès que $g < k$.
2. Ce montant porte la date $n$. Vu d'aujourd'hui, on le divise par $(1 + k)^n$, comme n'importe quel montant de cette date.
3. Les flux des années $1$ à $n$ ne sont pas dans la suite. On les actualise un par un, et l'on additionne.
:::

:::exemple titre="La valeur d'entreprise de Grand Museau"
Exemple fictif. Flux de $3{,}0$ puis $3{,}6$ M€ ; $3{,}9$ la troisième année, puis $+2$ % par an. CMPC : $8$ %. Que vaut l'entreprise ?

--- solution ---

1. **La suite.** $VT_2 = \frac{3{,}9}{0{,}08 - 0{,}02} = 65$ M€, à la fin de l'année 2.
2. **Aujourd'hui.** $\frac{65}{1{,}08^2} = 55{,}73$ M€.
3. **Les deux années prévues.** $\frac{3{,}0}{1{,}08} + \frac{3{,}6}{1{,}08^2} = 2{,}78 + 3{,}09$ M€.
4. **Total.** $61{,}6$ M€, dont $90$ % viennent de la suite.
:::

:::attention
Deux erreurs de date reviennent sans cesse. Ajouter $VT_n$ sans la ramener à aujourd'hui : ici, $70{,}9$ au lieu de $61{,}6$. La ramener de $n + 1$ années, parce que son flux porte cet indice : ici, $57{,}5$.
:::

**Quelle croissance ?** Une société qui grandit de $5$ % par an dans une économie qui grandit de $3$ % finit par dépasser son pays, même en partant d'un millième. Il faut environ $360$ ans, mais « sans fin » est plus long. Le taux $g$ reste donc au niveau de la croissance de l'économie, prix compris, ou en dessous.

:::point id=P1 type=nombre reponse="113.9" unite="M€" tolerance="0.15"
Exemple fictif. Flux disponible pour l'entreprise : $8$ M€ dans un an, $9$ dans deux ans, $9{,}6$ dans trois ans, puis $+2$ % par an sans fin. CMPC : $10$ %. Quelle est la valeur d'entreprise, en M€, au dixième ?
:::

## Le flux de croisière {#S3}

Le flux d'une année de forte croissance paie des machines et des stocks pour les ventes à venir. Quand la croissance ralentit, ces dépenses ralentissent aussi. Prolonger le dernier flux prévu, c'est payer pour toujours une croissance que l'on n'a plus.

:::definition id=def-flux-normal titre="Flux normal"
Flux de l'année $n + 1$, recalculé avec la croissance $g$ gardée pour toujours. On part des ventes de l'année $n$ multipliées par $1 + g$, on applique les proportions habituelles, puis on retire la hausse du BFR : $\Delta BFR = g \times BFR_n$, si le BFR suit les ventes.
:::

:::exemple titre="Toison lève le pied"
Exemple fictif, en M€. Les ventes de Toison viennent de passer de $100$ à $110$, et son BFR de $20$ à $22$. Ensuite, $+2$ % par an. En part des ventes : REX après impôt $10$ %, dotations $4$ %, investissements $7$ %. Quel est le flux normal ?

--- solution ---

1. **Ventes.** $110 \times 1{,}02 = 112{,}2$.
2. **Avant le BFR.** $112{,}2 \times (0{,}10 + 0{,}04 - 0{,}07) = 7{,}85$.
3. **BFR en plus.** $22 \times 0{,}02 = 0{,}44$.
4. **Flux normal.** $7{,}85 - 0{,}44 = 7{,}41$ M€. Le dernier flux, $7{,}7 - 2 = 5{,}7$, prolongé de $2$ %, n'aurait donné que $5{,}81$.
:::

:::attention
Avec $g > 0$, des investissements égaux aux dotations ne tiennent pas pour toujours : les immobilisations nettes ne bougeraient plus, pendant que les ventes montent sans fin. Une année normale qui grandit investit un peu plus que l'usure.
:::

:::point id=P2 type=nombre reponse="15.0" unite="M€" tolerance="0.05"
Exemple fictif. Dernière année prévue : ventes $200$ M€, BFR $50$ M€. Ensuite, tout monte de $3$ % par an, sans fin. L'activité laisse, avant la ligne du BFR, $8$ % des ventes. Quel est le flux normal, en M€, au dixième ?
:::

## Le courrier de Grand Museau {#S4}

La valeur d'entreprise appartient à tous ceux qui la financent. Celui qui achète les actions hérite des dettes de la société, et de ses biens.

:::definition id=def-pont titre="Le pont, de l'entreprise aux fonds propres"
$FP = VE - \text{dette nette} - \text{minoritaires} - \text{retraites} + \text{participations}$. On retire ce qui revient à d'autres que les actionnaires. On ajoute ce que la société possède et que les flux ne comptent pas.
:::

- **Dette nette** : emprunts moins trésorerie. La trésorerie a donc déjà servi : on ne l'ajoute pas une seconde fois.
- **Intérêts minoritaires** : la part des autres associés dans les filiales comptées en entier.
- **Retraites** : une promesse faite aux salariés, traitée ici comme une dette. C'est une simplification.
- **Participations** : les actions détenues dans des sociétés dont les ventes ne sont pas dans les nôtres.
- **Fournisseurs** : déjà dans le BFR, donc déjà dans les flux.

:::attention
La règle de fond : **même traitement en haut et en bas**. Une ligne déjà payée dans les flux ne se retire pas du pont. Pour des loyers de longue durée, on choisit : une charge dans les flux, ou une dette dans le pont. Pas les deux.
:::

:::exemple titre="La part des actionnaires de Grand Museau"
Exemple fictif, en M€. Valeur d'entreprise : $61{,}6$. Emprunts $23$, trésorerie $4$, minoritaires $4{,}5$, retraites $1$, participation $3$. Combien valent toutes les actions ?

--- solution ---

1. **Dette nette.** $23 - 4 = 19$.
2. **Pont.** $61{,}6 - 19 - 4{,}5 - 1 + 3 = 40{,}1$ M€. Le vendeur en demandait $50$.
:::

:::definition id=def-dilution titre="Valeur par action diluée"
Des options donnent le droit d'acheter $N$ actions neuves au prix d'exercice $X$. Si $X$ est inférieur à la valeur de l'action, elles servent, et une action vaut $\frac{FP + N \times X}{Q + N}$. Sinon, on les laisse de côté : $\frac{FP}{Q}$. Une action promise gratuitement est le cas $X = 0$.
:::

:::exemple titre="Rondepatte et ses options"
Exemple fictif. Fonds propres : $210$ M€, pour $10$ millions d'actions. Deux millions d'options à $15$ €. Combien vaut une action ? Et si le prix d'exercice était de $25$ € ?

--- solution ---

1. **Sans options.** $\frac{210}{10} = 21$ €. À $15$ €, les options servent.
2. **Avec.** $\frac{210 + 2 \times 15}{10 + 2} = \frac{240}{12} = 20$ €.
3. **Vérification.** Avec $30$ M€, la société rachète $1{,}5$ million d'actions à $20$ €. Il en reste $10{,}5$ : $\frac{210}{10{,}5} = 20$ €.
4. **À $25$ €.** Personne ne paie $25$ € une action qui en vaut $21$. La valeur reste $21$ €.
:::

C'est une photo du jour. Une option que personne n'utilise aujourd'hui peut servir plus tard, si l'action monte. Cette attente a elle aussi une valeur, que l'on laisse de côté ici.

:::attention
La dette amplifie. Avec $200$ M€ à retirer, une valeur d'entreprise qui passe de $950$ à $712{,}5$ M€ perd $25$ %. Les fonds propres passent de $750$ à $512{,}5$ : $-32$ %.
:::

:::point id=P3 type=nombre reponse="220" unite="M€"
Exemple fictif. Valeur d'entreprise : $320$ M€. Emprunts : $110$. Trésorerie : $30$. Intérêts minoritaires : $14$. Provisions pour retraites : $22$. Participation dans une autre société : $16$. Combien valent les fonds propres, en M€ ?
:::

:::point id=P4 type=nombre reponse="17" unite="€" tolerance="0.01"
Exemple fictif. Fonds propres : $450$ M€, pour $24$ millions d'actions. Options : $6$ millions, prix d'exercice $10$ €. Combien vaut une action si toutes les options servent, en € ?
:::

## Dix-neuf heures {#S5}

:::methode titre="Un DCF complet, en six gestes"
1. Prévoir les flux pour l'entreprise, année par année, jusqu'à une croissance stable.
2. Recalculer le flux normal de l'année $n + 1$.
3. En tirer la valeur terminale, à la fin de l'année $n$.
4. Ramener tous les montants à aujourd'hui au CMPC, et additionner : c'est la valeur d'entreprise.
5. Passer le pont, jusqu'aux fonds propres.
6. Diviser par toutes les actions, promises comprises.
:::

En anglais, ce calcul s'appelle *discounted cash flow*, ou **DCF** : des flux actualisés.

Beaucoup de professionnels calculent la valeur terminale avec un multiple : tant de fois l'EBITDA de la dernière année prévue. Cette voie ne supprime pas l'hypothèse de croissance. Elle la cache.

:::propriete id=prop-multiple titre="La croissance cachée dans un multiple"
Si un multiple donne la valeur terminale $VT_n$, la croissance sans fin qu'il suppose, à flux et taux donnés, est $g = k - \frac{F_{n+1}}{VT_n}$.
:::

:::demonstration de=prop-multiple
**Idée.** Lire la formule de la valeur terminale à l'envers.

1. $VT_n = \frac{F_{n+1}}{k - g}$ donne $k - g = \frac{F_{n+1}}{VT_n}$, avec $VT_n$ positif.
2. On isole $g$ : $g = k - \frac{F_{n+1}}{VT_n}$.
:::

:::exemple titre="Douze fois l'EBITDA"
Exemple fictif. L'EBITDA de Grand Museau sera de $6{,}5$ M€ à la fin de l'année 2, et le flux suivant de $3{,}9$ M€. CMPC : $8$ %. Que suppose un multiple de $12$ ?

--- solution ---

1. **En euros.** $12 \times 6{,}5 = 78$ M€.
2. **En croissance.** $g = 0{,}08 - \frac{3{,}9}{78} = 0{,}03$, soit $3$ %.
3. **Pour comparer.** Avec $g = 2$ %, la valeur terminale est de $65$ M€, soit $10$ fois l'EBITDA.
4. **Sur le prix.** Avec $78$, l'entreprise vaut $72{,}7$ M€ et les actions $51{,}2$. Le désaccord entre $40$ et $50$ est un désaccord sur un point de croissance.
:::

:::point id=P5 type=nombre reponse="2.5" unite="%" tolerance="0.05"
Exemple fictif. EBITDA de la dernière année prévue : $20$ M€. Un vendeur retient $9$ fois cet EBITDA comme valeur terminale. Flux de l'année suivante : $9{,}9$ M€. CMPC : $8$ %. Quelle croissance sans fin suppose-t-il, en % ?
:::

## Comme en entretien {#S6}

La phrase qui sert à toutes les questions : « à quelle date est ce montant, et à qui revient-il ? »

:::exemple titre="Une valeur terminale trop lourde ?"
« La valeur terminale pèse $80$ % de votre résultat. Est-ce sérieux ? » (Exemple fictif, sans autre donnée.)

--- solution ---

1. **Comment y penser.** Le poids vient de la durée de vie de l'entreprise, pas d'une faute. Ce qui se juge, c'est le contenu : la croissance $g$, le flux normal, le multiple que l'on obtient.
2. **À voix haute.** « C'est courant, une entreprise dure plus que mes prévisions. Je la juge donc sur ce qu'elle suppose : $g$ sous la croissance de l'économie, des investissements et un BFR qui suivent, et un multiple proche de celui des sociétés comparables. »
:::

:::exemple titre="Pourquoi retirer la dette nette ?"
« J'achète toutes les actions. Pourquoi votre prix est-il plus bas que la valeur de l'entreprise ? » (Exemple fictif.)

--- solution ---

1. **Comment y penser.** Qui a servi à calculer les flux ? Tout le monde, banque comprise. Qui vend ? Les actionnaires seuls.
2. **À voix haute.** « Les flux que j'ai actualisés servent d'abord la banque, qui reste là après la vente. Je vous paie ce qui vous revient : l'entreprise, moins ce qu'elle doit, plus ce qu'elle a en caisse. »
:::

:::resume
- On prévoit année par année jusqu'à une croissance stable. Le premier flux de la suite régulière porte tout le reste.
- $VT_n = \frac{F_{n+1}}{k - g}$ se lit à la fin de l'année $n$. On la ramène de $n$ années, et $g$ reste au rythme de l'économie ou en dessous.
- Le flux normal repart des ventes. Investissements et BFR y paient la croissance que l'on garde.
- Le pont : moins la dette nette, les minoritaires, les retraites ; plus les participations.
- On divise par toutes les actions. Les options comptent si leur prix d'exercice est sous la valeur de l'action, avec l'argent qu'elles rapportent.
- Un multiple cache une croissance : $g = k - \frac{F_{n+1}}{VT_n}$.
:::

:::references
- [vernimmen] couvre : évaluation par les flux, valeur terminale, passage aux capitaux propres, présentation française.
- [bma-corporate-finance] couvre : évaluer une entreprise par ses flux disponibles et sa valeur à l'horizon, en anglais.
:::

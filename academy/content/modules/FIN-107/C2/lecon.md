## Deux fiches, le même chiffre {#S1}

:::presentation
Deux verreries demandent le même prêt. Leurs fiches portent la même ligne : « dette, $0{,}8$ fois l'EBITDA ». Les deux calculs sont justes, et pourtant l'une doit, à EBITDA égal, plus de deux fois et demie ce que doit l'autre. Ce chapitre apprend à démonter un ratio de dette : quelle dette, quel EBITDA, quelle date, et surtout quelle année.
:::

:::objectifs
- Calculer dette brute et dette nette sur EBITDA, EBITDA sur intérêts et résultat d'exploitation sur intérêts.
- Refuser une comparaison quand les définitions diffèrent, puis recalculer avec une seule définition.
- Lire un seuil sans en faire un verdict, et juger un levier avec la pire année.
:::

Toutes les sociétés de ce chapitre sont fictives, et leurs montants sont en millions d'euros (M€), sauf les deux verreries, en milliers d'euros (k€). Placenor exploite des parkings, Hautmât des pylônes, Filambre un réseau de fibre, Orpixel un studio de jeux vidéo. L'EBITDA est le résultat avant intérêts, impôt et amortissements. Le résultat d'exploitation est ici l'EBITDA moins les amortissements.

Placenor doit $450$ M€ à ses banques, a $50$ M€ en caisse et dégage $100$ M€ d'EBITDA par an. Un analyste écrit « $4{,}5$ fois ». Un autre écrit « $4{,}0$ fois ». Aucun ne s'est trompé : le premier a compté toute la dette, le second ce qui resterait si la caisse servait à rembourser.

:::definition id=def-leviers titre="Levier brut et levier net"
Le **levier brut** (*gross leverage*) rapporte toute la dette financière à l'EBITDA d'une année :
$$\text{levier brut} = \frac{\text{dette brute}}{\text{EBITDA}}.$$

Le **levier net** (*net leverage*) retire d'abord la trésorerie dont la société peut disposer librement :
$$\text{levier net} = \frac{\text{dette brute} - \text{trésorerie libre}}{\text{EBITDA}}.$$

Les deux se lisent en « fois ». Pour un EBITDA positif et une trésorerie positive, le net est toujours plus bas que le brut.
:::

:::exemple titre="Emprunter et ne rien dépenser"
Placenor emprunte $150$ M€ et laisse tout sur son compte. Que deviennent ses deux leviers ?

--- solution ---
1. Dette brute : $450 + 150 = 600$, soit $600/100 = 6{,}0$ fois au lieu de $4{,}5$.
2. Trésorerie : $50 + 150 = 200$. Dette nette : $600 - 200 = 400$, soit toujours $4{,}0$ fois.
3. Le même geste fait bondir un ratio et laisse l'autre immobile. Une fiche qui écrit « levier » sans préciser lequel ne dit donc pas grand-chose.
:::

:::point id=P1 type=nombre reponse="3" unite="fois"
Exemple fictif, en M€. Dette $378$, trésorerie libre $63$, EBITDA $105$. Quel est le levier net, en fois ?
:::

## Brute ou nette ? {#S2}

Le levier net pose une question précise : si la société vidait sa caisse, que lui resterait-il à porter ? Encore faut-il que cette caisse puisse vraiment partir à la banque. On ne retire que ce qui appartient à la société **et** se trouve disponible tout de suite.

- **À retirer** : le compte courant libre, un placement que l'on revend en un jour sans perte.
- **À laisser de côté** : l'argent bloqué dans un pays qui interdit de le sortir, les recettes à reverser à quelqu'un d'autre, un dépôt de garantie, les factures que des clients n'ont pas encore réglées.

:::exemple titre="Trente millions derrière une frontière"
Sur les $50$ M€ de trésorerie de Placenor, $30$ sont bloqués dans une filiale étrangère.

--- solution ---
1. Trésorerie utile : $50 - 30 = 20$ M€.
2. Dette nette utile : $450 - 20 = 430$ M€.
3. Levier net retenu : $430/100 = 4{,}3$ fois, et non $4{,}0$.
:::

:::attention
Le levier net peut changer en une matinée. Si Placenor verse $40$ M€ de dividendes le $3$ janvier, il lui reste $10$ en caisse : la dette nette passe à $440$, le levier net de $4{,}0$ à $4{,}4$. Le brut n'a pas bougé. Un levier net sans date ne veut rien dire, surtout pour une activité saisonnière dont la caisse se remplit et se vide chaque année.
:::

:::point id=P2 type=nombre reponse="3.5" unite="fois"
Exemple fictif, en M€. Une société de parkings doit $445$ et dégage $120$ d'EBITDA. Elle a $70$ sur ses comptes, dont $45$ à reverser à des villes la semaine prochaine. Quel levier net retiens-tu, en fois ?
:::

## Deux façons de couvrir les intérêts {#S3}

Un levier mesure ce que la société doit. Il ne dit pas ce que cette dette lui coûte chaque année. Pour cela, on compare un résultat aux intérêts.

:::definition id=def-couvertures titre="Deux couvertures des intérêts"
La **couverture des intérêts** (*interest cover*) dit combien de fois l'activité paie les intérêts de l'année. Elle a deux versions :
$$\frac{\text{EBITDA}}{\text{intérêts}} \qquad \text{et} \qquad \frac{\text{résultat d'exploitation}}{\text{intérêts}}.$$

La première part du résultat mesuré avant l'usure du matériel. La seconde retire cette usure, estimée par les amortissements : elle est donc plus basse dès qu'il y a des amortissements. On écrit toujours laquelle on utilise.
:::

:::exemple titre="La fiche complète de Placenor"
Dette $450$, trésorerie libre $50$, EBITDA $100$, amortissements $16$, intérêts $36$, en M€.

--- solution ---
1. Levier brut : $450/100 = 4{,}50$ fois.
2. Levier net : $(450 - 50)/100 = 4{,}00$ fois.
3. EBITDA sur intérêts : $100/36 = 2{,}78$ fois.
4. Résultat d'exploitation sur intérêts : $(100 - 16)/36 = 84/36 = 2{,}33$ fois.
:::

Laquelle des deux couvertures croire ? Cela dépend de la vitesse à laquelle le matériel s'use. Un loueur de pylônes et un loueur de trottinettes dégagent chacun $40$ M€ d'EBITDA et paient $10$ d'intérêts : $4{,}0$ fois pour les deux. Mais les pylônes s'usent de $8$ par an, les trottinettes de $36$. Par le résultat d'exploitation, on lit $3{,}2$ fois d'un côté, $0{,}4$ de l'autre. Une fois ses trottinettes remplacées, la seconde société n'a plus de quoi payer ses intérêts.

:::attention
Une fiche qui annonce « résultat d'exploitation sur intérêts » et divise en réalité l'EBITDA donne un chiffre flatteur sous un nom sévère. Refais la division : si le résultat ne tombe pas sur le chiffre annoncé, essaie l'autre numérateur.
:::

Un levier ne voit pas le taux d'intérêt, une couverture ne voit pas la dette à rembourser. Si la dette de Placenor est à taux variable et que le taux passe de $8\ \%$ à $10\ \%$, les intérêts montent de $36$ à $45$ M€ : les deux couvertures tombent à $2{,}22$ et $1{,}87$ fois, les deux leviers ne bougent pas. On lit toujours les deux familles de ratios.

:::point id=P3 type=nombre reponse="2.4" unite="fois"
Exemple fictif, en M€. EBITDA $126$, amortissements $54$, intérêts $30$. Combien de fois le résultat d'exploitation couvre-t-il les intérêts ?
:::

## Comparer sans se faire avoir {#S4}

Hautmât annonce $3{,}0$ fois : c'est son levier net, $(280 - 40)/80$. Filambre annonce $3{,}0$ fois : c'est son levier brut, $360/120$. En brut, on lit $3{,}5$ contre $3{,}0$ ; en net, $3{,}0$ contre $2{,}5$. L'égalité n'existait que parce que les fiches n'employaient pas la même définition.

:::definition id=def-meme titre="Quatre questions avant de comparer"
Deux ratios ne se comparent que s'ils répondent de la même façon à ces quatre questions :

1. **Quelle dette ?** Brute ou nette ; avec ou sans les loyers des baux longs.
2. **Quel EBITDA ?** **Publié**, tel que dans les comptes, ou **ajusté** (*adjusted*), c'est-à-dire corrigé par la direction.
3. **Quelle date ?** Fin décembre ou fin juin, avant ou après la saison.
4. **La même chose en face ?** La règle choisie pour l'une vaut pour l'autre.
:::

Quand une réponse diffère, on ne renonce pas : on reprend les montants et on recalcule. Du net au brut, il suffit de remettre la trésorerie, mesurée elle aussi en fois l'EBITDA. Une société à $2{,}6$ fois en net, avec $72$ M€ de caisse et $120$ d'EBITDA, est à $2{,}6 + 72/120 = 3{,}2$ fois en brut.

:::exemple titre="Le chiffre a maigri, pas la dette"
En deux mois, le levier brut de Placenor passe de $4{,}5$ à $3{,}6$ fois. La dette est restée à $450$ M€.

--- solution ---
1. La dette n'a pas bougé : c'est donc le diviseur qui a changé.
2. $450/3{,}6 = 125$ : la direction divise par un EBITDA ajusté de $125$ au lieu des $100$ de ses comptes.
3. Les $25$ de différence se cherchent dans la note de bas de page : dépenses passées qui ne reviendront pas, ou économies et recettes encore à venir.
:::

:::attention
Un EBITDA ajusté n'est pas un mensonge. Retirer le coût d'une inondation, prouvé par des factures, se défend. Ajouter les économies d'un logiciel pas encore installé, c'est compter un argent que personne n'a gagné. Classe chaque ligne : fait passé, ou promesse.
:::

Les loyers piègent aussi les comparaisons. Une société qui loue ses murs avec des baux longs peut compter ces loyers dans sa dette, et présenter un EBITDA mesuré avant loyers. Si une fiche garde l'EBITDA avant loyers mais oublie la dette de loyers, les loyers ont disparu des deux côtés, et le levier est trop beau. On les compte de façon cohérente : dette de loyers comprise avec un EBITDA avant loyers, ou dette bancaire seule avec un EBITDA après loyers.

:::point id=P4 type=nombre reponse="3.9" unite="fois"
Exemple fictif, en M€. Une fiche annonce $2{,}5$ fois : dette nette $325$, EBITDA ajusté $130$. La trésorerie est de $65$ et l'EBITDA publié de $100$. Quel est le levier brut sur EBITDA publié, en fois ?
:::

## Où est la limite ? {#S5}

En mai 2017, la Banque centrale européenne a écrit aux banques qu'elle surveille au sujet des prêts à fort levier. Une phrase est restée : une dette totale au-dessus de $6$ fois l'EBITDA, au moment où le prêt est accordé, doit rester exceptionnelle.

:::definition id=def-seuil titre="Ce que compte un seuil"
Un **seuil** n'a de sens qu'avec sa définition. Celui-ci porte sur la dette **totale**, **sans retirer la trésorerie**, **à l'origine** du prêt. On le compare donc au levier brut du jour de la signature, jamais à un levier net. Le texte compte aussi les crédits accordés mais pas encore utilisés ; dans ce chapitre, on suppose qu'il n'y en a pas.

C'est un **signal** : au-dessus, le dossier doit rester une exception et s'expliquer. Il ne dit pas qu'un dossier placé en dessous est bon.
:::

Ce dernier point est une question de logique autant que de finance. « Au-dessus de $6$, il faut s'inquiéter » n'entraîne pas « en dessous de $6$, on peut être tranquille ». Un panneau « virage dangereux » ne promet pas que la ligne droite est sans risque.

:::definition id=def-stabilite titre="La pire année"
Un levier divise la dette d'aujourd'hui par l'EBITDA d'une seule année. Il vaut ce que vaut cette année. Pour juger une dette, on refait le calcul avec le **plus mauvais EBITDA** des dernières années : c'est la question « et si cette année-là revenait ? ».
:::

:::exemple titre="Le même 4,5, deux fois"
Placenor et Orpixel doivent chacune $450$ M€, paient $36$ d'intérêts et dégagent $100$ d'EBITDA en 2025. De 2021 à 2025, l'EBITDA de Placenor vaut $97$, $99$, $95$, $98$, $100$ ; celui d'Orpixel $160$, $40$, $75$, $125$, $100$.

--- solution ---
1. Fin 2025, les deux affichent $4{,}5$ fois et $2{,}78$ fois les intérêts par l'EBITDA.
2. Pire année de Placenor : $450/95 = 4{,}74$ fois ; intérêts couverts $95/36 = 2{,}64$ fois.
3. Pire année d'Orpixel : $450/40 = 11{,}25$ fois ; intérêts couverts $40/36 = 1{,}11$ fois, soit $4$ M€ pour l'impôt, le matériel et le capital à rembourser.
4. La moyenne d'Orpixel, $100$, est plus haute que celle de Placenor. Elle ne protège pourtant pas la banque : une année à $160$ ne lui rapporte rien de plus que ses $36$, une année à $40$ peut lui coûter son prêt.
:::

Dès lors, un trait tracé à $5$ fois ne sépare pas les bons dossiers des mauvais. Un distributeur d'eau à $5{,}2$ fois, avec des contrats de vingt-cinq ans, peut porter sa dette mieux qu'un organisateur de festivals à $4{,}6$. Le premier dossier demande une justification ; le second demande plus de questions.

Certains outils traduisent un ratio en note. Un professeur de l'université de New York publie chaque année une table qui associe le **résultat d'exploitation** sur intérêts à une note de crédit, pour des sociétés américaines. Y entrer l'EBITDA sur intérêts donnerait une note trop flatteuse : là encore, la définition passe avant le chiffre.

:::point id=P5 type=nombre reponse="3.75" unite="fois"
Exemple fictif, en M€. Une société doit $330$. EBITDA des quatre dernières années, dans l'ordre : $120$, $88$, $132$, $110$. Quel serait son levier brut si sa pire année revenait, en fois ?
:::

## Comme en entretien {#S6}

« $4{,}5$ fois l'EBITDA, est-ce beaucoup ? » Un bon candidat ne répond ni oui ni non. Il demande la définition (brut ou net, sur quel EBITDA), la solidité (que vaut une mauvaise année ?) et le calendrier (que faut-il rembourser, et quand ?). Puis il donne quand même un avis : lourd mais lisible pour des parkings, inquiétant pour un studio.

:::exemple titre="Acheter à crédit et faire baisser son levier"
Placenor, à $4{,}5$ fois en brut, achète à crédit une société sans dette qui dégage $20$ M€ d'EBITDA. Frais et économies sont ignorés.

--- solution ---
1. Payée $120$, soit $6$ fois son EBITDA : $(450 + 120)/(100 + 20) = 570/120 = 4{,}75$ fois. Le levier monte.
2. Payée $80$, soit $4$ fois : $(450 + 80)/120 = 530/120 = 4{,}42$ fois. Il baisse, alors que la dette a grossi.
3. Le nouveau levier est une moyenne entre l'ancien et le prix payé en fois l'EBITDA, pondérée par les deux EBITDA. Il baisse quand ce prix est plus bas que le levier de départ : ici, sous $4{,}5$ fois, donc sous $90$ M€.
4. En euros, la dette a grossi. Si les $20$ d'EBITDA achetés n'arrivent pas, le levier est à $530/100 = 5{,}3$ fois.
:::

:::exemple titre="Les deux verreries, comptes ouverts"
En k€, fin 2025. Verrelune : dette $400$, trésorerie $150$, EBITDA $480$, résultat d'exploitation $300$, intérêts $40$. Flacorel : $1\,100$, $700$, $500$, $250$, $50$.

--- solution ---
1. Verrelune a écrit son levier brut : $400/480 = 0{,}83$. Flacorel a écrit son levier net : $(1\,100 - 700)/500 = 0{,}80$.
2. En brut : $0{,}83$ contre $1\,100/500 = 2{,}20$. En net : $250/480 = 0{,}52$ contre $0{,}80$.
3. Résultat d'exploitation sur intérêts : $300/40 = 7{,}5$ fois contre $250/50 = 5{,}0$.
4. Verrelune est la moins endettée avec chaque définition. Ligne de la note : « Fin 2025 : dette brute $0{,}83$ fois l'EBITDA, nette $0{,}52$ ; résultat d'exploitation $7{,}5$ fois les intérêts. »
:::

:::resume
- Levier brut = dette / EBITDA. Levier net = (dette − trésorerie libre) / EBITDA. Écris lequel, et à quelle date.
- On ne retire que l'argent qui appartient à la société et peut partir tout de suite.
- EBITDA sur intérêts : avant l'usure. Résultat d'exploitation sur intérêts : après. Le premier flatte ceux qui usent vite leur matériel.
- Deux ratios de définitions différentes ne se comparent pas : on reprend les montants et on recalcule.
- Un seuil est un signal, avec sa propre définition. Il ne sépare pas les bons dossiers des mauvais.
- Un levier vaut ce que vaut l'EBITDA de son dessous : refais-le avec la pire année.
:::

:::references
- [bce-leveraged-2017] couvre : le repère de $6$ fois l'EBITDA pour la dette totale à l'origine d'un prêt à fort levier ; en anglais.
- [damodaran-ratings] couvre : une table qui associe résultat d'exploitation sur intérêts et note de crédit, pour des sociétés américaines ; en anglais.
- [thermador-annuel-2025] couvre : la dette bancaire et la trésorerie d'une société cotée simple à fin 2025, pour le travail personnel.
- [openstax-finance] couvre : les ratios d'endettement et de couverture des intérêts ; manuel gratuit, en anglais.
:::

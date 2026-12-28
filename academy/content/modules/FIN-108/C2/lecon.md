## 300 000 € font la sieste {#S1}

:::presentation
Une station de ski a $300\,000$ € qui ne servent à rien pendant deux mois. Son directeur multiplie par $2{,}4$ %, trouve $7\,200$ € et veut signer. Son calcul est juste et sa conclusion est fausse, pour deux raisons : il a oublié la durée, et il a oublié sa dette. Ce chapitre apprend à mettre un prix sur chaque jour d'argent, à traduire un point de taux en euros, et à choisir entre placer et rembourser.
:::

:::objectifs
- Calculer des intérêts courts à partir du loyer d'un jour, en comptant les jours et en lisant la base.
- Dire en euros ce que coûte un point, ou un point de base, de hausse.
- Lire l'€STR et l'Euribor sur les sites officiels, et savoir lequel va avec quel contrat.
- Décider entre un taux fixe et un taux variable, puis entre un placement et un remboursement.
:::

Tous les montants et tous les taux de ce chapitre sont des **exemples fictifs**. Valnive est une petite station : riche en avril, quand les forfaits de l'hiver sont encaissés, pauvre en décembre, quand il faut payer les saisonniers avant d'avoir vendu une journée de ski.

Le conseiller de la banque propose de placer les $300\,000$ € à $2{,}4$ %. Ce taux est un prix **par an**. Une année entière rapporterait $7\,200$ €. La banque découpe cette année en $360$ jours : un jour rapporte donc $7\,200/360 = 20$ €. À partir de là, plus besoin de formule. Dix jours font $200$ €, trente jours $600$ €.

:::definition id=def-interets titre="Intérêts courts"
Les **intérêts** sont le loyer d'une somme prêtée. Pour moins d'un an, on compte des intérêts **simples** : chaque jour coûte le même prix.
$$I = C \times r \times \frac{\text{jours}}{360}$$

$C$ est la somme, $r$ le taux annuel écrit en décimal ($2{,}4$ % s'écrit $0{,}024$), et le quotient est la part d'année pendant laquelle l'argent est prêté. Celui qui prête reçoit $I$ ; celui qui emprunte le paie.
:::

Le mot **simples** a un sens précis : les intérêts de la première semaine ne produisent pas eux-mêmes d'intérêts pendant la seconde. Au-delà d'un an, on compte en général autrement, avec des intérêts composés.

:::exemple titre="« Dépôt 3 mois, 2,4 % »"
Que rapportent $300\,000$ € sur ce dépôt, qui dure $90$ jours, en base $360$ ?

--- solution ---
1. Un jour : $20$ €.
2. Quatre-vingt-dix jours : $90 \times 20 = 1\,800$ €.
3. Rapporté à la somme, cela fait $1\,800/300\,000 = 0{,}6$ %. L'affiche n'a pas menti : elle donne un prix par an et, à côté, une durée. C'est au lecteur de les multiplier.
:::

Certains placements ont des **frais fixes**. Avec $300$ € de droit d'entrée, ces $20$ € par jour ne font que rembourser la banque pendant les quinze premiers jours. Le gain commence le seizième. Plus le séjour est court, plus les frais fixes pèsent.

:::point id=P1 type=nombre reponse="1500" unite="€"
Exemple fictif. Une société place $540\,000$ € à $2$ % par an pendant $50$ jours, année de $360$ jours. Combien d'intérêts reçoit-elle, en € ?
:::

## Une année de 360 jours {#S2}

Pour compter les jours, pense à un hôtel. Un client arrive le $12$ et repart le $15$ : il a dormi trois nuits, et personne ne lui en facture quatre. Une banque fait pareil.

:::definition id=def-jours titre="Compter les jours"
Entre deux dates, on compte les **jours réels** du calendrier : le premier jour ne compte pas, le dernier compte. On additionne trois morceaux :

1. la fin du mois de départ : nombre de jours du mois moins la date de départ ;
2. les mois entiers traversés, avec leur vraie longueur ;
3. la date d'arrivée.

Janvier, mars, mai, juillet, août, octobre et décembre ont $31$ jours ; avril, juin, septembre et novembre en ont $30$ ; février en a $28$, ou $29$ les années bissextiles.
:::

:::exemple titre="Du 14 février au 6 avril 2027"
Combien de jours d'intérêts ? L'année $2027$ n'est pas bissextile.

--- solution ---
1. Fin février : $28 - 14 = 14$.
2. Mars entier : $31$.
3. Début avril : $6$.
4. Total : $14 + 31 + 6 = 51$ jours.
:::

Reste à savoir par combien l'on divise. La réponse surprend : souvent par $360$. C'est un nombre commode, qui se divise sans reste par $2$, par $4$ et par $12$.

:::definition id=def-base titre="La base : 360 ou 365"
La **base** est le nombre de jours que le contrat met dans une année pour calculer le prix d'un jour. Sur les marchés à court terme, l'euro et le dollar comptent en général $360$ jours, la livre sterling $365$. Un placement ou un prêt bancaire suit ce que dit son contrat.

Le numérateur, lui, reste le nombre de jours réels. Une année complète en base $360$ rapporte donc un peu plus que le taux affiché : $365/360$ fois.
:::

:::exemple titre="Le plus grand taux rapporte le moins"
Un million d'euros pendant $92$ jours. Banque A : $2{,}40$ %, base $360$. Banque B : $2{,}42$ %, base $365$.

--- solution ---
1. A : $1\,000\,000 \times 0{,}0240 \times \frac{92}{360} = 6\,133$ €.
2. B : $1\,000\,000 \times 0{,}0242 \times \frac{92}{365} = 6\,100$ €.
3. A verse une trentaine d'euros de plus, avec un taux affiché plus petit. Pour comparer deux offres, on compare des euros.
:::

Si tu empruntes, tout s'inverse : tu veux le jour le moins cher. À taux affiché égal, la base $365$ devient alors la meilleure des deux.

:::point id=P2 type=nombre reponse="25" unite="€"
Exemple fictif. $438\,000$ € sont placés à $3$ % par an pendant $50$ jours. Combien d'euros de plus reçoit-on en base $360$ qu'en base $365$ ?
:::

## Combien coûte un point ? {#S3}

La station doit aussi $10\,000\,000$ € pour sa télécabine. Le conseiller appelle : « Votre taux passe de $3$ % à $3{,}5$ %, trois fois rien. » Pour répondre, il faut un mot précis et une multiplication.

:::definition id=def-point titre="Point et point de base"
Un **point** (point de pourcentage) est l'écart entre deux taux qui diffèrent de $1$ : de $3$ % à $4$ %, le taux prend un point.

Un **point de base** (*basis point*) est le centième d'un point : $0{,}01$ %, soit $0{,}0001$ en décimal. Un quart de point fait $25$ points de base.

Le coût d'une hausse se calcule comme des intérêts : **somme due $\times$ hausse $\times$ part d'année**.
:::

Sur $10$ M€, un point coûte $100\,000$ € par an, ou $25\,000$ € par trimestre de $90$ jours. Un point de base coûte $1\,000$ € par an. Le demi-point du conseiller vaut donc $50\,000$ € par an.

:::attention
« Le taux a augmenté de $1$ % » et « le taux a pris un point » ne disent pas la même chose. De $2$ % à $3$ %, le taux prend **un point** ; les intérêts, eux, augmentent de $\frac{3-2}{2} = 50$ %. Une hausse de $1$ % du taux mènerait de $2$ % à $2{,}02$ %. Dans une note, écris « un point ».
:::

:::point id=P3 type=nombre reponse="2000" unite="€"
Exemple fictif. Une société doit $4\,800\,000$ € à taux variable. Son taux monte de $25$ points de base pendant $60$ jours, année de $360$ jours. Combien paie-t-elle en plus, en € ?
:::

## Deux thermomètres officiels {#S4}

Dans le contrat de la télécabine, on lit : « Euribor $3$ mois $+\ 1{,}20$ % ». Ce n'est pas un nombre, c'est une addition dont le premier terme est publié ailleurs.

:::definition id=def-references titre="Référence, marge, €STR et Euribor"
Un **taux variable** est la somme d'une **référence**, publiée par un tiers et qui change, et d'une **marge**, écrite dans le contrat.

- **€STR** (*euro short-term rate*, taux à court terme en euros) : le prix que paient les banques de la zone euro pour emprunter jusqu'au lendemain, sans donner de garantie. La Banque centrale européenne le publie chaque jour ouvré.
- **Euribor** (*euro interbank offered rate*, taux proposé entre banques en euros) : le prix de l'argent en euros entre grandes institutions, pour cinq durées : une semaine, un, trois, six et douze mois. Un institut spécialisé le calcule à partir des données d'un groupe de banques et le publie chaque jour ouvré.

L'un et l'autre sont donnés en **% par an**, quelle que soit la durée mesurée.
:::

L'Euribor n'est pas un taux décidé par la banque centrale. Il suit de près ce que les banques attendent d'elle, mais c'est un autre nombre, publié par quelqu'un d'autre. Certains contrats ajoutent un **plancher** : si la référence passe sous zéro, on la compte comme nulle. C'est une ligne à chercher avant de signer.

Pour choisir la bonne référence, regarde combien de temps le prix reste figé. Un compte rémunéré dont le taux suit le marché chaque jour va avec l'€STR. Un prêt dont le taux est refait chaque trimestre va en général avec l'Euribor $3$ mois, même si ce prêt dure vingt ans.

:::exemple titre="Un trimestre de télécabine"
La station doit $10$ M€ à Euribor $3$ mois $+\ 1{,}2$ %. Au jour prévu par le contrat, l'Euribor $3$ mois vaut $2{,}0$ % (valeur inventée). Combien d'intérêts pour $90$ jours ?

--- solution ---
1. Taux du trimestre, par an : $2{,}0 + 1{,}2 = 3{,}2$ %.
2. Intérêts : $10\,000\,000 \times 0{,}032 \times \frac{90}{360} = 80\,000$ €.
3. « $3$ mois » est la durée de l'argent que mesure l'Euribor. Le taux, lui, reste annuel : on garde la fraction $\frac{90}{360}$.
:::

:::attention
Un prêt à Euribor ne change pas de taux tous les jours. Le taux est refait à des **dates de fixation**, souvent au début de chaque période, selon le contrat. Si l'Euribor monte le $2$ avril alors que le taux a été fixé le $1$er pour trois mois, la facture d'avril à juin ne change pas. La hausse compte à partir de juillet.
:::

:::point id=P4 type=nombre reponse="54000" unite="€"
Exemple fictif. Un prêt de $3\,000\,000$ € est à Euribor $6$ mois $+\ 1{,}5$ %. L'Euribor retenu pour le semestre est de $2{,}1$ %. Combien d'intérêts pour $180$ jours, année de $360$ jours, en € ?
:::

## Le taux qui bouge {#S5}

Pour les $10$ M€ de la télécabine, deux offres : variable, Euribor $+\ 1{,}2$ % ; fixe, $3{,}9$ %. L'Euribor de l'exemple est à $2{,}0$ %. Le variable coûte aujourd'hui $3{,}2$ %, soit $70\,000$ € de moins par an que le fixe. Est-ce le bon choix ? Pas encore de quoi le dire : le prêt dure des années, et le premier jour n'en est qu'un.

:::definition id=def-variable titre="Fixe, variable, et le point d'égalité"
À **taux fixe**, le coût est connu jusqu'à la fin. À **taux variable**, il suit la référence, à la baisse comme à la hausse.

Les deux coûtent autant quand
$$\text{Euribor} + \text{marge} = \text{taux fixe}.$$

Au-dessus de cet Euribor, le variable coûte plus cher que le fixe. Chaque point de plus ajoute $1$ % de la dette par an.
:::

Ici, l'égalité tombe à $3{,}9 - 1{,}2 = 2{,}7$ %. On ne sait pas si l'Euribor y arrivera. On sait en revanche ce qui se passerait : à $3{,}7$ %, la station paierait $100\,000$ € de plus par an qu'avec le fixe. La bonne question n'est donc pas « où iront les taux ? » mais « si cela arrive, est-ce que nous tenons ? ».

:::exemple titre="Qui gagne quand les taux montent ?"
Trois voisins de la station. Une piscine a emprunté à taux variable. Une mairie rembourse un prêt à taux fixe. Une mutuelle laisse sa caisse sur un compte payé au niveau de l'€STR.

--- solution ---
1. La piscine doit de l'argent, à un taux qui suit : elle paie plus.
2. La mairie a un taux écrit jusqu'au bout : rien ne change.
3. La mutuelle prête, à un taux qui suit : elle reçoit plus.
4. Deux questions suffisent, dans cet ordre : ce taux bouge-t-il ? Prête-t-on, ou doit-on ?
:::

Quand une société a une dette **et** un placement à taux variable, les deux effets se compensent en partie. Avec $10$ M€ empruntés et $4$ M€ placés, elle est **exposée** sur $6$ M€ seulement, si les deux taux bougent ensemble.

:::exemple titre="Une dette qui change tous les jours"
Du $1$er au $10$ mars, une société doit $200\,000$ €. Du $11$ au $30$, après un tirage, elle doit $260\,000$ €. Taux $4{,}5$ %, base $360$, intérêts comptés sur la somme due chaque soir.

--- solution ---
1. Dix soirs à $200\,000$ € : $200\,000 \times 0{,}045 \times \frac{10}{360} = 250$ €.
2. Vingt soirs à $260\,000$ € : $260\,000 \times 0{,}045 \times \frac{20}{360} = 650$ €.
3. Total : $900$ €. Avec des mouvements chaque semaine, on fait la même chose dans un tableur, une ligne par jour.
:::

:::point id=P5 type=nombre reponse="2.5" unite="%"
Exemple fictif. Un emprunt est proposé à Euribor $+\ 0{,}9$ %, ou à $3{,}4$ % fixe. À partir de quel Euribor le variable coûte-t-il plus cher que le fixe, en % ?
:::

## Placer ou rembourser {#S6}

Un loueur de skis a placé $90\,000$ € à $1{,}6$ % et doit $90\,000$ € à $6$ %. Le placement lui rapporte $4$ € par jour, la dette lui en coûte $15$. Il perd $11$ € chaque nuit pour garder deux lignes au lieu d'une.

:::definition id=def-choisir titre="Rembourser, c'est placer"
Rembourser une dette à $6$ % évite de payer $6$ %. Pour celui qui rembourse, c'est comme un placement à ce taux. Le gain par rapport à un placement est l'**écart des deux taux**, compté sur la somme $K$ que l'on peut vraiment rembourser :
$$\text{gain} = K \times (r_1 - r_2) \times \frac{\text{jours}}{360}$$

Ici, $r_1$ est le taux de la dette et $r_2$ celui du placement.
On ne rembourse pas plus que l'on ne doit, ni plus que l'on n'a.
:::

Cette règle suppose trois choses, à vérifier dans le contrat :

- le remboursement est permis **maintenant**, sans long préavis ;
- il est **sans frais**, ou les frais sont plus petits que le gain ;
- l'argent pourra être **repris** quand on en aura besoin.

:::exemple titre="La pénalité et la durée"
Un club de ski doit $100\,000$ € à $5$ %, à rendre dans $60$ jours. Il a la somme. Rembourser tout de suite coûte $1$ % de pénalité. Placer rapporterait $2$ %. Et s'il restait $240$ jours ?

--- solution ---
1. À $60$ jours, rembourser évite $833$ € et coûte $1\,000$ € : $-167$ €. Placer rapporte $333$ €. On place.
2. À $240$ jours, rembourser évite $3\,333$ € et coûte $1\,000$ € : $2\,333$ €. Placer rapporte $1\,333$ €. On rembourse.
3. La pénalité tombe d'un coup ; les intérêts s'accumulent. Même contrat, même argent : la durée a changé la décision.
:::

:::point id=P6 type=nombre reponse="720" unite="€"
Exemple fictif. Une société a placé $210\,000$ € à $1{,}8$ % et doit $160\,000$ € à $6{,}3$ %, remboursables sans frais. Année de $360$ jours. Elle rembourse tout ce qu'elle doit. Combien y gagne-t-elle en $36$ jours, en € ?
:::

## Comme en entretien {#S7}

« Le variable est moins cher aujourd'hui, prenons-le. » Un candidat maladroit répond par une prévision de taux. Un bon candidat répond par trois nombres : le coût d'un point, l'Euribor à partir duquel on regrette, et ce que le budget supporte. Puis il laisse la décision à celui qui la porte.

Avant de donner un montant, prends l'habitude de le vérifier de tête. Un pour cent de $400\,000$ € fait $4\,000$ € par an, donc un peu plus de $11$ € par jour. À $5$ %, vingt jours coûtent autour de $1\,100$ €. Si ta calculatrice affiche $20\,000$, la multiplication est juste, et la durée est oubliée.

:::exemple titre="Les 300 000 € de Valnive, pour finir"
Du $1$er avril au $1$er juin. Placement à $2{,}4$ % ; crédit de $500\,000$ € à $5{,}4$ %, remboursable sans frais et réutilisable. Base $360$.

--- solution ---
1. Jours : $29 + 31 + 1 = 61$.
2. Placer : $300\,000 \times 0{,}024 \times \frac{61}{360} = 1\,220$ €.
3. Rembourser : $300\,000 \times 0{,}054 \times \frac{61}{360} = 2\,745$ €.
4. Rembourser rapporte $1\,525$ € de mieux. Le contrat le permet et l'argent sera là en juin.
5. À dire : « Le placement rapporterait $1\,220$ €, pas $7\,200$. Rembourser le crédit nous en économise $2\,745$. »
:::

:::resume
- Un taux est un prix par an. $I = C \times r \times \frac{\text{jours}}{360}$ : trouve d'abord le loyer d'un jour.
- On compte des nuits : premier jour exclu, dernier compris. La base se lit dans le contrat.
- Un point vaut $100$ points de base. Sur $10$ M€, il coûte $100\,000$ € par an.
- Taux variable $=$ référence $+$ marge. €STR : une nuit. Euribor : d'une semaine à douze mois. Le taux est refait aux dates de fixation.
- Fixe et variable se valent quand Euribor $+$ marge $=$ taux fixe. Demande ce que l'on supporte, pas ce que l'on prévoit.
- Rembourser une dette plus chère que le placement est souvent le meilleur placement, si le contrat le permet, sans frais trop lourds, et si l'argent peut être repris.
:::

:::references
- [bce-estr] couvre : la valeur de l'€STR, publiée chaque jour ouvré par la Banque centrale européenne, et sa méthode ; en anglais.
- [emmi-euribor] couvre : les cinq durées de l'Euribor, leur valeur et leur mode de calcul ; en anglais.
- [openstax-finance] couvre : le risque de taux vu par une entreprise ; manuel gratuit, en anglais.
:::

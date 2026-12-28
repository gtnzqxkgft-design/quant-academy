## 9 h. Une hausse qui fait monter {#S1}

:::presentation
Une banque centrale relève son taux, et un portefeuille d'obligations gagne de l'argent dans la minute. Ce chapitre suit une décision pendant une journée : ce que le marché savait déjà, le prix de l'argent pour une nuit, le crédit d'une famille, puis ce qu'il reste à faire quand le taux est à zéro.
:::

:::objectifs
- Expliquer pourquoi un taux long peut baisser le jour d'une hausse, et chiffrer l'effet sur un portefeuille.
- Comparer les mandats de la Banque centrale européenne et de la Réserve fédérale.
- Dire comment une banque centrale tient le taux d'une nuit entre un plancher et un plafond.
- Suivre une décision jusqu'au crédit, à la monnaie et au cours d'une action.
- Expliquer un achat d'actifs avec deux bilans, et juger un taux avec la règle de Taylor.
:::

L'Estrande est un pays fictif. Tous les taux de ce chapitre sont inventés.

:::definition id=def-chemin titre="Chemin des taux et prime de terme"
Le **taux directeur** est fixé par la banque centrale pour de l'argent prêté une nuit. Le **chemin des taux** est la suite des taux courts que le marché attend. Un taux long est, à peu près, la moyenne de ce chemin, plus une **prime de terme** pour celui qui bloque son argent longtemps.
:::

:::propriete id=prop-moyenne titre="Pourquoi une moyenne"
Sans prime de terme, avec des taux à un an attendus $i_1, i_2, \dots, i_n$ (en décimal, petits), le taux à $n$ ans $y$ vérifie $y \approx \dfrac{i_1 + i_2 + \dots + i_n}{n}$.
:::

:::demonstration de=prop-moyenne
**Idée.** Les deux façons de placer pendant $n$ ans doivent rapporter autant.

1. À taux fixe, $1$ € devient $(1 + y)^n$. Année après année, il devient $(1 + i_1)(1 + i_2) \cdots (1 + i_n)$.
2. On prend le logarithme : $n \ln(1 + y) = \ln(1 + i_1) + \dots + \ln(1 + i_n)$.
3. Pour un petit taux, $\ln(1 + x) \approx x$. Il reste $n\,y \approx i_1 + \dots + i_n$, et l'on divise par $n$.
:::

La prime de terme est le plus souvent positive, mais elle n'est pas observée : elle s'estime, comme tout ce qui dépend de ce que les gens attendent.

:::exemple titre="Neuf heures une"
Exemple fictif. L'Estrande passe son taux de $3{,}00$ à $3{,}25$ %, quand on attendait $3{,}50$. Les taux à un an attendus pour cinq ans varient de $-0{,}25$, $-0{,}20$, $-0{,}10$, $-0{,}05$ et $0$ point. Que gagne un portefeuille de $10$ M€, de duration modifiée $4{,}5$ ?

--- solution ---

1. Taux à $5$ ans : $-0{,}60 / 5 = -0{,}12$ point.
2. Prix : $-4{,}5 \times (-0{,}12) = +0{,}54$ %.
3. $0{,}54$ % de $10$ M€ : $54\,000$ € de gain, le jour d'une hausse.
:::

Les mots comptent autant que les chiffres. Une phrase qui annonce des hausses de plus relève le chemin ; une phrase déjà connue n'y change rien. Donner des indications sur les taux à venir est un outil à part entière, le *forward guidance*.

:::point id=P1 type=nombre reponse="-0.4" tolerance="0.05"
Exemple fictif. La veille, le marché attendait des taux à un an de $2{,}8$, $3{,}2$ et $3{,}6$ %. Le lendemain, il attend $3{,}0$, $2{,}9$ et $2{,}5$ %. La prime de terme ne bouge pas. De combien de points le taux à $3$ ans a-t-il varié, avec son signe ?
:::

## 10 h. Deux banques, deux mandats {#S2}

:::definition id=def-mandats titre="Le mandat"
Le **mandat** est le but que la loi donne à la banque centrale. **BCE** : la stabilité des prix d'abord ; elle soutient les autres politiques de l'Union sans préjudice de ce but. **Réserve fédérale** : l'emploi maximal et la stabilité des prix, au même rang. Toutes deux visent $2$ % d'inflation, dans la durée et non chaque mois.
:::

La BCE mesure l'inflation avec l'IPCH, l'indice de prix commun à l'Europe. La Réserve fédérale suit l'indice des prix de la consommation des comptes nationaux, le PCE. La loi américaine cite aussi des taux longs modérés, un but dont on parle peu.

:::attention
$2$ % est une cible, pas un plafond. Une inflation installée à $1$ % est un écart, elle aussi, et peut justifier une baisse.
:::

:::exemple titre="Le choc qui divise"
Exemple fictif. L'énergie double : inflation $6$ %, chômage en hausse. Que conseille chaque mandat ?

--- solution ---

1. Les prix demandent de freiner. L'emploi demande de soutenir.
2. Mandat « prix d'abord » : freiner, en étalant l'effort dans le temps si l'on peut.
3. Mandat double : peser les deux. Rien ne dit d'avance lequel l'emporte.
4. Avec un choc de **demande**, la question ne se pose pas : les deux buts réclament le même geste.
:::

Dans une union monétaire, un seul taux sert à tous. La banque centrale regarde l'inflation de la zone entière. Le taux réel, lui, change d'un pays à l'autre.

:::point id=P2 type=nombre reponse="-1.5" tolerance="0.05" unite="%"
Exemple fictif. Dans une union monétaire, le taux est de $3{,}2$ %. L'inflation est de $0{,}6$ % dans un premier pays, de $4{,}8$ % dans un second. Quel est le taux réel dans le second, en %, au dixième et avec son signe ?
:::

## 11 h. Le prix d'une nuit {#S3}

:::definition id=def-couloir titre="Le couloir"
Le guichet de **dépôt** de la banque centrale rémunère l'argent en trop : c'est un plancher. Son guichet de **prêt**, contre des titres en garantie, dépanne pour une nuit : c'est un plafond. Entre les deux, les banques fixent librement leur taux.
:::

La BCE publie trois taux, du plus bas au plus haut : la **facilité de dépôt**, les **opérations principales de refinancement** (des prêts d'une semaine), la **facilité de prêt marginal** (une nuit). Elle pilote par le premier. La Réserve fédérale annonce une fourchette pour le taux entre banques.

:::attention
Un prêteur qui n'a pas de compte à la banque centrale, un fonds par exemple, ne peut pas frapper au guichet de dépôt. Il accepte parfois un peu moins que le plancher. Le bord est solide, pas étanche.
:::

Ces taux sont annuels. Sur ce marché, on compte en année de $360$ jours, sans composer : pour $n$ nuits, intérêts $=$ montant $\times$ taux $\times\ n/360$.

:::exemple titre="Refuser 2,20 %"
Exemple fictif. Une banque a $100$ M€ en trop pour une nuit. Guichet de dépôt : $2{,}50$ %. Une autre banque offre $2{,}20$ %. Que perdrait-on à accepter ?

--- solution ---

1. Écart : $0{,}30$ %, soit $300\,000$ € sur un an.
2. Une nuit : $300\,000 / 360 \approx 833$ €.
3. Personne n'a interdit $2{,}20$ %. Mais chaque nuit à ce prix coûterait $833$ €.
:::

:::point id=P3 type=nombre reponse="72000" unite="€"
Exemple fictif. Une banque dépose $80$ M€ à la banque centrale pendant $9$ nuits, à $3{,}6$ % par an. Année de $360$ jours, intérêts non composés. Combien d'intérêts reçoit-elle, en € ?
:::

## 14 h. De la réunion au chantier {#S4}

:::definition id=def-transmission titre="La transmission"
Le chemin d'une décision de taux jusqu'aux prix. Quatre voies : les **intérêts** des dettes déjà signées, le **crédit nouveau**, la **monnaie**, le **prix des actifs**. Par chacune, une hausse tend à réduire les dépenses, puis à ralentir les prix.
:::

L'effet est lent. Les contrats à taux fixe ne bougent pas avant leur terme, les projets engagés se finissent, et les prix réagissent en dernier. On compte en trimestres, souvent plus d'un an. Une dette à taux variable, elle, réagit tout de suite.

:::exemple titre="Un salaire, deux logements"
Exemple fictif. Un couple rembourse $1\,000$ € par mois pendant $20$ ans. Combien la banque prête-t-elle à $2$ %, puis à $4$ % ?

--- solution ---

1. Somme prêtée : $M \times \dfrac{1 - (1 + i/12)^{-240}}{i/12}$, avec $M = 1\,000$.
2. À $2$ % : environ $197\,700$ €. À $4$ % : environ $165\,000$ €.
3. $165{,}0 / 197{,}7 - 1 \approx -16{,}5$ %, sans que le salaire ait changé.
:::

Pour une action, la même hausse passe par le taux exigé. Avec un dividende $D$ dans un an, qui grandit ensuite de $g$ par an, la valeur est $\dfrac{D}{k - g}$. Avec $D = 5$ €, $g = 3$ % et $k = 8$ %, elle vaut $100$ € ; avec $k = 10$ %, $71{,}4$ €.

:::finance sans_donnees="mécanisme qualitatif, sans série chiffrée"
Hausse plus **petite** que prévu, si rien d'autre ne change :

- **Obligations d'État** : leur prix tend à monter, par le taux du marché.
- **Actions** : leur cours tend à monter, par le taux exigé.
- **Monnaie** : elle tend à baisser, ses placements paieront moins que prévu.
- **Contrat à taux fixe** : rien ne change avant son terme.
:::

:::point id=P4 type=nombre reponse="16.7" tolerance="0.05" unite="%"
Exemple fictif. Une action versera $4{,}20$ € dans un an, puis $2$ % de plus chaque année. Le taux exigé passe de $9$ à $8$ %. De combien sa valeur varie-t-elle, en %, au dixième et avec son signe ?
:::

## 16 h. Quand le taux ne suffit plus {#S5}

Un taux ne peut pas descendre très loin sous zéro : les déposants finiraient par préférer les billets. Quelques banques centrales sont allées un peu en dessous, sans insister.

:::definition id=def-achats titre="Achats d'actifs, réduction du bilan"
**Achats d'actifs** (*quantitative easing*) : la banque centrale achète des obligations longues et les paie en **réserves**, l'argent que les banques ont sur leur compte chez elle. Leur prix monte, leur taux baisse. **Réduction du bilan** (*quantitative tightening*) : elle laisse arriver ses titres à échéance sans tout replacer.
:::

Le vendeur ne reçoit pas un cadeau. Il échange un titre contre de l'argent, au prix du marché. Si le vendeur est un fonds, l'argent arrive sur son compte en banque : les dépôts des clients augmentent aussi. Ceux qui possédaient déjà ces obligations profitent de la hausse des prix.

:::attention
L'effet passe pour une bonne part par l'annonce. Un marché qui apprend l'arrivée, ou le départ, d'un gros acheteur n'attend pas la première opération pour changer les prix.
:::

:::point id=P5 type=nombre reponse="585" unite="Md€"
Exemple fictif. Une banque centrale détient $640$ Md€ d'obligations. Dans l'année, $90$ Md€ lui sont remboursés et elle en rachète $35$ Md€. Combien en détient-elle à la fin, en Md€ ?
:::

## 18 h. Trop haut, ou trop bas ? {#S6}

Un taux de $6$ % freine si les prix montent de $2$ %, et pousse s'ils montent de $9$ %. Le taux réel est le premier juge.

:::definition id=def-taylor titre="La règle de Taylor"
$i = r^* + \pi + 0{,}5\,(\pi - \pi^*) + 0{,}5\,z$, tout en %. $r^*$ : taux réel **neutre**, celui qui ne freine ni ne pousse. $\pi$ : inflation. $\pi^*$ : cible, ici $2$. $z$ : écart de production.
:::

Quand $\pi$ monte d'un point, la règle ajoute $1 + 0{,}5 = 1{,}5$ point. Le taux réel monte donc aussi, et freine. Avec un coefficient de $1$, le taux réel resterait sur place.

:::exemple titre="La note d'Estrande"
Exemple fictif. $r^* = 1$, $\pi = 2{,}5$, $z = -1$. Quel taux la règle indique-t-elle ?

--- solution ---

1. $1 + 2{,}5 = 3{,}5$.
2. Inflation au-dessus de la cible : $0{,}5 \times 0{,}5 = 0{,}25$. Activité : $0{,}5 \times (-1) = -0{,}5$.
3. $3{,}5 + 0{,}25 - 0{,}5 = 3{,}25$ %.
:::

:::attention
$r^*$ et $z$ ne se mesurent pas, ils s'estiment. Un point d'erreur sur le premier déplace le résultat d'un point entier. La règle peut aussi indiquer un taux négatif : c'est là que les achats d'actifs prennent le relais.
:::

:::point id=P6 type=nombre reponse="10" unite="%"
Exemple fictif. $r^* = 1$, inflation $6$ %, cible $2$ %, écart de production $+2$ %. Quel taux la règle de Taylor indique-t-elle, en % ?
:::

## Comme en entretien {#S7}

:::exemple titre="La courbe s'aplatit, qui perd ?"
Exemple fictif. Le taux à $2$ ans prend $0{,}80$ point, celui à $10$ ans $0{,}30$. Durations modifiées : $1{,}9$ et $8{,}5$. Quelle obligation perd le plus ?

--- solution ---

1. **Comment y penser.** Une perte est un produit : le mouvement fois la sensibilité.
2. $2$ ans : $-1{,}52$ %. $10$ ans : $-2{,}55$ %.
3. **À voix haute.** « La courbe s'aplatit, mais l'obligation à dix ans perd davantage : son taux a peu bougé, et elle est quatre fois plus sensible. »
:::

:::exemple titre="Fixe ou variable ?"
Exemple fictif. $50$ M€ pour cinq ans. Fixe : $3{,}6$ %. Variable : $3{,}0$ % cette année ; le marché attend ensuite $3{,}3$, $3{,}6$, $3{,}6$ et $3{,}5$ %. Lequel est le moins cher ?

--- solution ---

1. **Comment y penser.** Le taux fixe contient déjà les hausses attendues.
2. Moyenne du variable : $17 / 5 = 3{,}4$ %. Écart attendu : $0{,}2$ point, soit $100\,000$ € par an.
3. **À voix haute.** « En moyenne, le variable ferait gagner deux dixièmes, pas six. À vous de dire si la tranquillité vaut cent mille euros par an. »
:::

:::resume
- Taux long : moyenne des taux courts attendus, plus une prime de terme. Seule la surprise le déplace.
- BCE : les prix d'abord. Réserve fédérale : emploi et prix au même rang. Cible commune, $2$ %.
- Taux d'une nuit : entre le guichet de dépôt et le guichet de prêt.
- Transmission : dettes signées, crédit nouveau, monnaie, prix des actifs. Les prix réagissent en dernier.
- Achats d'actifs : un titre contre des réserves, le taux long baisse, le vendeur n'est pas plus riche.
- Taylor : $1{,}5$ point de taux par point d'inflation, un demi-point par point d'activité.
:::

:::references
- [cfa-programme] couvre : la place de la politique monétaire dans la formation d'un analyste, vue d'ensemble.
- [bkm-investments] couvre : le lien entre les décisions de taux et les marchés d'actions et d'obligations.
:::

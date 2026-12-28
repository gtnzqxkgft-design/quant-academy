## Un mois ne se tient pas tranquille {#S1}

:::presentation
Vingt pannes en mai, vingt-six en juin : + 30 %. Le directeur veut rompre un contrat à 40 000 € ce soir. Ce chapitre t'apprend à dire si un nombre a vraiment bougé, ou s'il a seulement remué comme il remue tous les mois. Tu sauras calculer la bande du hasard habituel, comparer deux mois, lire un tableau de vingt indicateurs sans accuser personne pour rien, et reconnaître quand tu ne pouvais tout simplement rien voir.
:::

:::objectifs
- Calculer la bande du hasard habituel et la distance d'un mois à sa moyenne, en écarts-types.
- Choisir entre la racine de la moyenne et l'écart-type mesuré sur ses propres mois.
- Comparer deux nombres qui bougent tous les deux.
- Prévoir les faux signaux quand on surveille vingt indicateurs.
- Dire ce que l'on n'a pas pu voir, et cumuler des mois pour mieux voir.
:::

Les parcs, comptages, clients et sociétés de ce chapitre sont des exemples fictifs. Un parc d'attractions a compté $20$ pannes de manège par mois en moyenne sur un an. Aucune n'est dangereuse : la sécurité ne se joue pas à deux écarts-types, on arrête la machine d'abord.

Le hasard bouge plus qu'on ne le croit. Dans un vrai relevé, un mois à $16$ suit un mois à $24$ sans aucune raison. Un relevé inventé de tête est presque toujours trop sage.

:::propriete id=prop-racine titre="L'écart-type d'un comptage"
Un nombre d'événements **rares et sans lien** entre eux, dont la moyenne est $m$, a pour écart-type environ $\sqrt m$.
:::

:::demonstration de=prop-racine
**Idée.** Beaucoup d'occasions, chacune peu probable : c'est une loi binomiale où $1-p$ ne compte presque plus.

1. Avec $n$ occasions de probabilité $p$, la moyenne vaut $m = np$ et l'écart-type $\sqrt{np(1-p)}$.
2. Si $p$ est petit, $1-p$ est proche de $1$ : l'écart-type est proche de $\sqrt{np} = \sqrt m$.
3. Exemple : $600$ journées de manège à une chance sur $30$. L'écart-type exact vaut $4{,}40$, la racine de la moyenne $4{,}47$.
:::

:::definition id=def-bande titre="Bande du hasard habituel"
La **bande du hasard habituel** va de la moyenne moins deux écarts-types à la moyenne plus deux écarts-types. Pour un comptage d'événements rares et sans lien, de moyenne $m$ :
$$\text{de } m - 2\sqrt m \ \text{ à } \ m + 2\sqrt m.$$

Quand rien n'a changé, environ $95$ mois sur $100$ tombent dans la bande.
:::

Le repère des deux écarts-types vient de la courbe en cloche. Il convient dès que la moyenne dépasse une dizaine environ ; en dessous, il reste un ordre de grandeur utile. La moyenne de douze mois est elle-même un peu incertaine, mais elle bouge environ trois fois et demie moins qu'un mois seul.

La **distance** d'un mois à sa moyenne se compte en écarts-types : $\dfrac{x - m}{\sqrt m}$. Au-delà de $2$, dans un sens ou dans l'autre, c'est un **signal, à vérifier**. En deçà, on ne sait pas encore. Les rapports appellent « significatif » un écart au-delà du hasard habituel. Le mot ne veut pas dire « important ».

:::exemple titre="Juin : 26 pannes pour une moyenne de 20"
Le directeur compare juin à mai et trouve $+30$ %. Que lui répondre ?

--- solution ---
1. Le repère est la moyenne des douze mois d'avant, $20$. Mai n'est qu'un mois, aussi instable que juin.
2. Écart-type d'un mois : $\sqrt{20} \approx 4{,}5$. La bande va de $11$ à $29$.
3. Distance de juin : $\dfrac{6}{4{,}5} \approx 1{,}3$ écart-type.
4. Juin est dans la bande. Un mois à $26$ ou plus arrive environ une fois sur neuf sans aucun changement.
:::

:::attention
Un pourcentage ne dit rien de la force d'un signal. Passer de $4$ à $6$ fait $+50$ % et un écart-type. Passer de $2\,500$ à $2\,700$ fait $+8$ % et quatre écarts-types.
:::

:::point id=P1 type=nombre reponse="255" unite="ampoules"
Dans un grand port, $289$ ampoules grillent par mois en moyenne, une par une et sans lien. Quel est le **bas** de la bande du hasard habituel ?
:::

## Ta bande à toi {#S2}

Le parc du lac compte lui aussi $20$ pannes par mois en moyenne. Ses douze derniers mois : $12$, $31$, $9$, $35$, $18$, $14$, $33$, $11$, $28$, $10$, $24$, $15$. Trois mois dépassent $29$, et pourtant rien n'a changé. Sa ligne électrique est fragile : un orage arrête dix manèges d'un coup.

:::definition id=def-propre titre="La bande tirée de son propre passé"
Quand les événements viennent **en paquets**, ou quand on **mesure** une quantité au lieu de compter des événements, la racine ne vaut plus. On prend une douzaine de périodes où rien n'a changé, on calcule leur moyenne $\bar x$ et leur écart-type $s$. La bande va de $\bar x - 2s$ à $\bar x + 2s$.
:::

Dans un tableur, $s$ s'obtient avec `ECARTYPE.STANDARD`. Ici, $s = 9{,}66$ : la bande monte à $39{,}3$ pannes, et un mois à $32$ est à $1{,}2$ écart-type seulement.

Comparer $s$ à $\sqrt{\bar x}$ est un bon test. S'ils se ressemblent, la racine convient. Si $s$ est bien plus grand, les événements sont liés. S'il est bien plus petit, demande comment on compte.

La racine a un autre piège. Prendre la racine de $10\,000$ € donne $100$ € ; prendre celle de $10$ k€ donne $3{,}16$ k€. Le résultat dépend de l'unité, donc il ne veut rien dire. La règle ne vaut que pour un **nombre d'événements**.

:::attention
Une saison n'est pas une surprise. Si les entrées triplent chaque été, compare août aux mois d'août passés.
:::

:::point id=P2 type=nombre reponse="2.5" tolerance="0.05"
Les coupures d'un réseau de fontaines arrivent en paquets, à chaque travaux. Sur douze mois sans changement : moyenne $36$, écart-type mesuré $12$. Ce mois-ci : $66$. À combien d'écarts-types de la moyenne est-ce ?
:::

## Deux mois qui bougent tous les deux {#S3}

Parfois, on n'a pas de moyenne : seulement deux mois. Chacun bouge. Dans un parc où rien ne change, à $20$ pannes par mois en moyenne, deux mois pris au hasard diffèrent de $6$ ou plus environ $38$ fois sur $100$.

:::propriete id=prop-ecart titre="L'écart-type d'une différence"
Pour deux comptages $a$ et $b$ d'événements rares, sans lien entre eux :
$$\text{écart-type de } (b - a) \approx \sqrt{a + b}.$$
:::

:::demonstration de=prop-ecart
**Idée.** Quand deux quantités sont indépendantes, leurs variances s'ajoutent, même si on les soustrait.

1. La variance d'un comptage est à peu près sa moyenne, que l'on estime par le comptage lui-même : $a$, puis $b$.
2. Soustraire revient à ajouter l'opposé, et l'opposé a la même variance.
3. La variance de $b - a$ vaut donc environ $a + b$, et l'écart-type $\sqrt{a + b}$.
:::

De $20$ à $26$ : $\sqrt{46} \approx 6{,}8$, soit $0{,}9$ écart-type. De $20$ à $45$ : $\sqrt{65} \approx 8{,}1$, soit $3{,}1$ écarts-types. Le second mérite une enquête.

Pour deux **parts** mesurées sur $n$ réponses chacune, tirées au hasard, on ajoute de même les deux variances. L'écart-type de $\hat p_2 - \hat p_1$ vaut :
$$\sqrt{\frac{\hat p_1(1-\hat p_1)}{n} + \frac{\hat p_2(1-\hat p_2)}{n}}.$$

:::exemple titre="5 % puis 8 % de mécontents"
On interroge $400$ visiteurs en mai et $400$ en juin, tirés au hasard. Les mécontents passent de $5$ % à $8$ %. Est-ce visible ?

--- solution ---
1. Les deux variances : $\dfrac{0{,}05 \times 0{,}95}{400} \approx 0{,}000119$ et $\dfrac{0{,}08 \times 0{,}92}{400} = 0{,}000184$.
2. Leur somme : $0{,}000303$. Sa racine : $0{,}0174$, soit $1{,}7$ point.
3. L'écart de $3$ points fait $\dfrac{3}{1{,}74} \approx 1{,}7$ écart-type : on ne sait pas encore.
4. Avec quatre fois plus de réponses et les mêmes pourcentages, l'écart ferait deux fois plus d'écarts-types : un signal.
:::

:::attention
Quand un an de recul existe, compare à la moyenne de l'année plutôt qu'au mois d'avant. Un mois à $12$ suivi d'un mois à $22$ fait $+83$ %, alors que $22$ est tout près de la moyenne de $20$.
:::

:::point id=P3 type=nombre reponse="3.3" tolerance="0.05"
Une bibliothèque compte $75$ livres abîmés un trimestre et $121$ le suivant, un par un et sans lien. À combien d'écarts-types se monte cette hausse ? Arrondis au dixième.
:::

## Vingt manèges, un rouge {#S4}

Une case d'un tableau de bord est rouge quand le mois sort de sa bande. Quand rien ne change, cela arrive environ $5$ mois sur $100$. Une case seule se trompe donc rarement. Vingt cases, souvent.

:::propriete id=prop-vingt titre="Au moins un rouge parmi k indicateurs"
Pour $k$ indicateurs sans lien entre eux, chacun rouge avec une probabilité de $5$ % quand rien ne change :
$$P(\text{au moins un rouge}) = 1 - 0{,}95^k,$$
et l'on attend en moyenne $0{,}05\,k$ rouges.
:::

:::demonstration de=prop-vingt
**Idée.** Passer par le contraire : aucun rouge.

1. Un indicateur reste calme avec une probabilité de $0{,}95$.
2. Sans lien entre eux, les $k$ restent calmes ensemble avec une probabilité de $0{,}95^k$.
3. « Au moins un rouge » est le contraire de « aucun rouge » : $1 - 0{,}95^k$.
4. Le nombre de rouges suit une loi binomiale : sa moyenne vaut $0{,}05\,k$.
:::

Avec vingt manèges, on obtient $64$ %. En moyenne, un manège par mois est accusé pour rien. C'est la question déjà rencontrée avec cinquante opérateurs qui jouent à pile ou face : le meilleur d'entre eux paraît doué. Avant de juger un résultat, demande combien on en a regardé.

Devant une case rouge, le geste le moins cher vient en premier : relire la saisie, comparer à la bande des douze derniers mois, revoir le mois suivant, et seulement ensuite payer une recherche de cause. Un rouge de passage disparaît le plus souvent ; un vrai problème finit par revenir.

:::finance sans_donnees="mécanisme de lecture d'un tableau de suivi, sans chiffre réel"
Une banque suit souvent plusieurs ratios pour un même client, par exemple sa dette rapportée à son bénéfice. Si l'on en suit vingt et que chacun a sa propre bande, un ratio hors de sa bande est banal. Les premières questions : combien de ratios regarde-t-on, et celui-ci était-il déjà dehors la fois d'avant ? Les ratios d'une même entreprise sont liés entre eux : plusieurs alertes ensemble peuvent venir d'un seul fait. Le calcul ci-dessus, qui les suppose sans lien, n'est alors qu'un repère.
:::

:::point id=P4 type=nombre forme=probabilite reponse="0.87" tolerance="0.006"
Un hôpital suit $40$ indicateurs sans lien entre eux. Rien n'a changé. Quelle est la probabilité d'en voir au moins un rouge ? Arrondis au centième.
:::

## Trop peu pour voir {#S5}

Un petit train compte $4$ pannes par mois en moyenne. Le haut de sa bande est $8$. Sa vraie moyenne passe à $6$ : moitié plus de pannes, pour de bon. Pourtant, il ne dépasse $8$ que $15$ % des mois. Six mois sur sept, le tableau reste vert.

:::definition id=def-absence titre="Absence de preuve"
Un résultat **dans la bande** ne prouve pas que rien n'a changé. Il est compatible avec « rien n'a changé », et aussi avec tous les changements trop petits pour sortir de la bande. On écrit : « on ne sait pas encore ».
:::

La bonne question se pose avant de rassurer : si le problème existait, l'aurait-on vu ? Quand la réponse est non, il faut davantage de données. Le plus simple est de cumuler.

Sur $k$ mois sans lien, le total attendu est $km$ et son écart-type $\sqrt{km}$ : ce sont les variances qui s'ajoutent, pas les écarts-types. Le hasard du total grandit moins vite que le total. Un petit excès qui se répète finit donc par se voir.

:::exemple titre="Six mois dans la bande, un total dehors"
Un manège attend $20$ petits arrêts par mois. Il en a eu $25$, $24$, $26$, $25$, $23$ et $27$. A-t-il changé ?

--- solution ---
1. Chaque mois est dans la bande de $11$ à $29$.
2. Total : $150$, pour $120$ attendus.
3. Écart-type du total : $\sqrt{120} \approx 11$.
4. Distance : $\dfrac{30}{11} \approx 2{,}7$ écarts-types. C'est un signal.
:::

Combien de mois faut-il cumuler ? Si la moyenne passe de $a$ à $b$, l'excès attendu après $k$ mois vaut $k(b-a)$. Il dépasse deux écarts-types, $2\sqrt{ka}$, dès que $k > \dfrac{4a}{(b-a)^2}$. À ce moment-là, on n'a encore qu'un peu plus d'une chance sur deux de voir le changement.

:::attention
Le début du cumul se choisit d'après un fait : la date d'un nouveau contrat, d'une nouvelle machine. Faire partir le total juste après le mois le plus bas fabrique un signal à partir de rien.
:::

:::point id=P5 type=nombre reponse="3" tolerance="0.05"
Un phare compte $3$ avaries par mois en moyenne, sans lien entre elles. Sur les $12$ derniers mois, il en a eu $54$ en tout. À combien d'écarts-types du total attendu est-ce ?
:::

## Comme en entretien {#S6}

On te donnera deux nombres et une envie de conclure. Pose trois questions avant de calculer : par rapport à quelle moyenne, avec quel hasard habituel, et combien d'indicateurs regardait-on ? Donne ensuite ta réponse en trois mots possibles : dans la bande, signal à vérifier, ou trop peu pour voir.

:::exemple titre="La règle plus stricte"
Un directeur ne veut plus de rouge qu'au-delà de trois écarts-types. Qu'y gagne-t-il, qu'y perd-il ?

--- solution ---
1. Pour une case où rien ne change, la fausse alerte tombe de $5$ % à $0{,}3$ % des mois. Pour vingt cases ensemble, de $64$ % à $6$ %.
2. Un manège passe vraiment de $20$ à $30$ arrêts par mois. Avec deux écarts-types, il sort de la bande environ $60$ mois sur $100$. Avec trois, environ $25$ sur $100$.
3. La règle stricte crie moins pour rien et voit moins bien. Le choix dépend du coût d'une fausse alerte et du coût d'un mois de retard.
:::

:::attention
Un signal dit que **quelque chose** se passe, il ne dit pas **quoi**. Des pannes plus nombreuses peuvent venir de l'entretien, de l'âge des manèges ou de l'affluence de l'été. Le prochain module de qualité donnera des règles pour suivre un procédé dans le temps.
:::

:::resume
- Un comptage d'événements rares et sans lien bouge d'environ $\sqrt{\text{moyenne}}$. Bande : moyenne plus ou moins deux écarts-types.
- La force d'un signal se lit en écarts-types, pas en pourcentage.
- Paquets, euros, délais : la racine ne vaut plus, on mesure $s$ sur ses mois passés.
- Deux comptages : l'écart-type de la différence est $\sqrt{a+b}$.
- $k$ indicateurs : au moins un rouge pour rien avec une probabilité de $1 - 0{,}95^k$. Pour vingt, $64$ %.
- Dans la bande ne veut pas dire « rien n'a changé ». Cumuler les mois permet de voir de petits changements.
:::

:::references
- [openstax-business-statistics] couvre : la comparaison de deux moyennes ou de deux parts, et le sens d'un résultat statistiquement significatif (en anglais).
:::

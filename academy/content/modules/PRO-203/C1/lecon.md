## Quarante minutes, deux vies {#S1}

:::presentation
Une moyenne tient dans une phrase, et c'est pour cela qu'on signe trop vite. Ce chapitre part de deux devis de dépannage d'ascenseurs qui affichent la même attente moyenne, et montre qu'une même liste de données peut donner trois bonnes réponses différentes : un total à prévoir, un cas ordinaire à raconter, une promesse à tenir. Tu apprends à choisir le nombre d'après la décision, puis à regarder la forme de la liste avant de la résumer.
:::

:::objectifs
- Retrouver un total à partir d'une moyenne, et dire quand elle suffit.
- Calculer une médiane et expliquer pourquoi une valeur extrême ne la déplace pas.
- Calculer un écart-type sur quelques valeurs, puis au tableur, et dire d'où il vient.
- Lire un centile et choisir celui qui protège contre ce que l'on ne peut pas accepter.
- Reconnaître une série symétrique, à deux bosses ou étirée.
:::

Les sociétés, les relevés, les placements et les salaires de ce chapitre sont des exemples fictifs. Voici les vingt attentes qui servent partout, en minutes.

- **Orme** : $30$, $32$, $34$, $35$, $36$, $37$, $38$, $39$, $39$, $40$, $40$, $41$, $41$, $42$, $43$, $44$, $45$, $46$, $48$, $50$.
- **Tilleul** : $14$, $15$, $16$, $17$, $18$, $18$, $19$, $20$, $20$, $21$, $22$, $22$, $23$, $24$, $25$, $26$, $28$, $30$, $182$, $240$.

:::definition id=def-moyenne titre="Moyenne"
La **moyenne** de $n$ valeurs, notée $\bar x$, est leur somme divisée par $n$ :
$$\bar x = \dfrac{\text{somme des valeurs}}{n}, \qquad \text{donc} \qquad \text{somme} = n \times \bar x.$$
Remplacer chaque valeur par la moyenne ne change pas le total.
:::

La moyenne est donc le bon nombre quand la décision dépend d'un **total** : des heures à payer, des litres à acheter, un budget. Elle ne dit pas ce que vit une personne ordinaire. Chez Tilleul, dix-huit attentes sur vingt sont plus courtes que la moyenne.

:::exemple titre="Le budget de l'agent d'accueil"
Un agent payé $27$ € de l'heure guide les visiteurs pendant chaque panne. La tour en compte $200$ par an, de $40$ minutes en moyenne. Combien prévoir ?

--- solution ---

1. Total des attentes : $200 \times 40 = 8\,000$ minutes.
2. En heures : $\dfrac{8\,000}{60} \approx 133{,}3$.
3. Dépense : $\dfrac{8\,000}{60} \times 27 = 3\,600$ €, avec Orme comme avec Tilleul.
:::

:::propriete id=prop-melange titre="Moyenne d'un ensemble de groupes"
Pour réunir deux groupes, on additionne les totaux, puis on divise par le nombre de cas :
$$\bar x = \dfrac{n_1 \bar x_1 + n_2 \bar x_2}{n_1 + n_2}.$$
La moyenne des deux moyennes n'est juste que si les groupes ont le même effectif.
:::

:::point id=P1 type=nombre reponse="6" unite="h"
Exemple fictif : un standard reçoit $90$ appels dans la journée, de $4$ minutes en moyenne. Combien d'heures de conversation cela fait-il en tout ?
:::

## Qui est au milieu ? {#S2}

:::definition id=def-mediane titre="Médiane"
On range les valeurs de la plus petite à la plus grande. La **médiane** est celle du milieu : autant de valeurs avant qu'après.

- Si $n$ est impair, c'est la valeur du rang $\dfrac{n+1}{2}$.
- Si $n$ est pair, on prend le milieu entre les deux valeurs centrales, de rangs $\dfrac n2$ et $\dfrac n2 + 1$.
:::

:::exemple titre="Les deux dépanneurs"
Quelle est l'attente médiane chez chacun ?

--- solution ---

1. Vingt valeurs : on regarde la dixième et la onzième.
2. Orme : $40$ et $40$, donc $40$ minutes. Tilleul : $21$ et $22$, donc $\dfrac{21+22}{2} = 21{,}5$ minutes.
3. Même moyenne, mais l'attente ordinaire est presque deux fois plus courte chez Tilleul.
:::

La médiane ne regarde que les **rangs**. Si la plus longue attente de Tilleul passait de $240$ à $540$ minutes, la moyenne monterait de $\dfrac{300}{20} = 15$ minutes ; la médiane resterait à $21{,}5$.

:::exemple titre="Une faute de frappe"
On découvre que $240$ avait été tapé au lieu de $24$. Que deviennent la moyenne et la médiane de Tilleul ?

--- solution ---

1. Total corrigé : $800 - 240 + 24 = 584$ minutes.
2. Moyenne : $\dfrac{584}{20} = 29{,}2$ minutes, presque onze de moins.
3. $24$ reste dans la moitié haute : la médiane ne bouge pas, $21{,}5$.
:::

:::attention
Trois pièges reviennent. Lire la moyenne comme « ce que vivent la plupart des gens ». Prendre le milieu d'une liste **non rangée**. Faire un budget avec la médiane : elle ignore la durée des cas longs, que l'on paie pourtant.
:::

:::point id=P2 type=nombre reponse="23" unite="min"
Exemple fictif : neuf durées, en minutes, dans l'ordre où elles ont été notées : $27$, $90$, $8$, $31$, $14$, $55$, $20$, $11$, $23$. Quelle est leur médiane ?
:::

## De combien ça bouge {#S3}

Les séries $38$, $39$, $40$, $41$, $42$ et $20$, $30$, $40$, $50$, $60$ ont la même moyenne et la même médiane. Pour dire que la seconde bouge davantage, on regarde les **écarts** à la moyenne. Leur somme vaut zéro pour toutes les séries : les écarts positifs et négatifs se compensent. On les met donc au carré.

:::definition id=def-ecart-type titre="Écart-type de données relevées"
L'**écart-type** de $n$ valeurs, noté $s$, est
$$s = \sqrt{\dfrac{\text{somme des carrés des écarts à } \bar x}{n - 1}}.$$
Il s'exprime dans la même unité que les valeurs. C'est la taille habituelle d'un écart à la moyenne.
:::

Pourquoi $n - 1$ et pas $n$ ? On a déjà utilisé les données pour calculer $\bar x$, et cette moyenne s'est placée au plus près d'elles : les écarts sont un peu trop petits. Diviser par $n - 1$ corrige ce défaut. Avec cent valeurs, la différence se voit à peine.

:::exemple titre="Cinq attentes"
Calculer l'écart-type de $48$, $35$, $37$, $41$, $39$ (en minutes).

--- solution ---

1. Moyenne : $\dfrac{200}{5} = 40$.
2. Écarts : $8$, $-5$, $-3$, $1$, $-1$ ; leur somme vaut bien $0$.
3. Carrés : $64$, $25$, $9$, $1$, $1$ ; somme $100$.
4. $\dfrac{100}{4} = 25$, puis $s = \sqrt{25} = 5$ minutes.
:::

Au tableur, la fonction est `ECARTYPE.STANDARD`. Une fonction voisine, `ECARTYPE.PEARSON`, divise par $n$. Selon la version, le nom peut changer un peu.

:::attention
Un grand écart-type ne veut pas dire que **toutes** les valeurs sont irrégulières. Chez Tilleul, $s \approx 59{,}4$ minutes, mais dix-huit attentes sur vingt sont à moins de $s$ de la moyenne : deux attentes font $90$ % de la somme des carrés. Sans elles, $s \approx 4{,}4$, moins que chez Orme ($5{,}2$).
:::

:::exemple titre="Même rendement moyen, moins d'argent"
Le placement A rapporte $+10$ % puis $+10$ % ; B rapporte $+50$ % puis $-30$ %. On place $100$ € dans chacun, sans frais ni impôt.

--- solution ---

1. A : $100 \times 1{,}1 \times 1{,}1 = 121$ €.
2. B : $100 \times 1{,}5 \times 0{,}7 = 105$ €.
3. La moyenne est de $+10$ % dans les deux cas. Des rendements successifs se multiplient, ils ne s'additionnent pas : plus ils s'écartent de leur moyenne, plus on y perd. En finance, l'écart-type des rendements s'appelle la **volatilité**.
:::

:::point id=P3 type=nombre reponse="6" unite="min"
Exemple fictif : quatre attentes, en minutes : $35$, $35$, $47$, $35$. Quel est leur écart-type $s$ ?
:::

## Ce que l'on peut promettre {#S4}

:::definition id=def-centile titre="Centile"
Le **centile 95** est la plus petite valeur de la liste que $95$ % des cas au moins ne dépassent pas. On range les $n$ valeurs, on calcule $0{,}95 \times n$, on arrondit à l'entier supérieur : c'est le **rang** où lire la valeur. Le centile 90 se lit au rang $0{,}90 \times n$, de la même façon.
:::

:::exemple titre="Quel délai écrire dans le bail ?"
Quels sont les centiles 90 et 95 des deux dépanneurs ?

--- solution ---

1. Rangs : $0{,}90 \times 20 = 18$ et $0{,}95 \times 20 = 19$.
2. Orme : $46$ minutes au rang $18$, $48$ au rang $19$.
3. Tilleul : $30$ minutes au rang $18$, $182$ au rang $19$.
4. Au centile 90, Tilleul gagne ; au centile 95, il perd. Le bail fictif coûte $500$ € à chaque attente de plus d'une heure : ce qui se passe une fois sur dix compte.
:::

:::attention
Le centile 95 n'est pas $95$ % de la plus grande valeur : il compte des **cas**, pas des minutes. Et le tableur, avec `CENTILE.INCLURE`, peut répondre par une valeur située **entre** deux voisines. L'écart est petit quand elles sont proches ; il est grand là où la liste saute, comme chez Tilleul au centile 90 ($45{,}2$ au lieu de $30$). Dis toujours comment tu as compté.
:::

Un centile se choisit **avant** de regarder les résultats, d'après ce que l'on ne peut pas accepter. Sinon, chacun trouve celui qui l'arrange.

:::definition id=def-forme titre="Forme d'une série"
On place les valeurs sur un axe et on regarde.

- **Symétrique** : un tas au centre, les deux côtés se ressemblent. La moyenne et la médiane se suivent.
- **À deux bosses** : deux sortes de cas mélangées. La moyenne peut tomber là où il n'y a personne.
- **Étirée vers le haut** : beaucoup de petites valeurs, quelques très grandes. La moyenne dépasse nettement la médiane.
:::

:::exemple titre="Même moyenne, même écart-type"
Trois séries de dix durées. A : $20$, $30$, six fois $40$, $50$, $60$. B : cinq fois $30$, cinq fois $50$. C : huit fois $35$, deux fois $60$. Comparer leurs moyennes et leurs écarts-types.

--- solution ---

1. Les trois totaux valent $400$ : moyenne $40$.
2. Sommes des carrés : A, $400 + 100 + 100 + 400 = 1\,000$ ; B, $10 \times 100 = 1\,000$ ; C, $8 \times 25 + 2 \times 400 = 1\,000$.
3. Dans les trois cas, $s = \sqrt{\dfrac{1\,000}{9}} \approx 10{,}54$. Pourtant, rien ne se ressemble : deux nombres ne disent pas la forme.
:::

:::point id=P4 type=nombre reponse="31" unite="jours"
Exemple fictif : vingt délais de livraison, rangés, en jours : $3$, $4$, $5$, $5$, $6$, $7$, $8$, $8$, $9$, $10$, $11$, $12$, $13$, $14$, $15$, $17$, $20$, $24$, $31$, $52$. Quel est le centile 95 ?
:::

:::point id=P5 type=ensemble forme=numeros reponse="{1 ; 3}"
Exemple fictif. Quatre services résument leurs délais, en minutes. 1. Moyenne $48$, médiane $25$. 2. Moyenne $60$, médiane $60$. 3. Moyenne $90$, médiane $52$. 4. Moyenne $30$, médiane $32$. Lesquels ont sans doute quelques délais très longs, qui étirent la série vers le haut ? Écris les numéros.
:::

## Comme en entretien {#S5}

On te montre rarement la liste. On te donne une moyenne et on attend une décision. Trois questions suffisent presque toujours : **que veut-on décider** (un total, un cas ordinaire, une promesse) ? **à quoi ressemble la liste** ? **que coûte un cas très mauvais, et combien y en a-t-il eu** ?

:::exemple titre="Signer pour la tour, signer pour le monte-charge"
La tour a $200$ pannes par an. Son bail fictif prévoit $500$ € au locataire à chaque attente de plus d'une heure. Tilleul coûte $2\,000$ € de moins par an. Un monte-charge du sous-sol tombe aussi en panne, mais aucune pénalité ne s'applique : seul un agent payé à l'heure attend à côté. Que signer ?

--- solution ---

1. Pour la tour : $2$ attentes sur $20$ dépassent une heure chez Tilleul. Si cette part se maintient, cela fait $20$ par an, donc $10\,000$ € pour économiser $2\,000$ €. On signe Orme.
2. Pour le monte-charge : la dépense suit le total des minutes, donc la moyenne, la même chez les deux. On signe le moins cher, Tilleul.
3. Mêmes données, deux signatures : c'est la question qui choisit le nombre.
:::

Il reste une réserve. Vingt relevés, c'est peu : la vraie part de longues attentes pourrait être plus petite, ou plus grande, qu'une sur dix. Ici, quatre longues attentes par an suffisent à effacer l'économie : la marge est large. Le troisième chapitre apprend à la chiffrer.

:::resume
- Moyenne : elle garde le total. Bonne pour un budget, muette sur le cas ordinaire.
- Médiane : la valeur du milieu d'une liste rangée. Elle suit les rangs, pas les extrêmes.
- Écart-type $s$ : écarts au carré, somme divisée par $n - 1$, racine. Deux cas peuvent le faire à eux seuls.
- Centile 95 : rang $0{,}95 \times n$ arrondi au-dessus. Il se choisit d'après ce que l'on ne peut pas accepter.
- Forme : regarder avant de résumer. Même moyenne et même écart-type ne font pas la même série.
:::

:::references
- [openstax-business-statistics] couvre : la moyenne, la médiane, l'écart-type, les centiles et la forme d'une série, avec de nombreux exercices ; en anglais.
:::

## Régler la machine {#S1}

:::presentation
L'étiquette dit $500$ g. La machine, elle, ne dit jamais deux fois la même chose : $498$, $505$, $501$… Où faut-il la régler pour tenir la promesse sans offrir du miel à tout le monde ? Une courbe répond à cette question, et à bien d'autres : horaires, stocks, défauts de fabrication. Mal employée, elle annonce des colis livrés avant leur commande et des pertes « impossibles » qui arrivent quand même. Tu apprends ici à t'en servir, et à la refuser.
:::

:::objectifs
- Dire pourquoi beaucoup de mesures se rangent en cloche, et ce qui casse la cloche.
- Compter une part avec $68$, $95$ et $99{,}7$ %, d'un seul côté ou des deux.
- Mesurer une distance en écarts-types, et comparer deux machines.
- Demander une part ou un réglage au tableur, sans se tromper de côté.
- Repérer des délais, des montants ou des mélanges que la cloche décrit mal.
:::

Une coopérative de miel (exemple fictif) règle sa machine sur $502$ g. Sur vingt pots pesés à la suite, sept font moins de $500$ g. Le réglage n'est pas un plancher : c'est un centre, et le hasard pousse des deux côtés.

Prenons quatre petits hasards qui ajoutent ou retirent chacun $1$ g, à pile ou face. Il y a $2^4 = 16$ scénarios. Un seul mène à $+4$ g. Six ramènent exactement au réglage. Le milieu gagne parce que plus de chemins y conduisent.

:::definition id=def-cloche titre="La loi normale"
Quand un résultat est la somme de **nombreuses petites causes**, sans lien entre elles, et dont **aucune ne domine**, ses valeurs se répartissent à peu près en forme de cloche. Le modèle de cette cloche s'appelle la **loi normale**. Deux nombres la fixent :

- son centre $m$, la moyenne du modèle ;
- son écart-type $\sigma$, qui dit sa largeur.

La surface sous la courbe, entre deux valeurs, est la **part des cas** attendue entre elles. La surface totale vaut $100$ %.
:::

D'autres courbes ressemblent à une cloche. Dans ce chapitre, « en cloche » veut dire : suit une loi normale.

Que de telles sommes mènent à cette loi est admis ici ; c'est démontré dans un cours de probabilités plus avancé. « Normale » est ici un nom, pas un jugement : des données qui ne suivent pas cette loi n'ont rien d'anormal.

:::attention
Une loi normale est un **modèle** : aucune donnée réelle ne la suit exactement. On écrit $m$ et $\sigma$ pour le modèle, $\bar x$ et $s$ pour ce que l'on a mesuré. En pratique, on règle la cloche avec les nombres mesurés, puis on regarde si elle ressemble aux données.
:::

Deux choses peuvent casser la cloche. Une cause qui pèse plus que toutes les autres réunies : un passage à niveau fermé une fois sur quatre coupe les trajets en deux groupes. Ou des causes qui bougent ensemble : une chaleur inhabituelle change tous les pots de l'après-midi dans le même sens.

## Compter en écarts-types {#S2}

:::propriete id=prop-trois titre="68, 95, 99,7"
Pour toute loi normale, on trouve environ :

- $68$ % des cas à moins d'**un** écart-type du centre ;
- $95$ % à moins de **deux** écarts-types ;
- $99{,}7$ % à moins de **trois** écarts-types.
:::

La cloche est symétrique. Ce qui sort d'une zone se partage donc en deux moitiés égales : à plus de deux écarts-types, il y a $5$ % des cas, dont $2{,}5$ % de chaque côté.

:::exemple titre="Le réglage à 508"
La machine a un écart-type de $4$ g. Elle est réglée sur $508$ g. Quelle part des pots pèse moins de $500$ g ?

--- solution ---

1. Distance : $508 - 500 = 8$ g, soit deux écarts-types.
2. Hors de cette zone : $100 - 95 = 5$ %.
3. Du côté des trop légers : $5 \div 2 = 2{,}5$ %.

Un tableur donne $2{,}3$ %. La règle est arrondie : pour laisser exactement $2{,}5$ % d'un côté, il faut $1{,}96$ écart-type. Dans ce module, on prend $2$.
:::

Monter le réglage protège de moins en moins. De $504$ à $508$ g, on évite environ $135$ pots trop légers sur $1\,000$. De $508$ à $512$ g, pour la même quantité de miel, on n'en évite plus qu'une vingtaine. On ne vise pas zéro défaut : on choisit la part que l'on accepte.

:::definition id=def-cote titre="La cote"
La **cote** d'une valeur $x$ est sa distance au centre, comptée en écarts-types :
$$z = \dfrac{x - m}{\sigma}.$$
Elle est positive au-dessus du centre, négative en dessous, et n'a pas d'unité. Les rapports en anglais l'appellent *z-score*.
:::

:::exemple titre="Deux ateliers, un seul risque"
L'atelier A est réglé sur $508$ g avec un écart-type de $4$ g ; l'atelier B sur $505$ g avec $2{,}5$ g. Lequel envoie la plus grande part de ses pots sous $500$ g ?

--- solution ---

1. Atelier A : $z = \dfrac{500 - 508}{4} = -2$.
2. Atelier B : $z = \dfrac{500 - 505}{2{,}5} = -2$.
3. Les deux cotes sont égales : les deux parts aussi, environ $2{,}3$ %. B y arrive avec $3$ g de miel en moins par pot, parce que sa machine est plus régulière.
:::

La cote compare aussi des choses qui n'ont pas la même échelle : une note de droit et une note de marketing, un retard et une perte. Une grande cote dit « loin du centre, pour ce groupe ». Pour la traduire en part des cas avec $68$, $95$ et $99{,}7$ %, il faut en plus que le groupe soit en cloche.

:::point id=P1 type=nombre reponse="2.5" tolerance="0.25" unite="%"
Des bougies durent en moyenne $40$ heures, avec un écart-type de $3$ heures, en cloche (exemple fictif). Quelle part des bougies s'éteint avant $34$ heures, en % ? Utilise la règle « $68$, $95$, $99{,}7$ ».
:::

:::point id=P2 type=nombre reponse="-1.5"
Une course dure en moyenne $70$ secondes, avec un écart-type de $6$ secondes. Quelle est la cote d'une course de $61$ secondes ? Donne-la avec son signe.
:::

## Demander au tableur {#S3}

Le seuil tombe rarement sur un nombre entier d'écarts-types. Le tableur prend alors le relais. Encadre quand même la réponse avant de taper la formule : entre zéro et un écart-type sous le centre, il reste entre $16$ et $50$ % des cas en dessous.

:::definition id=def-part titre="Trouver une part au tableur"
1. Écris la question sous la forme « quelle part est **en dessous** de ce seuil ? ».
2. Tape `=LOI.NORMALE.N(seuil ; moyenne ; écart-type ; VRAI)`. Le mot `VRAI` demande la part cumulée, tout ce qui se trouve sous le seuil.
3. Au-dessus d'un seuil : $1$ moins le résultat.
4. Entre deux seuils : la part sous le plus grand, moins la part sous le plus petit.
5. Passe en pour cent, puis relis le résultat avec le dessin de la cloche.
:::

Selon la version, le nom de la fonction peut changer un peu.

:::exemple titre="Trop légers, trop lourds"
Réglage $508$ g, écart-type $4$ g. Sous $500$ g, un pot est trop léger ; au-delà de $515$ g, il ne se ferme plus. Quelle part des pots est bonne ?

--- solution ---

1. `=LOI.NORMALE.N(515 ; 508 ; 4 ; VRAI)` rend `0,9599`.
2. `=LOI.NORMALE.N(500 ; 508 ; 4 ; VRAI)` rend `0,0228`.
3. Entre les deux : $0{,}9599 - 0{,}0228 = 0{,}9371$, soit $93{,}7$ %.
:::

:::definition id=def-reglage titre="Trouver un réglage au tableur"
On connaît la part acceptée, on cherche le seuil. C'est la question inverse.

1. `=LOI.NORMALE.INVERSE.N(part ; 0 ; 1)` rend la **cote** qui laisse cette part en dessous.
2. Multiplie la cote par l'écart-type : tu obtiens la marge, dans l'unité de la mesure.
3. Place l'étiquette sous le réglage, de cette marge.
:::

:::exemple titre="Au plus 1 % de pots trop légers"
Étiquette $500$ g, écart-type $4$ g. Quel est le réglage le plus bas ?

--- solution ---

1. `=LOI.NORMALE.INVERSE.N(0,01 ; 0 ; 1)` rend $-2{,}33$.
2. Marge : $2{,}33 \times 4 \approx 9{,}3$ g.
3. Réglage : $500 + 9{,}3 = 509{,}3$ g, au dixième le plus proche. Inutile de monter à $512$. À l'atelier, on arrondit plutôt vers le haut, pour ne pas rogner la promesse.
:::

:::point id=P3 type=nombre reponse="27.4" tolerance="0.05" unite="%"
Des trajets durent en moyenne $22$ minutes, avec un écart-type de $5$ minutes, en cloche (exemple fictif). `=LOI.NORMALE.N(25 ; 22 ; 5 ; VRAI)` rend `0,7257`. Quelle part des trajets dure plus de $25$ minutes, en %, au dixième ?
:::

## Quand la cloche ment {#S4}

Le tableur ne vérifie rien. Donne-lui des délais de $3{,}5$ jours en moyenne, avec un écart-type de $3{,}2$ jours : il annoncera tranquillement des colis partis avant leur commande.

:::definition id=def-pas-cloche titre="Trois signes d'alerte"
- **Un bord proche** : un délai, un montant ou un nombre de pannes ne descend pas sous zéro.
- **Une queue d'un seul côté** : quelques valeurs énormes, sans équivalent de l'autre côté.
- **Un mélange de groupes** : deux machines, deux publics, donc deux bosses.

Test rapide : calcule la moyenne moins deux écarts-types. Si le résultat est impossible, la cloche ne convient pas.
:::

Ce test écarte une cloche, il n'en prouve aucune. Quand il passe, on regarde encore l'histogramme.

:::exemple titre="Trois cents délais d'expédition"
Exemple fictif, données simulées. Moyenne $3{,}48$ jours, écart-type $3{,}17$ jours. Que donne la comparaison avec une cloche ?

--- solution ---

1. Moyenne moins deux écarts-types : $3{,}48 - 6{,}34 = -2{,}86$ jours. Impossible.
2. À moins d'un écart-type de la moyenne : $266$ délais sur $300$, soit $89$ %, au lieu de $68$ %.
3. Au-delà de trois écarts-types : cinq délais, là où la cloche en attendait moins d'un.

Les délais courts s'entassent près de zéro et quelques-uns traînent. Pour promettre une date, on range les délais relevés et on lit celui que $95$ % des colis ne dépassent pas.
:::

:::definition id=def-bords titre="Un bon total ne dit rien des bords"
Une cloche peut tomber à peu près juste près du centre et se tromper lourdement loin de lui. Avant de citer une probabilité minuscule, on compte les cas réels au-delà de trois écarts-types et on compare au nombre annoncé.
:::

:::finance faits="spy_2025_nb_rendements,spy_2025_moyenne_pct,spy_2025_ecart_type_pct,spy_2025_nb_hors_2pct,spy_2025_max_pct,spy_2025_min_pct"
SPY est un fonds coté qui suit un indice de $500$ grandes sociétés américaines. En 2025, ses 250 rendements quotidiens, calculés avec des cours ajustés des dividendes, ont une moyenne de 0,0727 % et un écart-type de 1,2275 %.

Une cloche réglée sur ces deux nombres annonce $26$ séances à plus de $2$ %, en hausse ou en baisse. Il y en a eu 14. Elle annonce aussi que rien de comparable à la séance du 9 avril 2025, +10,50 %, ne devrait se voir : sa cote dépasse $8$. La plus forte baisse, −5,85 % le 4 avril 2025, a une cote de $-4{,}8$.

Les deux erreurs ont la même cause. Beaucoup de séances calmes et quelques séances énormes donnent un écart-type qui ne décrit ni les unes ni les autres. Ces chiffres décrivent le passé ; ils n'annoncent rien pour la suite.
:::

:::attention
Trois erreurs reviennent sans cesse. Oublier de couper $5$ % en deux quand un seul côté compte. Lire la part **en dessous** comme si elle était au-dessus. Utiliser la cloche pour des délais, des pannes rares ou des montants, parce que la formule existe.
:::

:::point id=P4 type=nombre reponse="-12" unite="min"
Des attentes au guichet ont une moyenne de $6$ minutes et un écart-type de $9$ minutes (exemple fictif). Pour tester la cloche, calcule la moyenne moins deux écarts-types, avec son signe.
:::

## Comme en entretien {#S5}

On te demandera rarement la formule. On te demandera un nombre, une raison, et ce qui le rendrait faux.

:::exemple titre="Rester à 506 g"
Étiquette $500$ g, au plus $2{,}5$ % de pots trop légers, écart-type actuel $4$ g. Le directeur veut régler sur $506$ g au lieu de $508$. Il vend $200\,000$ pots par an, et le miel revient à $8$ € le kilo. Que vaut une machine plus régulière ?

--- solution ---

1. La marge de $6$ g doit contenir deux écarts-types : $\sigma = 3$ g au plus.
2. Économie : $2$ g par pot, soit $400$ kg par an.
3. En euros : $400 \times 8 = 3\,200$ € par an. Une révision moins chère que cela se paie toute seule.
:::

Quand le client juge le poids **moyen** d'un carton, les écarts se compensent. Les variances de pots sans lien s'additionnent : pour $16$ pots d'écart-type $4$ g, l'écart-type du total est $\sqrt{16 \times 16} = 16$ g, donc celui de la moyenne $16 \div 16 = 1$ g. Un réglage de $502$ g suffit alors, le même qui était mauvais pour des pots jugés un par un.

:::resume
- Beaucoup de petites causes sans lien, aucune ne domine : une cloche, fixée par son centre $m$ et son écart-type $\sigma$.
- À un, deux, trois écarts-types : $68$ %, $95$ %, $99{,}7$ %. Un seul côté : la moitié de ce qui sort.
- Cote : $z = \dfrac{x - m}{\sigma}$. Elle compare des machines, des notes, des risques.
- `LOI.NORMALE.N` rend une part en dessous ; `LOI.NORMALE.INVERSE.N` rend un seuil.
- Moyenne moins deux écarts-types impossible : pas de cloche.
- Le milieu peut être juste et les bords faux. On compte les cas extrêmes avant de les prédire.
:::

:::references
- [openstax-business-statistics] couvre : la loi normale, les cotes et l'usage de la courbe pour des mesures d'entreprise, avec des exercices ; en anglais.
- [mit-18-05] couvre : la loi normale comme limite d'une somme de petites causes, avec des démonstrations ; en anglais.
:::

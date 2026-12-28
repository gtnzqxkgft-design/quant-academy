## Un nuage qui penche {#S1}

:::presentation
Le directeur d'un musée maritime a remarqué que ses semaines à grosses affiches sont pleines. Il veut doubler le budget. Son graphique est juste, son calcul aussi, et sa conclusion peut lui coûter $8\,000$ € par semaine. Ce chapitre t'apprend à lire un nuage de points, à en tirer une prévision honnête, et à faire défiler les autres suspects avant d'accuser quelqu'un.
:::

:::objectifs
- Lire une corrélation : son sens, son serrement, et ce qu'elle ne voit pas.
- Tracer une droite de tendance au tableur, lire sa pente avec ses unités, et dire à combien près elle prévoit.
- Repérer une prévision qui sort des données observées.
- Proposer deux autres explications d'une corrélation.
- Comparer à situation comparable avant de décider.
:::

Les musées, boutiques, agences et sociétés de ce chapitre sont des exemples fictifs. Un **nuage de points** place chaque semaine sur un graphique : en bas, une quantité $x$, par exemple l'affichage ; à gauche, une quantité $y$, par exemple les visiteurs.

:::definition id=def-correlation titre="Corrélation"
La **corrélation** de deux séries, notée $r$, est un nombre entre $-1$ et $1$ :
$$r = \frac{\sum (x_i - \bar x)(y_i - \bar y)}{(n-1)\, s_x\, s_y}.$$

Son signe donne le sens du nuage. Sa taille dit à quel point les points serrent une droite. Elle n'existe que si $x$ et $y$ varient tous les deux.
:::

Chaque point **vote**. Un jour où $x$ et $y$ dépassent tous deux leur moyenne donne un produit positif. Un jour où l'un dépasse et l'autre non donne un produit négatif. La somme des votes, divisée par $n - 1$, s'appelle la **covariance** ; on la divise encore par les deux écarts-types, et l'unité disparaît. C'est pourquoi $r$ ne change pas si l'on compte en euros ou en milliers d'euros. Au tableur : `COEFFICIENT.CORRELATION`.

:::exemple titre="Cinq jours de pluie"
Pluie en heures et visiteurs en centaines : $(0 ; 12)$, $(2 ; 18)$, $(4 ; 10)$, $(6 ; 16)$, $(8 ; 24)$. Le nuage monte-t-il ?

--- solution ---
1. Les moyennes : $4$ h et $16$ centaines.
2. Les votes : $16$ ; $-4$ ; $0$ ; $0$ ; $32$. Total : $44$.
3. Le total est positif : le nuage monte. Le tableur donne $r \approx 0{,}64$ : il monte, mais en désordre.
:::

:::attention
$r = 0$ ne veut pas dire « aucun lien ». Écart au bon réglage d'un chauffage : $-2, -1, 0, 1, 2$ degrés. Plaintes : $4, 1, 0, 1, 4$. Les plaintes suivent le réglage à la lettre, et pourtant $r = 0$ : le côté gauche annule le côté droit. $r$ ne voit que les droites. On regarde le nuage d'abord.
:::

Et $r = 0{,}9$ ne veut pas dire « $90$ % ». Ce n'est ni une part, ni une hausse, ni une chance de réussite.

:::point id=P1 type=nombre reponse="-7"
Trois jours au bord de l'eau, $x$ en heures de vent et $y$ en dizaines de pédalos loués : $(1 ; 8)$, $(2 ; 6)$, $(3 ; 1)$. Les moyennes sont $2$ et $5$. Que vaut le **total des votes** de ces trois jours, avec son signe ?
:::

## Une droite pour prévoir {#S2}

Une boutique de musée relève cinq semaines, $x$ en centaines de visiteurs et $y$ en k€ de ventes : $(10 ; 5{,}5)$, $(15 ; 6)$, $(20 ; 9)$, $(25 ; 12)$, $(30 ; 12{,}5)$. Deux semaines prises au hasard donnent chacune leur réponse à la question « combien rapporte un visiteur de plus ? ». Il faut une droite qui écoute les cinq.

:::definition id=def-droite titre="Droite de tendance"
La **droite de tendance** $y = mx + p$ est celle qui rend la plus petite possible la somme des **carrés** des écarts verticaux entre les points et elle. On l'appelle aussi droite des **moindres carrés**.
:::

Au tableur, `PENTE(y ; x)` donne $m$ et `ORDONNEE.ORIGINE(y ; x)` donne $p$ : ce que l'on prévoit passe en premier. Attention aux lettres : dans les chapitres d'avant, $m$ était une moyenne ; ici, $m$ est la **pente** et $p$ la hauteur en $x = 0$. Un prochain module montrera comment cette droite se calcule.

La pente a une unité : celle de $y$ par celle de $x$. Ici, $y = 0{,}4x + 1$. La pente vaut $0{,}4$ k€ par centaine de visiteurs, soit $4$ € par visiteur en plus.

:::attention
Échanger $x$ et $y$ donne une autre droite. `PENTE(visiteurs ; ventes)` vaut $2{,}35$, et non $\frac{1}{0{,}4} = 2{,}5$. La première droite réduit les écarts en k€, la seconde les écarts en visiteurs.
:::

:::definition id=def-ecart titre="Écart à la droite et erreur type"
L'**écart** d'un point est sa valeur observée moins celle de la droite. L'**erreur type** résume la taille ordinaire de ces écarts, un peu comme un écart-type. Au tableur : `ERREUR.TYPE.XY(y ; x)`.
:::

Selon la version du tableur, le nom des fonctions peut changer un peu.

:::exemple titre="Une semaine à 2 000 visiteurs"
Combien la boutique vendra-t-elle, et à combien près ?

--- solution ---
1. La droite, en $x = 20$ : $0{,}4 \times 20 + 1 = 9$ k€.
2. Les cinq écarts : $0{,}5$ ; $-1$ ; $0$ ; $1$ ; $-0{,}5$. Leur somme est nulle, comme pour des écarts à une moyenne.
3. L'erreur type vaut $0{,}91$ k€. On annonce $9$ k€, à deux erreurs types près : de $7{,}2$ à $10{,}8$ k€ environ.
4. Avec cinq points seulement, c'est un ordre de grandeur, pas une garantie.
:::

:::point id=P2 type=nombre reponse="30" unite="€"
Un port facture des taxes. La droite de tendance est $y = 0{,}3x + 2$, avec $x$ en **dizaines** de bateaux et $y$ en **k€**. Combien d'euros de taxes en plus pour un bateau de plus, en moyenne ?
:::

## Au bord de la carte {#S3}

La droite se prolonge sans fin, les données non. Pour $19$ k€ de ventes, elle réclame $4\,500$ visiteurs, alors que la plus grosse semaine observée en comptait $3\,000$.

:::definition id=def-plage titre="Plage observée"
La **plage observée** va du plus petit au plus grand $x$ des données. Prévoir dedans, c'est **interpoler**. Prévoir dehors, c'est **extrapoler** : rien dans les données ne dit que la droite continue.
:::

Au-delà, la boutique peut saturer : une seule caisse, des rayons vides. En deçà aussi, la droite raconte n'importe quoi : à zéro visiteur, elle annonce $1$ k€ de ventes. Le nombre $p$ sert à placer la droite à la bonne hauteur ; il n'a de sens propre que si l'on a observé des $x$ proches de zéro.

:::finance faits="inflation_france_2022_pct,inflation_france_2023_pct,inflation_france_2024_pct,inflation_france_2025_pct"
La hausse des prix en France, en moyenne annuelle, a été de $5{,}2$ % en 2022, $4{,}9$ % en 2023, $2{,}0$ % en 2024 et $0{,}9$ % en 2025 (Insee). La droite de tendance, avec $t = 1$ pour 2022, est $y = -1{,}58t + 7{,}2$. Sa corrélation est de $-0{,}96$. Elle annonce $-0{,}7$ % pour 2026 et $-2{,}3$ % pour 2027. Quatre points bien alignés ne disent rien des années suivantes.
:::

Extrapoler n'est pas interdit : tout budget le fait. On le dit, on donne la plage observée, et l'on cherche ce qui pourrait changer au-delà.

:::point id=P3 type=nombre reponse="30" unite="€"
Un musée a essayé des billets de $8$ à $20$ €. Droite de tendance : $y = -3x + 90$, avec $x$ le prix en euros et $y$ les visiteurs par heure. À quel prix annonce-t-elle **zéro** visiteur ?
:::

## Trois suspects {#S4}

Deux séries montent ensemble. Cela aide à **prévoir** l'une avec l'autre. Pour **agir** sur l'une en touchant à l'autre, il faut une cause, et le nuage ne la montre pas.

:::definition id=def-suspects titre="Trois autres explications"
Avant de dire « $A$ agit sur $B$ », on examine trois suspects.

- **Cause commune** : un $C$ fait monter $A$ et $B$.
- **Sens inverse** : c'est $B$ qui agit sur $A$.
- **Hasard d'une recherche** : on a essayé beaucoup de couples et montré le plus beau.
:::

Plus un musée a de gardiens, plus il déclare de vols. Les gardiens arrivent souvent **après** les vols : c'est le sens inverse. Glaces et coups de soleil montent ensemble : le soleil est la cause commune.

Le hasard d'une recherche se compte. Sur huit semaines, une série sans aucun rapport a environ $5$ chances sur $100$ de dépasser $0{,}7$ en taille. Si l'on en essaie $200$, on en attend une dizaine. C'est la fouille des vingt indicateurs, déjà rencontrée au chapitre « 20 le mois dernier, 26 ce mois-ci ».

:::finance sans_donnees="mécanisme d'une cause commune entre deux cours, sans chiffre réel"
Deux actions de secteurs sans rapport baissent souvent les mêmes jours. Le suspect principal est commun : le marché, qui entraîne presque toutes les actions. Ce lien n'explique rien d'une entreprise par l'autre, mais il compte pour le risque : posséder deux titres qui tombent ensemble protège peu. Un prochain module mesurera cette part commune.
:::

Autre cause commune fréquente : le **temps**. Deux séries qui grandissent avec les années ont une corrélation proche de $1$, quoi qu'elles comptent. On compare alors leurs **variations** d'une année à l'autre.

:::attention
Ne remplace pas une histoire sans preuve par une autre. Les suspects sont des questions à vérifier : dans quel ordre les choses sont-elles arrivées ? Qu'est-ce qui changeait en même temps ? Combien de séries a-t-on essayées ?
:::

:::point id=P4 type=nombre reponse="4" unite="séries"
On compare un cours de Bourse à $80$ séries qui bougent au hasard, sans rapport avec lui. Chacune a $5$ chances sur $100$ de dépasser le seuil « remarquable ». Combien en attends-tu au-dessus, en moyenne ?
:::

## À semaine comparable {#S5}

Le directeur a dépensé $1$ à $3$ k€ d'affiches dans les semaines ordinaires, $7$ à $9$ k€ pendant les vacances. Les vacances sont suspectes : elles amènent des visiteurs et elles gonflent le budget.

:::definition id=def-comparable titre="Comparer à situation comparable"
On range les points en **paquets** où le suspect ne change pas, puis on regarde $A$ et $B$ **dans** chaque paquet. Si le lien disparaît, le suspect suffisait à l'expliquer. S'il reste, l'enquête continue : un autre suspect peut se cacher.
:::

:::exemple titre="Les douze semaines du musée"
Affichage en k€, visiteurs en centaines. Hors vacances : $(1 ; 19)$, $(1 ; 21)$, $(2 ; 18)$, $(2 ; 22)$, $(3 ; 19)$, $(3 ; 21)$. En vacances : $(7 ; 49)$, $(7 ; 51)$, $(8 ; 48)$, $(8 ; 52)$, $(9 ; 49)$, $(9 ; 51)$. Que reste-t-il de la corrélation de $0{,}96$ ?

--- solution ---
1. Hors vacances, la moyenne est de $20$ centaines à $1$, à $2$ et à $3$ k€.
2. En vacances, elle est de $50$ centaines à $7$, à $8$ et à $9$ k€.
3. Dans chaque paquet, $r = 0$. La droite des douze points promettait $466$ visiteurs de plus par millier d'euros : elle reliait les deux paquets.
4. Conclusion : à semaine comparable, ces données ne montrent aucun effet de l'affichage.
:::

:::attention
« On ne voit pas d'effet » n'est pas « il n'y a pas d'effet ». Le musée n'a jamais vu de vacances sans affiches, ni à $16$ k€. Pour savoir, il faut un **essai avec témoin** : tirer au sort les semaines à $16$ k€ et garder les autres à $8$.
:::

Le tirage au sort coupe le lien entre l'affichage et tout le reste. C'est lui qui permet enfin d'écrire « à cause de ».

:::point id=P5 type=nombre reponse="-4" unite="clients"
Un glacier monte ses prix surtout quand il fait chaud. Clients par heure, jours froids : $34$ au prix bas, $30$ au prix fort. Jours chauds : $74$ au prix bas, $70$ au prix fort. Tout mélangé, le prix fort fait $20$ clients de plus. À **température comparable**, combien de clients de plus (ou de moins, avec un signe moins) au prix fort ?
:::

## Comme en entretien {#S6}

On te montrera une courbe et une décision déjà prise. Donne raison sur le fait, puis nomme un suspect, puis dis ce qu'il faudrait essayer. Trois phrases suffisent.

:::exemple titre="Force et pente"
Un nuage a une corrélation de $0{,}2$, un autre de $0{,}9$. Lequel monte le plus vite ?

--- solution ---
1. $r$ mesure le serrement, pas la pente : on ne peut pas répondre.
2. Les points $(0 ; 0)$, $(0 ; 20)$, $(2 ; 10)$, $(2 ; 30)$ donnent une pente de $5$ et $r \approx 0{,}45$.
3. Des points posés sur $y = 0{,}1x + 4$ donnent une pente de $0{,}1$ et $r = 1$.
:::

Le carré de $r$, noté $R^2$ dans les tableurs, est la part de la variation de $y$ que la droite résume. Tu le retrouveras dans un prochain module.

:::resume
- $r$ va de $-1$ à $1$ : le signe donne le sens, la taille donne le serrement autour d'une droite. Ni un pourcentage, ni une pente.
- La pente se lit avec ses unités. Au tableur, ce que l'on prévoit passe en premier : `PENTE(y ; x)`.
- Une prévision s'annonce avec sa marge : deux erreurs types environ.
- Hors de la plage observée, la droite imagine.
- Trois suspects avant « à cause de » : cause commune, sens inverse, hasard d'une recherche.
- À situation comparable, que reste-t-il du lien ? Pour trancher : un essai tiré au sort, avec témoin.
:::

:::references
- [openstax-business-statistics] couvre : la corrélation, la droite des moindres carrés, la prévision et ses limites (en anglais).
:::

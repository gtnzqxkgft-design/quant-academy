## Prudent, vraiment ? {#S1}

:::presentation
Une somme est due dans cinq ans. Le placement le plus sûr semble être le titre le plus court, garanti par l'État. C'est faux : il peut manquer d'argent le jour venu, et le titre long aussi. En mélangeant les deux dans la bonne proportion, leurs défauts s'effacent. Le même raisonnement protège un portefeuille que l'on n'a pas le droit de vendre. Reste à savoir quand cette protection lâche.
:::

:::objectifs
- Dire, pour un placement et une date, si l'on craint une hausse ou une baisse des taux.
- Immuniser une somme due à une date avec deux titres, et corriger le réglage après un choc.
- Comparer deux portefeuilles de même duration : concentré, ou réparti aux deux extrémités.
- Calculer le nombre de lots à vendre à découvert, puis la perte si la courbe se pentifie.
:::

Une fondation (exemple fictif) doit $10$ M€ dans $5$ ans. Le taux est de $3$ % pour toutes les durées : il lui faut $\dfrac{10}{1{,}03^5} = 8{,}626$ M€ aujourd'hui. Elle les a. Le marché ne lui propose que deux titres d'État sans coupon, à $2$ ans et à $10$ ans. Dans tout le chapitre, on ignore les frais et l'impôt, et les titres sont remboursés sans défaut.

:::definition id=def-deux-risques titre="Deux risques opposés"
- **Risque de réinvestissement** : l'argent revient **avant** la date où il est dû. Il faudra le replacer à un taux inconnu. On craint une **baisse** des taux.
- **Risque de prix** : le titre finit **après** la date. Il faudra le vendre à un prix inconnu. On craint une **hausse** des taux.
:::

:::exemple titre="Tout court, puis tout long"
La fondation place $8{,}626$ M€. Dès le lendemain, le taux change et ne bouge plus. Que reste-t-il dans $5$ ans, si tout est à $2$ ans et que le taux tombe à $2$ % ? Et si tout est à $10$ ans et que le taux monte à $4$ % ?

--- solution ---

1. Tout à $2$ ans : le titre garde ses $3$ % pendant deux ans, puis on replace trois ans à $2$ %. $8{,}626 \times 1{,}03^2 \times 1{,}02^3 = 9{,}71$ M€. Il manque $0{,}29$ M€.
2. Tout à $10$ ans : le titre versera $8{,}626 \times 1{,}03^{10} = 11{,}593$ M€, mais cinq ans trop tard. L'acheteur paie $\dfrac{11{,}593}{1{,}04^5} = 9{,}53$ M€. Il manque $0{,}47$ M€.
:::

| Taux dès demain | Tout à $2$ ans | Tout à $10$ ans | Moitié-moitié |
|---|---|---|---|
| $2$ % | $9{,}71$ | $10{,}50$ | $10{,}11$ |
| $3$ % | $10{,}00$ | $10{,}00$ | $10{,}00$ |
| $4$ % | $10{,}29$ | $9{,}53$ | $9{,}91$ |

:::attention
Une perte affichée n'est pas une promesse manquée. Un titre sans coupon qui finit le jour exact de la dette peut perdre $9$ % en une nuit : la dette, actualisée au même taux, a baissé d'autant, et l'argent arrivera le bon jour.
:::

:::point id=P1 type=nombre reponse="25.32" unite="M€" tolerance="0.01"
Exemple fictif. Une ville place $20$ M€ à $3$ ans, au taux de $4$ %. Elle paiera une école dans $7$ ans. Dès le lendemain, tous les taux passent à $3$ % et y restent. Combien aura-t-elle le jour de payer, en M€, au centième ?
:::

## Fabriquer le titre manquant {#S2}

Quand le taux baisse, le titre court laisse un manque et le titre long un surplus. Quand il monte, c'est l'inverse. Un mélange peut donc effacer les deux.

:::definition id=def-immunise titre="Immuniser une promesse"
Un portefeuille **immunise** une somme due à la date $h$ quand :
1. il vaut aujourd'hui autant que la somme due, actualisée ;
2. sa duration $D_{Mac}$ est égale à $h$.
:::

Un titre sans coupon à $t$ ans n'a qu'un flux : sa duration est $t$. Avec deux titres sans coupon à $a$ et $b$ années, et une part $w$ sur le premier, la seconde condition s'écrit $aw + b(1 - w) = h$. On en tire $w = \dfrac{b - h}{b - a}$.

:::exemple titre="La coupole"
Exemple fictif : $6$ M€ dus dans $4$ ans, taux $2$ %, titres sans coupon à $2$ et à $12$ ans. Que faut-il acheter ?

--- solution ---

1. La somme : $\dfrac{6}{1{,}02^4} = 5{,}543$ M€.
2. La part à $2$ ans : $\dfrac{12 - 4}{12 - 2} = 80$ %.
3. En euros : $4{,}434$ M€ à $2$ ans, $1{,}109$ M€ à $12$ ans.
:::

:::propriete id=prop-immunisation titre="Ce que l'immunisation protège"
Un portefeuille vaut $A(y)$ si le taux est $y$. Placé jusqu'à la date $h$, il donnera $V(y) = A(y)(1 + y)^h$. Si $D_{Mac} = h$ au taux de départ, alors $V$ y a une tangente horizontale. Quand toutes les dates sont des nombres entiers d'années, c'est son minimum : si **tous** les taux bougent ensemble, juste après l'achat, il ne manque rien à la date $h$.
:::

:::demonstration de=prop-immunisation
On dérive le produit : $V' = A'(1 + y)^h + hA(1 + y)^{h-1}$.

La duration modifiée est $-\dfrac{A'}{A} = \dfrac{D_{Mac}}{1 + y}$, donc $A' = -\dfrac{D_{Mac}}{1 + y}\,A$. En remplaçant : $V' = A(1 + y)^{h-1}(h - D_{Mac})$. Cette pente est nulle quand $D_{Mac} = h$.

Pour le minimum : chaque flux $F$ reçu à la date $t$ donne $F(1 + y)^{h-t}$ à la date $h$. Sa dérivée seconde est $F(h - t)(h - t - 1)(1 + y)^{h-t-2}$. Le produit de deux entiers qui se suivent n'est pas négatif, donc $V$ est convexe : sa courbe reste au-dessus de sa tangente, ici horizontale.
:::

:::attention
Ce n'est pas l'**échéance** qui doit tomber sur la date, c'est la **duration**. Une obligation à $5$ ans, coupon $3$ %, a une duration de $4{,}72$ ans : ses coupons arrivent trop tôt. Si le taux tombe à $2$ %, la fondation finit avec $9{,}973$ M€.
:::

:::point id=P2 type=nombre reponse="1.25" unite="M€" tolerance="0.01"
Exemple fictif. Une université doit $12$ M€ dans $6$ ans. Son portefeuille vaut $9$ M€, sa duration est de $6$ ans, et le taux est de $3$ %. Combien manquera-t-il le jour de payer, si le taux ne bouge pas, en M€, au centième ?
:::

## Réglé, jusqu'à demain {#S3}

:::definition id=def-reequilibrage titre="La dérive et le rééquilibrage"
Quand le taux bouge, le titre long change plus de valeur que le court. Les poids ne sont plus les mêmes, et la duration quitte la date visée : c'est la **dérive**. **Rééquilibrer**, c'est vendre un peu d'un titre et acheter de l'autre pour l'y ramener.
:::

Taux en hausse : le long fond, la duration descend, on rachète du long. Taux en baisse : l'inverse. Un remboursement oblige aussi à tout refaire. Dans la réalité, chaque échange coûte des frais : on attend donc un mouvement important.

:::exemple titre="Après un saut de deux points"
Une somme est due dans $5$ ans. Le portefeuille contient $10$ M€ à $1$ an et $10$ M€ à $9$ ans, sans coupon. Le taux passe de $3$ à $5$ % le lendemain. Que faut-il échanger ?

--- solution ---

1. Nouvelles valeurs : $10 \times \dfrac{1{,}03}{1{,}05} = 9{,}81$ M€ et $10 \times \left(\dfrac{1{,}03}{1{,}05}\right)^9 = 8{,}41$ M€.
2. Duration : $\dfrac{1 \times 9{,}81 + 9 \times 8{,}41}{18{,}22} = 4{,}69$ ans. Trop court.
3. Il faut $9{,}11$ M€ de chaque côté : on vend $0{,}70$ M€ du titre court et on achète du long.
:::

:::definition id=def-concentre-reparti titre="Concentré, ou réparti aux deux extrémités"
Un portefeuille **concentré** (en anglais *bullet*) place tout autour d'une même date. Un portefeuille **réparti aux deux extrémités** (*barbell*, l'haltère) place du court et du long, et rien au milieu. Les deux peuvent avoir la même duration.
:::

:::propriete id=prop-convexite titre="À duration égale, étaler donne de la convexité"
La convexité d'un titre sans coupon à $t$ ans est $\dfrac{t(t + 1)}{(1 + y)^2}$. À duration égale, plus les dates sont étalées, plus la convexité moyenne est grande. Si tous les taux bougent ensemble, le portefeuille réparti perd un peu moins à la hausse et gagne un peu plus à la baisse.
:::

Pour $6$ ans, $t(t + 1) = 42$. Pour la moitié à $2$ ans et la moitié à $10$ ans : $\dfrac{6 + 110}{2} = 58$. En partant de $3$ %, une hausse d'un point coûte $5{,}63$ % au concentré et $5{,}56$ % au réparti. Une baisse d'un point leur rapporte $6{,}03$ % et $6{,}11$ %.

:::attention
Cet avantage suppose un mouvement **parallèle**. Si le taux à $2$ ans perd $0{,}30$ point pendant que celui à $10$ ans en prend autant, celui à $6$ ans restant immobile, le réparti perd $1{,}14$ % et le concentré rien.
:::

:::point id=P3 type=nombre reponse="5.11" unite="ans" tolerance="0.01"
Un portefeuille contenait autant de titres sans coupon à $2$ ans qu'à $8$ ans. Après une baisse des taux, il contient $4{,}1$ M€ à $2$ ans et $4{,}4$ M€ à $8$ ans. Quelle est sa duration, en années, au centième ?
:::

## Se protéger sans vendre {#S4}

:::definition id=def-decouvert titre="Vendre à découvert, se couvrir"
**Vendre à découvert**, c'est emprunter un titre, le vendre au prix du jour, puis le racheter plus tard pour le rendre. On gagne si son prix a baissé, donc si les taux ont monté. On perd dans le cas contraire. En face d'un portefeuille d'obligations, cette vente est une **couverture** (en anglais *hedge*).
:::

Le DV01 est la perte, en euros, quand le taux prend un point de base : $D_{mod} \times \text{valeur} \times 0{,}0001$.

:::propriete id=prop-ratio titre="Le nombre de lots"
Pour que le total ne bouge pas quand tous les taux bougent ensemble de quelques points de base, il faut

$$\text{nombre de lots} = \dfrac{\text{DV01 du portefeuille}}{\text{DV01 d'un lot}}.$$
:::

:::exemple titre="Huit millions bloqués trois semaines"
Exemple fictif. Portefeuille : $8$ M€, duration modifiée $6$. On vend à découvert un titre de duration modifiée $8$, par lots de $100\,000$ €. Combien de lots ?

--- solution ---

1. Portefeuille : $6 \times 8\,000\,000 \times 0{,}0001 = 4\,800$ € par point de base.
2. Un lot : $8 \times 100\,000 \times 0{,}0001 = 80$ €.
3. $4\,800 / 80 = 60$ lots, soit $6$ M€. Moins d'euros que le portefeuille, car chaque euro réagit plus fort.
4. Contrôle à $+20$ points de base : $-96\,000 + 96\,000 = 0$.
:::

:::attention
Égaliser les **montants** au lieu des DV01 donnerait $80$ lots. Avec trop de lots, on ne se protège plus : on parie sur la hausse, et une baisse des taux fait perdre.
:::

:::definition id=def-pentification titre="La courbe se pentifie"
La courbe se **pentifie** quand les taux longs montent plus que les taux courts ; elle s'**aplatit** quand c'est l'inverse. Un DV01 total nul ne protège que d'un mouvement parallèle. Sinon, chaque côté se calcule avec son propre mouvement de taux.
:::

:::exemple titre="Un risque affiché de zéro, une perte de 96 000 euros"
Un portefeuille à $10$ ans, DV01 $4\,800$ €, est couvert par une vente à découvert de titres à $2$ ans, de même DV01. Le taux à $2$ ans prend $10$ points de base, celui à $10$ ans en prend $30$. Quel est le résultat ?

--- solution ---

1. Portefeuille : $-4\,800 \times 30 = -144\,000$ €.
2. Couverture : $+4\,800 \times 10 = +48\,000$ €.
3. Total : $-96\,000$ €. Une couverture à $10$ ans aurait donné zéro.
:::

En pratique, on se couvre souvent avec des contrats à terme sur obligations. Tu les verras dans un prochain module ; le calcul du nombre de lots reste le même.

:::point id=P4 type=nombre reponse="80" unite="lots"
Exemple fictif. Un portefeuille de $15$ M€ a une duration modifiée de $4$. On le couvre en vendant à découvert un titre de duration modifiée $7{,}5$, par lots de $100\,000$ €. Combien de lots ?
:::

## Comme en entretien {#S5}

Cinq questions qu'un jury de salle de marché peut poser. Pour chacune, annonce ta méthode avant ton calcul, puis conclus en deux phrases.

- **Une dette, deux titres** : la somme d'abord, la date ensuite.
- **Une duration trop courte de quelques mois** : la même balance, avec une duration à la place d'une échéance.
- **Deux risques à couvrir** : une couverture par risque.
- **Le portefeuille réparti** : cherche l'hypothèse cachée derrière l'avantage gratuit.
- **Une perte à expliquer** : une ligne par position, puis l'inconnue.

:::resume
- Titre trop court : à replacer, on craint une baisse. Titre trop long : à vendre, on craint une hausse.
- Immuniser : même valeur aujourd'hui, duration égale à la date. Part du titre court : $\dfrac{b - h}{b - a}$.
- Le réglage dérive dès que le taux bouge. On rééquilibre.
- À duration égale, le portefeuille réparti a plus de convexité, et plus à craindre d'une courbe qui se pentifie.
- Couverture : égaliser les DV01, pas les euros. Couvrir chaque risque avec une échéance voisine.
:::

:::references
- [bkm-investments] couvre : la gestion d'un portefeuille obligataire, duration, immunisation et convexité.
- [hull-options] couvre : les couvertures de taux et leurs limites quand la courbe ne bouge pas en bloc.
- [cfa-programme] couvre : la place de la gestion du risque de taux dans le métier.
:::

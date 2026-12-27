## Le prix où tout se vend {#S1}

:::presentation
Un prix n'est écrit nulle part d'avance. Il monte quand des clients repartent les mains vides, il baisse quand des caisses restent sur le quai. Dans ce chapitre, tu suis un seul marché, celui des huîtres d'une petite baie, et tu le secoues : une tempête, des fêtes, une taxe. Chaque secousse te demande une décision. À la fin, tu sauras dire pourquoi un prix monte, si la recette suit, et qui paie vraiment une taxe.
:::

:::objectifs
- Trouver un prix d'équilibre et dire ce que devient le marché quand le prix est bloqué.
- Reconnaître la courbe qui s'est déplacée, à partir d'un prix et d'une quantité.
- Calculer une élasticité-prix et en déduire l'effet d'une hausse de prix sur la recette.
- Partager une taxe entre l'acheteur et le vendeur, et chiffrer ce que personne ne récupère.
:::

La baie de Perlesable et tous les autres exemples sont fictifs, sauf quand une source est citée. Les quantités de la baie sont en **milliers de caisses par semaine**, les recettes en milliers d'euros, notés k€.

:::definition id=def-offre-demande titre="Demande et offre"
La **demande** dit combien les acheteurs veulent d'un produit, à chaque prix. L'**offre** dit combien les vendeurs sont prêts à en apporter, à chaque prix. Dans les deux cas, on suppose que rien d'autre ne change.

On note $P$ le prix et $Q$ la quantité. Dans la baie :

- demande : $Q = 100 - 2P$ ;
- offre : $Q = 4P - 20$.

Quand le prix monte de $1$ €, les acheteurs veulent $2$ milliers de caisses de moins et les producteurs en apportent $4$ milliers de plus. Ces règles valent entre $5$ et $50$ € : en dessous de $5$ €, personne n'apporte rien ; au-dessus de $50$ €, personne n'achète.
:::

Quand le prix augmente, la demande descend et l'offre monte : les deux droites se croisent en un seul point. Beaucoup de manuels dessinent le prix à la verticale. Ici, il est à l'horizontale, comme la variable d'une fonction : la quantité dépend du prix. Les calculs sont les mêmes.

:::definition id=def-equilibre titre="Prix d'équilibre"
Le **prix d'équilibre** est celui pour lequel la quantité demandée et la quantité offerte sont égales. Tous ceux qui acceptent ce prix trouvent une caisse, et aucune caisse ne reste.

Au-dessus, il reste des caisses, et le prix tend à baisser. En dessous, il en manque, et le prix tend à monter.
:::

:::exemple titre="L'équilibre de la baie"
Trouve le prix et la quantité d'équilibre.

--- solution ---
1. Les deux quantités sont égales : $100 - 2P = 4P - 20$.
2. On rassemble : $120 = 6P$, donc $P = 20$ €.
3. Contrôle avec les deux règles : $100 - 40 = 60$ et $80 - 20 = 60$. Il se vend $60\,000$ caisses par semaine.
:::

Que se passe-t-il quand une règle bloque le prix ? À $15$ €, les acheteurs voudraient $70$ milliers de caisses et il n'en arrive que $40$. Il s'en vend $40$ : **on échange le plus petit des deux nombres**, et $30\,000$ caisses manquent. Un prix maximum imposé s'appelle un **prix plafond**, un prix minimum un **prix plancher**. Un plafond placé au-dessus du prix d'équilibre ne change rien.

:::point id=P1 type=nombre reponse="48"
La baie, en milliers de caisses : demande $Q = 100 - 2P$, offre $Q = 4P - 20$. Le maire interdit de vendre la caisse **moins** de $26$ €. Combien de milliers de caisses se vendent par semaine ?
:::

:::finance sans_donnees=oui
À la clôture, beaucoup de Bourses rassemblent les ordres d'achat et de vente et cherchent un prix unique : celui qui fait échanger le plus d'actions. Les acheteurs cumulés forment une demande en escalier, les vendeurs cumulés une offre en escalier. Le prix de clôture est leur croisement.
:::

## Quelle courbe a bougé ? {#S2}

La caisse passe de $20$ à $25$ €. Est-ce une tempête, ou une fête ? Le prix seul ne le dit pas : moins d'huîtres ou plus d'acheteurs le font monter tous les deux. La quantité, elle, tranche.

:::definition id=def-choc titre="Glisser ou se déplacer"
Un **choc** change la quantité voulue, ou apportée, **à chaque prix** : la courbe se **déplace**. On dit alors que *la demande* ou *l'offre* a changé.

Quand seul le prix du produit change, on **glisse** le long de la même courbe. On dit alors que *la quantité demandée* ou *la quantité offerte* a changé.
:::

:::exemple titre="Une tempête, puis des fêtes"
Premier cas : une tempête retire $30$ milliers de caisses à chaque prix. Second cas, sans tempête : les fêtes ajoutent $30$ milliers à la demande. Compare les deux équilibres.

--- solution ---
1. Tempête : l'offre devient $4P - 50$. L'égalité $100 - 2P = 4P - 50$ donne $P = 25$ € et $Q = 50$.
2. Fêtes : la demande devient $130 - 2P$. L'égalité $130 - 2P = 4P - 20$ donne $P = 25$ € et $Q = 80$.
3. Même prix, quantités opposées : moins de caisses quand l'offre recule, plus quand la demande augmente.
:::

:::attention
« Le prix monte, donc la demande baisse, donc le prix redescend. » La deuxième étape est fausse. Quand le prix monte, c'est la *quantité demandée* qui baisse : la demande est restée en place, et rien ne ramène le prix en arrière.
:::

:::methode titre="Retrouver la courbe qui a bougé"
1. Mets le nouveau prix dans l'ancienne demande et dans l'ancienne offre.
2. La règle qui donne encore la quantité observée n'a pas bougé.
3. L'autre s'est déplacée. Compare la quantité observée à ce qu'elle prévoyait : plus, elle a augmenté ; moins, elle a reculé.
4. Si aucune des deux ne tient, les deux courbes ont bougé.
:::

:::point id=P2 type=nombre reponse="72"
La baie, en milliers de caisses : demande $Q = 100 - 2P$, offre $Q = 4P - 20$. Un reportage donne envie d'huîtres : à chaque prix, les acheteurs en veulent $18$ milliers de caisses de plus. Combien de milliers de caisses se vendent au nouvel équilibre ?
:::

Un prix qui monte n'est pas l'inflation : l'inflation est une hausse générale des prix. Un seul produit peut devenir plus cher pendant que les autres baissent.

## Trop cher, ou pas assez ? {#S3}

:::definition id=def-elasticite titre="Élasticité-prix de la demande"
L'**élasticité-prix**, notée $e$, est la variation en % de la quantité demandée pour une hausse de $1$ % du prix.

Entre deux relevés :
$$e = \frac{\text{variation de la quantité en \%}}{\text{variation du prix en \%}}.$$

En un point d'une courbe, avec $\dfrac{\mathrm{d}Q}{\mathrm{d}P}$ la dérivée de la quantité par rapport au prix (sur une droite, c'est la pente) :
$$e = \frac{P}{Q} \times \frac{\mathrm{d}Q}{\mathrm{d}P}.$$

Elle est négative dès que la quantité demandée baisse quand le prix monte. Entre $-1$ et $0$, la demande est dite **inélastique** : elle réagit peu. Sous $-1$, elle est dite **élastique** : elle réagit beaucoup. Certains livres écrivent l'élasticité sans son signe : vérifie la convention avant de comparer.
:::

:::exemple titre="Une laverie passe de 4 à 5 €"
Exemple fictif : $200$ lavages par semaine à $4$ €, puis $170$ à $5$ €. Quelle est l'élasticité-prix, calculée depuis le point de départ ?

--- solution ---
1. Prix : $\dfrac{5 - 4}{4} = +25$ %.
2. Lavages : $\dfrac{170 - 200}{200} = -15$ %.
3. Élasticité : $\dfrac{-15}{25} = -0{,}6$. Pour $1$ % de hausse, $0{,}6$ % de lavages en moins.
:::

:::attention
L'élasticité n'est pas la pente. La demande de la baie a partout la pente $-2$. Son élasticité vaut pourtant $-0{,}25$ à $10$ €, $-1$ à $25$ € et $-4$ à $40$ € : le même euro pèse plus lourd sur un petit prix, et les mêmes caisses perdues pèsent plus lourd quand il en reste peu.
:::

:::point id=P3 type=nombre reponse="-0.75"
Exemple fictif : un parking longue durée passe de $50$ à $55$ € la semaine, et de $800$ à $740$ places louées. Quelle est l'élasticité-prix, calculée depuis le point de départ ? Mets le signe.
:::

La **recette**, notée $R$, est le prix multiplié par la quantité vendue : $R(P) = P \times Q(P)$. Dans la baie, elle vaut $1\,200$ k€ à $20$ €, $1\,250$ à $25$ €, de nouveau $1\,200$ à $30$ € et $800$ à $40$ €. Elle monte, puis elle redescend.

:::propriete id=prop-recette titre="Recette et élasticité"
On suppose que la quantité demandée $Q(P)$ est dérivable et strictement positive. Alors
$$R'(P) = Q(P)\,(1 + e).$$

- Si $-1 < e < 0$, une petite hausse du prix augmente la recette.
- Si $e < -1$, c'est une petite baisse du prix qui l'augmente.
- Si $e = -1$, la dérivée est nulle. Sur une demande en ligne droite, c'est le sommet de la recette.
:::

:::demonstration de=prop-recette
**Idée.** Dériver un produit, puis faire apparaître l'élasticité.

1. $R(P) = P \times Q(P)$, donc $R'(P) = Q(P) + P\,Q'(P)$.
2. On met $Q(P)$ en facteur : $R'(P) = Q(P)\left(1 + \dfrac{P}{Q(P)}\,Q'(P)\right)$.
3. Le second terme de la parenthèse est l'élasticité : $R'(P) = Q(P)\,(1 + e)$.
4. Contrôle dans la baie à $20$ € : $60 \times \left(1 - \dfrac{2}{3}\right) = 20$, et la dérivée directe de $100P - 2P^2$ donne $100 - 80 = 20$.
:::

:::methode titre="Prévoir la recette après une hausse de prix"
1. Multiplie l'élasticité par la hausse du prix : tu obtiens la variation de la quantité, en %.
2. Transforme les deux variations en coefficients.
3. Multiplie-les. Les pourcentages ne s'additionnent pas.

Avec $e = -0{,}4$ et un prix à $+10$ %, la quantité varie de $-4$ % : $1{,}10 \times 0{,}96 = 1{,}056$, la recette monte de $5{,}6$ %. Ce calcul demande l'élasticité mesurée sur cette hausse-là, depuis le prix de départ. Avec une élasticité calculée en un seul point, le résultat est une approximation, bonne pour une petite hausse.
:::

:::point id=P4 type=nombre reponse="-5.5" unite="%"
Exemple fictif : le prix d'un jeu vidéo monte de $5$ %. Mesurée sur cette hausse, son élasticité-prix vaut $-2$. De combien varie la recette, en % ? Mets le signe.
:::

Une recette qui monte n'est pas encore un gain : vendre plus coûte aussi plus. La décision complète demande les coûts, et viendra plus loin dans ce module.

## Qui paie la taxe ? {#S4}

:::definition id=def-surplus titre="Surplus des acheteurs et des vendeurs"
Le **surplus des acheteurs** est la somme, sur tous les achats, de l'écart entre le prix le plus haut que l'acheteur aurait accepté et le prix payé.

Le **surplus des vendeurs** est la somme, sur toutes les ventes, de l'écart entre le prix reçu et le prix le plus bas que le vendeur aurait accepté.

Avec des droites, ce sont deux triangles : sous la demande à droite du prix, sous l'offre à gauche du prix.
:::

:::exemple titre="Les deux surplus de la baie"
L'équilibre est à $20$ €, pour $60$ milliers de caisses. La demande s'annule à $50$ €, l'offre à $5$ €.

--- solution ---
1. Acheteurs : $\dfrac{(50 - 20) \times 60}{2} = 900$ k€ par semaine.
2. Vendeurs : $\dfrac{(20 - 5) \times 60}{2} = 450$ k€.
3. Total : $1\,350$ k€. Ce n'est pas un profit : les bateaux et les bâtiments déjà payés n'y sont pas comptés.
:::

:::point id=P6 type=nombre reponse="360" unite="€"
Exemple fictif : pour un concert, plus personne n'achète à partir de $24$ €. À $15$ €, il se vend $80$ places. La demande est une droite. Quel est le surplus des acheteurs, en € ?
:::

Le maire crée une taxe de $6$ € par caisse, versée par les producteurs. Quand l'acheteur paie $P$, il leur reste $P - 6$. Ils apportent donc $4(P - 6) - 20 = 4P - 44$ : la taxe agit comme une tempête, sauf qu'une part du prix va à la commune. L'égalité avec $100 - 2P$ donne $P = 24$ €. L'acheteur paie $4$ € de plus qu'avant, le producteur garde $18$ €, soit $2$ € de moins.

:::propriete id=prop-partage titre="Partage d'une taxe"
La demande est $Q = a - bP$ et l'offre $Q = c + dP$, avec $b > 0$ et $d > 0$. Une taxe de $t$ euros par unité, assez petite pour que l'on continue à vendre, augmente le prix payé par l'acheteur de $\dfrac{d}{b + d}\,t$ et diminue le prix gardé par le vendeur de $\dfrac{b}{b + d}\,t$.

Ce partage, appelé **incidence** de la taxe, ne dépend pas de celui qui la verse. **Celui qui peut le moins s'enfuir paie le plus.**
:::

:::demonstration de=prop-partage
**Idée.** Les deux camps renoncent au même nombre d'unités.

1. L'acheteur supporte $x$ euros par unité : la quantité demandée baisse de $bx$.
2. Le vendeur supporte le reste, $t - x$ : la quantité offerte baisse de $d(t - x)$.
3. Avant la taxe, les deux quantités étaient égales. Après, elles le sont encore : $bx = d(t - x)$.
4. Donc $(b + d)x = dt$ et $x = \dfrac{d}{b + d}\,t$. Le vendeur supporte $t - x = \dfrac{b}{b + d}\,t$.

Aucune de ces lignes ne demande qui remplit la déclaration : le partage est le même dans les deux cas.
:::

Le partage peut être extrême. Si les vendeurs ne peuvent plus réagir du tout, parce que la récolte est déjà sur le quai et invendable demain, $d = 0$ et ils supportent la taxe en entier.

:::point id=P5 type=nombre reponse="2" unite="€"
Exemple fictif : une taxe de $5$ € frappe chaque parapluie. Quand le prix monte de $1$ €, les acheteurs en veulent $4$ de moins par jour et les vendeurs en proposent $6$ de plus. Combien d'euros de cette taxe le **vendeur** supporte-t-il ?
:::

:::definition id=def-perte-seche titre="Perte sèche"
La **perte sèche** (*deadweight loss* en anglais) est la part du surplus que personne ne récupère, ni l'acheteur, ni le vendeur, ni l'État ou la commune qui lève la taxe. Elle vient des échanges qui n'ont plus lieu.

Avec des droites, c'est un triangle :
$$\text{perte sèche} = \frac{\text{taxe} \times \text{quantité perdue}}{2}.$$
:::

Avec $3$ € de taxe, il se vend $56$ milliers de caisses au lieu de $60$ : perte sèche de $\dfrac{3 \times 4}{2} = 6$ k€ par semaine. Avec $6$ €, il s'en vend $52$ : $\dfrac{6 \times 8}{2} = 24$ k€. La taxe a doublé, la perte sèche a quadruplé : la base et la hauteur du triangle ont doublé toutes les deux.

:::finance faits="tva_taux_normal_pct"
En France, le taux normal de la TVA est de $20$ %. Un prix affiché de $24$ € contient donc $4$ € de taxe, puisque $20 \times 1{,}20 = 24$. Si cette taxe disparaissait, le prix tomberait à $20$ € seulement si toute la baisse était transmise au client. Le partage dépendrait, là encore, de la façon dont l'offre et la demande réagissent. La TVA est proportionnelle au prix, alors que la taxe de la baie est un montant fixe : l'idée est la même, le calcul un peu différent.
:::

## Comme en entretien {#S5}

Avant de répondre à une question sur un marché, dis dans l'ordre : quelle courbe bouge, dans quel sens va le prix, et ce que tu ne peux pas affirmer sans nombres.

:::exemple titre="Une seconde tempête"
La première tempête a porté la recette de la baie de $1\,200$ à $1\,250$ k€. Une seconde retire encore $30$ milliers de caisses à chaque prix. La recette monte-t-elle encore ?

--- solution ---
1. L'offre devient $4P - 80$. L'égalité $100 - 2P = 4P - 80$ donne $P = 30$ € et $Q = 40$.
2. Recette : $30 \times 40 = 1\,200$ k€. Elle est redescendue.
3. À $25$ €, l'élasticité vaut $-1$ : la recette était au sommet. Au-delà, les acheteurs réagissent trop.
4. À dire : « Une mauvaise récolte peut enrichir les producteurs, pris ensemble, tant que la demande réagit peu. » Et à ajouter : celui dont les parcs sont détruits, lui, a tout perdu.
:::

:::attention
Ce modèle suppose des droites, un seul prix pour tous, beaucoup d'acheteurs et beaucoup de vendeurs. Une élasticité mesurée entre deux prix ne vaut qu'autour d'eux. Et quand une entreprise est assez seule pour choisir son prix, il faut un autre raisonnement, que tu verras plus loin dans ce module.
:::

:::resume
- Équilibre : quantité demandée = quantité offerte. À un prix bloqué, on échange la plus petite des deux.
- Un choc déplace une courbe ; un changement de prix fait glisser dessus. Le prix et la quantité, ensemble, désignent la courbe qui a bougé.
- Élasticité-prix : $e = \dfrac{P}{Q} \times \dfrac{\mathrm{d}Q}{\mathrm{d}P}$, négative, différente de la pente.
- $R'(P) = Q(1 + e)$ : entre $-1$ et $0$, monter un peu le prix augmente la recette ; sous $-1$, c'est le baisser un peu.
- Taxe : l'acheteur supporte $\dfrac{d}{b + d}$, le vendeur $\dfrac{b}{b + d}$, quel que soit celui qui la verse. Perte sèche : la moitié de la taxe fois la quantité perdue.
:::

:::references
- [openstax-finance] couvre : les bases de l'offre et de la demande appliquées à la finance ; manuel gratuit, en anglais.
- [cfa-programme] couvre : le thème Economics du niveau I ; la page décrit les thèmes, pas leur contenu.
:::

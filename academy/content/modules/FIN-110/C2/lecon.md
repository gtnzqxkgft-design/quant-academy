## Tout ce que tu peux t'offrir {#S1}

:::presentation
Un hôpital veut aider ses équipes de nuit : payer la moitié de chaque trajet en taxi, ou verser la même somme en argent ? Pour répondre, il faut savoir ce qu'une personne **peut** acheter, ce qu'elle **préfère**, et comment elle réagit quand un prix change. C'est ainsi que se fabrique une courbe de demande.
:::

:::objectifs
- Tracer une droite de budget et dire comment elle bouge quand un prix ou un revenu change.
- Lire une courbe d'indifférence, calculer un taux marginal de substitution et trouver le meilleur panier.
- Séparer, pour un prix qui change, l'effet de substitution et l'effet de revenu.
- Comparer un rabais, un bon et une somme d'argent, et défendre ta réponse à voix haute.
:::

Toutes les personnes et toutes les données sont fictives, sauf le taux du Livret A. Les quantités sont des moyennes par mois : « $7{,}5$ repas » veut dire quinze repas en deux mois. On ignore les impôts.

Lison, infirmière de nuit, réserve $96$ € par mois à deux choses : $x_1$ trajets de retour en taxi, à $p_1 = 12$ €, et $x_2$ repas livrés, à $p_2 = 8$ €. Dans ce chapitre, le **revenu** $R$ désigne cette somme-là, le budget à partager, pas son salaire.

:::definition id=def-budget titre="Droite de budget"
La **droite de budget** réunit les paniers qui coûtent exactement le revenu :
$$p_1 x_1 + p_2 x_2 = R.$$

Un **panier** est un couple de quantités $(x_1 ; x_2)$. Sous la droite, il reste de l'argent. Au-dessus, le panier est trop cher.

La pente vaut $-\frac{p_1}{p_2}$. Le rapport $\frac{p_1}{p_2}$ est le **prix relatif** du bien 1 : ce qu'une unité du bien 1 coûte, comptée en unités du bien 2.
:::

Pour Lison, $12x_1 + 8x_2 = 96$, donc $x_2 = 12 - 1{,}5x_1$. Un trajet de plus lui coûte $1{,}5$ repas. Le rapport inverse, $\frac{8}{12}$, a aussi un sens : c'est le prix d'un repas, compté en trajets. L'erreur est de prendre l'un pour l'autre. En haut de la fraction, mets le prix de ce que l'on **obtient**.

:::exemple titre="Ce qui la fait bouger"
Le trajet passe à $6$ €. Puis on oublie ce rabais et l'on donne à Lison $24$ € de plus. Puis on oublie ce don, et tous les prix montent de $10$ %, comme son budget. Que devient la droite dans les trois cas ?

--- solution ---
1. Trajet à $6$ € : la pente passe de $-1{,}5$ à $-0{,}75$. Le bout « tout en repas » reste à $12$. La droite **pivote**.
2. $24$ € de plus : même pente, et $120 / 8 = 15$ repas au lieu de $12$. La droite **glisse**.
3. Tout monte de $10$ % : $13{,}2x_1 + 8{,}8x_2 = 105{,}6$. On divise par $1{,}1$ : c'est la droite de départ. Elle **ne bouge pas**.
:::

:::point id=P1 type=nombre reponse="10" unite="livres"
Exemple fictif : Aya a $140$ € par mois. Un cours coûte $20$ €, un livre $8$ €. Elle prend trois cours. Combien de livres peut-elle acheter ?
:::

:::finance faits="livret_a_taux_aout_2026_pct"
« Dépenser aujourd'hui » et « dépenser dans un an » sont aussi deux biens. Depuis août 2026, le Livret A rapporte $1{,}7$ % par an. Si ce taux ne change pas pendant un an, dépenser $100$ € aujourd'hui, c'est renoncer à $100 \times 1{,}017 = 101{,}7$ € dans un an. Le prix relatif d'un euro d'aujourd'hui est donc $1{,}017$, soit $1$ plus le taux : un taux d'intérêt fixe un prix.
:::

## Ce que tu préfères {#S2}

La droite dit ce que Lison peut acheter. Elle ne dit rien de ce qu'elle aime. Pour cela, Lison note ses mois : $u(x_1, x_2) = x_1 x_2$, le nombre de trajets multiplié par le nombre de repas. Cette note s'appelle son **utilité**. C'est une façon de noter parmi d'autres : elle dit que Lison aime les deux biens, et qu'un mois sans l'un des deux ne vaut rien.

:::definition id=def-indifference titre="Courbe d'indifférence"
Une **courbe d'indifférence** réunit les paniers qui reçoivent la même note, donc entre lesquels la personne hésite. Quand elle aime les deux biens, plus la note est haute, plus la courbe est loin de l'origine. Deux courbes de notes différentes ne se coupent pas : un panier n'a qu'une note.
:::

:::exemple titre="La courbe des mois à 24"
Avec $4$ trajets et $6$ repas, Lison note son mois $24$. Quels autres mois valent autant pour elle ? Et combien de repas faut-il pour remplacer un trajet perdu ?

--- solution ---
1. Il faut $x_1 x_2 = 24$ : par exemple $(8 ; 3)$, $(3 ; 8)$, $(2 ; 12)$ ou $(1 ; 24)$.
2. De $4$ à $3$ trajets, il faut $8 - 6 = 2$ repas de plus. De $3$ à $2$ : $12 - 8 = 4$. De $2$ à $1$ : $24 - 12 = 12$.
3. Plus un bien se fait rare, plus il se remplace cher. La courbe est donc convexe : elle se bombe vers l'origine.
:::

:::attention
Une note **range**, elle ne mesure pas. Un mois noté $48$ est préféré à un mois noté $24$, mais pas « deux fois plus agréable » : si l'on élevait toutes les notes au carré, le classement serait le même et le rapport passerait de $2$ à $4$. On ne compare donc pas les notes de deux personnes, et on ne les additionne pas.
:::

:::definition id=def-tms titre="Taux marginal de substitution"
Le **taux marginal de substitution** (TMS) dit combien d'unités du bien 2 la personne accepte de rendre, **par unité de bien 1**, pour un tout petit supplément de bien 1, à note égale. C'est la pente de sa courbe d'indifférence, sans le signe moins. Pour la note $x_1 x_2$ :
$$TMS = \frac{x_2}{x_1}.$$
:::

D'où vient cette formule ? Le long d'une courbe de note $k$, on a $x_2 = \frac{k}{x_1}$, dont la dérivée est $-\frac{k}{x_1^2}$. Or $k = x_1 x_2$ : il reste $-\frac{x_2}{x_1}$. « Marginal » signifie « pour le prochain petit morceau » : pour un trajet entier, l'échange est moins généreux, parce qu'en chemin les trajets deviennent moins rares.

Le TMS est un **goût**, il change d'un panier à l'autre. Le prix relatif est une donnée du **marché**, il ne dépend pas de ce que Lison achète.

:::point id=P2 type=nombre reponse="1.25"
Une étudiante note ses mois par le produit : cours de langue × livres. Avec $8$ cours et $10$ livres, combien de livres accepte-t-elle de rendre pour un petit supplément de cours, par cours ?
:::

## Le point où l'échange s'arrête {#S3}

Un sentier de montagne tout droit coupe des courbes de niveau. Tant qu'il en **traverse** une, il monte ou il descend. À son point le plus haut, il en **touche** une sans la traverser. La droite de budget est ce sentier, et les courbes d'indifférence sont les courbes de niveau.

:::definition id=def-optimum titre="Meilleur panier"
Le **meilleur panier** est celui qui a la note la plus haute parmi ceux que le revenu permet. Les économistes l'appellent aussi **optimum** du consommateur.
:::

:::propriete id=prop-tangence titre="La droite touche la courbe"
Quand on achète des deux biens et que la courbe d'indifférence est lisse (sans angle) et bombée vers l'origine, la droite de budget lui est tangente au meilleur panier :
$$TMS = \frac{p_1}{p_2}.$$
Ce que la personne accepterait de rendre est exactement ce que le marché demande.
:::

:::demonstration de=prop-tangence
**Idée.** Si les deux nombres diffèrent, un petit échange améliore le panier. Le meilleur panier est donc celui où plus aucun échange n'est utile.

Supposons Lison prête à rendre $4{,}5$ repas par trajet, alors que le marché n'en demande que $1{,}5$. Elle prend un petit supplément de trajet, au prix du marché : elle rend moins que ce qu'elle était prête à rendre. Elle y gagne.

Supposons l'inverse : elle n'en rendrait que $0{,}5$ par trajet, et le marché en demande $1{,}5$. Elle renonce à un petit morceau de trajet et reçoit $1{,}5$ repas par trajet, alors que $0{,}5$ aurait suffi. Elle y gagne aussi.

Il ne reste aucun échange à faire quand les deux nombres sont égaux.
:::

:::exemple titre="Le trouver par une dérivée"
Trouve le meilleur mois de Lison sans tableau.

--- solution ---
1. Elle dépense tout : $x_2 = 12 - 1{,}5x_1$.
2. Sa note ne dépend plus que de $x_1$ : $u = x_1(12 - 1{,}5x_1) = 12x_1 - 1{,}5x_1^2$.
3. $u' = 12 - 3x_1$ est positive avant $4$ et négative après. Le sommet est en $x_1 = 4$, donc $x_2 = 6$.
4. Contrôle : $\frac{6}{4} = 1{,}5$ et $\frac{12}{8} = 1{,}5$.
:::

:::propriete id=prop-moitie titre="Moitié-moitié pour la note produit"
Avec la note $x_1 x_2$, le meilleur panier donne la moitié du revenu à chaque bien :
$$x_1 = \frac{R}{2p_1}, \qquad x_2 = \frac{R}{2p_2}.$$
C'est une propriété de **cette** note. Avec d'autres goûts, les parts sont différentes.
:::

:::demonstration de=prop-moitie
**Idée.** L'égalité du TMS et du prix relatif devient une égalité de dépenses.

$\frac{x_2}{x_1} = \frac{p_1}{p_2}$ s'écrit aussi $p_1 x_1 = p_2 x_2$ : on dépense autant pour chaque bien. Comme les deux dépenses font $R$, chacune vaut $\frac{R}{2}$.
:::

:::attention
L'égalité vaut quand on achète **des deux** biens. Si deux compagnies font le même trajet à $12$ € et $10$ €, le TMS vaut $1$ partout et le prix relatif $1{,}2$. Les deux nombres ne se rejoignent pas : on achète tout à la moins chère. Le meilleur panier est alors au bout de la droite.
:::

:::point id=P3 type=nombre reponse="5.5" unite="séances"
Exemple fictif : Noor a $176$ € par mois pour des séances de kayak à $16$ € et des repas à $11$ €. Elle note ses mois par le produit des deux quantités. Combien de séances dans son meilleur mois, en moyenne ? Un nombre à virgule est possible.
:::

## Un prix baisse : deux effets {#S4}

Le trajet passe de $12$ à $6$ €. Avec ses $96$ €, le meilleur mois de Lison passe de $(4 ; 6)$ à $(8 ; 6)$. À $12$ € elle prend $4$ trajets, à $6$ € elle en prend $8$ : ce sont deux points de sa **courbe de demande**. Une courbe de demande sort donc d'un budget et d'un goût.

Pourquoi quatre trajets de plus ? Deux raisons se mélangent. Le trajet coûte moins de repas qu'avant. Et l'ancien mois ne coûte plus que $72$ € : Lison peut acheter davantage de tout.

:::definition id=def-effets titre="Effet de substitution et effet de revenu"
Le **revenu compensé** est la somme qui permet tout juste de racheter l'ancien panier aux nouveaux prix.

L'**effet de substitution** est le changement de quantité entre l'ancien panier et le meilleur panier avec le revenu compensé. Seul le prix relatif a bougé.

L'**effet de revenu** est le changement entre ce panier compensé et le panier final. Les prix sont les mêmes, seul le pouvoir d'achat change.
:::

D'autres cours compensent pour garder la même satisfaction ; les nombres changent un peu, l'idée non.

:::exemple titre="Lison, de 4 à 8 trajets"
Sépare la hausse de quatre trajets en deux effets.

--- solution ---
1. Revenu compensé : $4 \times 6 + 6 \times 8 = 72$ €, et non $96$ €.
2. Avec $72$ €, la moitié va au taxi : $36 / 6 = 6$ trajets. Substitution : $6 - 4 = 2$.
3. Avec $96$ €, elle prend $8$ trajets. Revenu : $8 - 6 = 2$.
4. Total : $2 + 2 = 4$.
:::

Ici, les deux effets sont égaux. C'est une particularité de la note $x_1 x_2$, pas une règle. Maud, qui consacre un quart de son budget au taxi, passe de $2$ à $4$ trajets, avec $3{,}5$ au milieu : substitution $1{,}5$, revenu $0{,}5$.

:::definition id=def-inferieur titre="Bien normal, bien inférieur"
Les prix ne changent pas. Un bien est **normal** pour une personne si elle en achète plus quand son revenu augmente. Il est **inférieur** si elle en achète moins. Le mot décrit un comportement à un niveau de revenu donné, pas la qualité de l'objet.
:::

Quand un prix baisse, l'effet de substitution pousse à acheter plus du bien. Pour un bien normal, l'effet de revenu va dans le même sens. Pour un bien inférieur, il va dans l'autre. S'il l'emportait, on achèterait moins d'un bien devenu moins cher : ce cas, dit de Giffen, est très rare.

:::point id=P4 type=nombre reponse="168" unite="€"
Exemple fictif : Salomé loue $7$ heures de studio à $15$ € et achète $21$ goûters à $5$ €. L'heure de studio passe à $9$ €. Quel revenu lui permet tout juste de racheter son ancien panier ?
:::

## Comme en entretien : l'argent ou le rabais ? {#S5}

:::propriete id=prop-argent titre="À coût égal, l'argent ne fait pas moins bien"
Un rabais mène une personne à un certain panier. Si l'on remplace le rabais par la somme qu'il coûtait, versée en argent, elle peut encore acheter ce panier au prix plein. Elle est donc au moins aussi satisfaite, quels que soient ses goûts.
:::

:::demonstration de=prop-argent
**Idée.** Compter deux fois le même panier : une fois avec le rabais, une fois au prix plein.

Avec un rabais de $s$ € par unité, elle achète $x_1$ et $x_2$ et dépense $(p_1 - s)x_1 + p_2 x_2 = R$. Celui qui aide paie $s x_1$.

S'il verse $s x_1$ en argent, le budget devient $R + s x_1$. Au prix plein, l'ancien panier coûte $p_1 x_1 + p_2 x_2 = R + s x_1$ : exactement ce budget. Il reste possible. Si elle en choisit un autre, c'est qu'elle le préfère.
:::

:::exemple titre="Les deux offres de l'hôpital"
Offre 1 : l'hôpital paie $6$ € sur chaque trajet à $12$ €. Offre 2 : il verse la même dépense en argent. Que choisit Lison dans chaque cas ?

--- solution ---
1. Offre 1 : $8$ trajets et $6$ repas, note $48$. L'hôpital paie $8 \times 6 = 48$ € : c'est un hasard si la note et la dépense portent le même nombre.
2. Offre 2 : $96 + 48 = 144$ €. La moitié pour chaque bien : $72 / 12 = 6$ trajets et $72 / 8 = 9$ repas, note $54$.
3. L'argent rend Lison plus contente. Le rabais lui fait prendre plus de taxis.
:::

Un **bon** non revendable, valable pour un seul bien, vaut de l'argent tant qu'il paie ce que la personne aurait acheté de toute façon. Il vaut moins dès qu'il la force à consommer plus de ce bien qu'elle n'en voudrait.

:::attention
Le modèle suppose deux biens, des goûts connus et stables, et une personne qui cherche ce qu'elle préfère. Il casse quand les goûts changent en route, quand on se trompe sur ce que l'on aime, ou quand le but n'est pas la satisfaction de la personne. Si la directrice veut des retours en taxi pour la **sécurité**, elle ne maximise pas la note de Lison, et le rabais peut être le bon outil. Selon le pays, l'impôt peut aussi changer la réponse.
:::

:::point id=P5 type=nombre reponse="120" unite="€"
Exemple fictif : un employeur paie $4$ € sur chaque cours à $10$ €. Aya prend $9$ cours et $5$ livres à $6$ €. L'employeur remplace la remise par la même dépense en argent. De quel budget dispose Aya ?
:::

:::resume
- Droite de budget : $p_1 x_1 + p_2 x_2 = R$, de pente $-\frac{p_1}{p_2}$. Un seul prix change : elle pivote. Le revenu change : elle glisse.
- La note range les paniers. TMS : ce que la personne rendrait du bien 2 pour un petit supplément du bien 1 ; $\frac{x_2}{x_1}$ pour la note $x_1 x_2$.
- Meilleur panier avec des deux biens : TMS $= \frac{p_1}{p_2}$. Sinon, il est au bout de la droite.
- Revenu compensé : l'ancien panier aux nouveaux prix. Avant lui, substitution ; après lui, revenu.
- À coût égal, l'argent satisfait au moins autant que le rabais. Le rabais, lui, pousse davantage vers le bien aidé.
- En anglais, dans un manuel : *budget line* (droite de budget), *indifference curve* (courbe d'indifférence), *marginal rate of substitution* (TMS), *substitution effect* et *income effect* (les deux effets).
:::

:::references
- [cfa-programme] couvre : le thème Economics du niveau I ; la page décrit les thèmes, pas leur contenu.
:::

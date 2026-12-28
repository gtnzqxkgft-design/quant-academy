## Marché primaire et marché secondaire {#S1}

:::presentation
Au chapitre précédent, tu as vu ce que sont une action, une obligation et un ETF. Ce chapitre explique comment ces titres s'achètent et se vendent. Une bourse n'est pas un lieu où l'on « trouve » un prix tout fait : c'est un mécanisme qui confronte des ordres d'achat et de vente et qui en déduit, à chaque instant, à quel prix et pour quelle quantité des échanges ont lieu. Ce mécanisme a des conséquences très concrètes pour un investisseur : le prix que tu paies n'est pas forcément le dernier cours affiché, un ordre mal choisi peut coûter cher, et une partie du coût d'une transaction n'apparaît sur aucun relevé de frais. Un gérant de portefeuille ou un chercheur quantitatif raisonne en permanence avec ces notions : coût d'exécution, liquidité, impact d'un ordre sur le prix. Une stratégie qui semble rentable sur le papier peut perdre de l'argent une fois ces coûts comptés.
:::

:::objectifs
- Distinguer le marché primaire, où un émetteur lève des capitaux, du marché secondaire, où les investisseurs échangent des titres existants.
- Lire un carnet d'ordres : meilleur prix acheteur et meilleur prix vendeur, fourchette, prix milieu, profondeur.
- Prévoir l'exécution d'un ordre au marché, d'un ordre à cours limité et d'un ordre à seuil de déclenchement, et calculer un prix moyen d'exécution.
- Déterminer le prix et le volume d'un fixing par le principe du volume maximal.
- Situer le rôle de chaque intermédiaire : courtier, entreprise de marché, chambre de compensation, dépositaire central, teneur de compte-conservateur.
- Évaluer le coût d'un aller-retour : fourchette, impact sur le prix et frais.
:::

Une entreprise qui veut financer un projet peut emprunter à une banque, émettre des obligations ou émettre des actions. Dans les deux derniers cas, elle vend des titres financiers (securities) à des investisseurs. Or une action n'a pas de date de remboursement : un investisseur l'achète bien plus volontiers s'il sait qu'il pourra la revendre un jour à quelqu'un d'autre. D'où deux marchés, liés l'un à l'autre : un marché où les titres naissent, et un marché où ils changent de mains.

:::definition id=def-marche-primaire titre="Marché primaire"
Le marché primaire (primary market) est le marché des titres nouvellement émis. L'émetteur (issuer), par exemple une entreprise ou un État, vend des titres qu'il crée ; l'argent payé par les investisseurs lui revient, diminué des frais d'émission. Exemples : une augmentation de capital (émission d'actions nouvelles par une société), l'émission d'un emprunt obligataire, une introduction en bourse (initial public offering, IPO) pour la partie qui consiste à émettre des actions nouvelles.
:::

Une introduction en bourse mélange souvent deux opérations : la société émet des actions nouvelles (marché primaire, l'argent va à la société), et des actionnaires existants, par exemple les fondateurs ou un fonds d'investissement, vendent une partie de leurs actions (l'argent va à ces vendeurs, pas à la société). Pour savoir qui encaisse quoi, il faut toujours se demander : ce titre existait-il avant l'opération ?

:::definition id=def-marche-secondaire titre="Marché secondaire"
Le marché secondaire (secondary market) est le marché où les investisseurs s'échangent des titres déjà émis. L'argent passe de l'acheteur au vendeur ; l'émetteur ne reçoit rien et le nombre de titres en circulation ne change pas. La bourse, au sens courant, est l'organisation la plus connue du marché secondaire.
:::

Le marché secondaire remplit deux fonctions. La première est la liquidité : un investisseur peut récupérer son argent en revendant ses titres, sans attendre que l'entreprise rembourse quoi que ce soit. La seconde est la formation des prix (price discovery) : le prix qui résulte des échanges rassemble les informations et les opinions de tous les participants, et il sert de référence pour évaluer les portefeuilles et pour fixer le prix des émissions futures. Les deux marchés se soutiennent : sans marché secondaire actif, il serait bien plus difficile et plus coûteux de vendre des titres sur le marché primaire.

Dans l'Union européenne, la directive sur les marchés d'instruments financiers (MIF, en anglais MiFID) distingue plusieurs lieux de négociation (trading venues) : le marché réglementé (regulated market), géré par une entreprise de marché (market operator), comme Euronext Paris ; le système multilatéral de négociation (SMN, en anglais multilateral trading facility, MTF), qui organise lui aussi la rencontre de nombreux acheteurs et vendeurs ; et, en dehors de ces plateformes, le marché de gré à gré (over-the-counter, OTC), où deux parties traitent directement entre elles. Une même action peut s'échanger sur plusieurs de ces lieux.

:::exemple titre="Ce que reçoit l'émetteur, ce que reçoit le vendeur"
Exemple fictif. La société Alpha s'introduit en bourse en émettant 4 000 000 actions nouvelles au prix de 25 EUR. Les frais d'émission (banques, avocats, documentation) représentent 3 % du montant levé. Six mois plus tard, l'action cote 31 EUR et un fonds achète en bourse 100 000 actions Alpha à d'autres investisseurs.

1. Combien la société a-t-elle reçu, net des frais, lors de l'introduction ?
2. Combien reçoit-elle lors de l'achat du fonds ?

--- solution ---

1. Montant brut levé : $4\,000\,000 \times 25 = 100\,000\,000$ EUR, soit 100 millions d'euros. Frais : $3\,\%$ de 100 millions, soit $0{,}03 \times 100 = 3$ millions d'euros. La société reçoit $100 - 3 = 97$ millions d'euros. C'est une opération du marché primaire.
2. Rien. L'achat du fonds a lieu sur le marché secondaire : le fonds paie $100\,000 \times 31 = 3\,100\,000$ EUR aux vendeurs des actions, pas à Alpha. La hausse de 25 à 31 EUR enrichit les actionnaires, pas la société. Elle compte quand même pour Alpha : si la société émet un jour de nouvelles actions, elle pourra les vendre plus cher, donc lever autant d'argent en créant moins d'actions.
:::

:::attention
« Le cours de l'action a doublé, donc la société a gagné de l'argent » est faux. Un cours de bourse est le prix auquel des investisseurs s'échangent des titres existants : la société n'encaisse rien quand il monte et ne décaisse rien quand il baisse. Son chiffre d'affaires et son résultat se lisent dans ses comptes (dernier chapitre de ce module), pas dans son cours.
:::

:::point id=P1 type=nombre reponse="36" unite="M EUR"
Exemple fictif. Une société cotée émet 1 500 000 actions nouvelles au prix de 24 EUR, sans frais. Combien lève-t-elle, en millions d'euros ?
:::

## Le carnet d'ordres {#S2}

Sur la plupart des bourses d'actions européennes, dont Euronext, la cotation est dirigée par les ordres (order-driven market) : le prix naît de la rencontre des ordres des investisseurs, rassemblés dans un carnet d'ordres. Sur d'autres marchés, dits dirigés par les prix (quote-driven market), des teneurs de marché (market makers) affichent en permanence un prix auquel ils achètent et un prix auquel ils vendent, et les investisseurs traitent avec eux ; c'est le cas d'une grande partie des marchés obligataires et des changes. Les deux logiques coexistent souvent : sur un marché dirigé par les ordres, des apporteurs de liquidité (liquidity providers) placent eux aussi des ordres dans le carnet, en échange d'avantages accordés par l'entreprise de marché.

:::definition id=def-ordre titre="Ordre de bourse"
Un ordre de bourse (order) est l'instruction, transmise par un investisseur à son intermédiaire, d'acheter ou de vendre un titre. Il précise au minimum le titre, le sens (achat ou vente), la quantité, le type d'ordre, qui fixe la condition de prix (section suivante), et la durée de validité : jour (l'ordre expire le soir s'il n'est pas exécuté), à date déterminée, ou à révocation (jusqu'à ce que tu l'annules, dans la limite de durée fixée par le marché ou par ton intermédiaire).
:::

:::definition id=def-carnet titre="Carnet d'ordres"
Le carnet d'ordres (order book) d'un titre est la liste, tenue par le marché, des ordres à cours limité en attente d'exécution. Il a deux côtés :

- le côté acheteur (bid side) : les ordres d'achat, classés du prix le plus élevé au prix le plus bas ;
- le côté vendeur (ask side, ou offer side) : les ordres de vente, classés du prix le plus bas au prix le plus élevé.

Chaque prix auquel des ordres attendent s'appelle une limite. Pour chaque limite, le carnet affiche la quantité totale demandée ou offerte, et souvent le nombre d'ordres.
:::

Voici le carnet de l'action Alpha à un instant donné, limité aux trois meilleures limites de chaque côté (exemple fictif, prix en EUR). On le lit à partir du centre : les deux prix les plus proches l'un de l'autre sont sur la première ligne.

| Quantité demandée | Prix acheteur | Prix vendeur | Quantité offerte |
|---|---|---|---|
| 300 | 49,95 | 50,00 | 200 |
| 500 | 49,90 | 50,05 | 400 |
| 700 | 49,85 | 50,10 | 1 000 |

Ce carnet dit par exemple que des investisseurs veulent acheter 300 titres à 49,95 EUR et que d'autres veulent vendre 200 titres à 50,00 EUR. Aucun échange n'a lieu entre eux, car les acheteurs ne veulent pas payer 50,00 EUR et les vendeurs ne veulent pas céder à 49,95 EUR. Les prix ne prennent pas n'importe quelle valeur : ils sont des multiples du pas de cotation (tick size), le plus petit écart autorisé entre deux prix. En Europe, ce pas dépend du prix de l'action et de sa liquidité, selon une grille réglementaire ; dans ce carnet fictif, les prix vont de 5 centimes en 5 centimes.

:::definition id=def-fourchette titre="Meilleures limites, fourchette et prix milieu"
On note $b$ le meilleur prix acheteur (best bid) : le prix le plus élevé auquel quelqu'un accepte d'acheter. On note $a$ le meilleur prix vendeur (best ask, ou best offer) : le prix le plus bas auquel quelqu'un accepte de vendre. Dans un carnet au repos, $b < a$ : sinon, les deux ordres se seraient déjà exécutés l'un contre l'autre.

- La fourchette (bid-ask spread) est $s = a - b$. Elle s'exprime en unités monétaires, ici en EUR, et vaut au moins un pas de cotation.
- Le prix milieu (mid price) est $m = \dfrac{a + b}{2}$, la moyenne des deux meilleures limites. On l'utilise comme estimation de la valeur du titre à cet instant.
- La fourchette relative est $\dfrac{s}{m}$, souvent exprimée en % : elle permet de comparer des titres dont les prix sont très différents.
:::

:::definition id=def-profondeur titre="Profondeur et liquidité"
La profondeur (depth) du carnet est la quantité disponible à une limite, ou cumulée sur plusieurs limites d'un même côté. Un titre est liquide (liquid) quand on peut en acheter ou en vendre rapidement une quantité importante sans faire beaucoup bouger son prix. Une fourchette étroite et une grande profondeur sont les deux signes d'un carnet liquide.
:::

Le cours affiché par les sites financiers est en général le dernier cours (last price), c'est-à-dire le prix du dernier échange. Ce n'est pas le prix auquel tu pourras acheter ou vendre : pour acheter tout de suite, il faut payer au moins $a$ ; pour vendre tout de suite, il faut accepter au plus $b$.

:::methode titre="Lire un carnet d'ordres"
1. Repère le meilleur prix vendeur $a$ (le plus bas du côté vendeur) et le meilleur prix acheteur $b$ (le plus haut du côté acheteur). Vérifie que $b < a$.
2. Calcule la fourchette $s = a - b$ et le prix milieu $m = \dfrac{a + b}{2}$.
3. Calcule la fourchette relative $\dfrac{s}{m}$ pour juger du coût d'un échange immédiat.
4. Additionne les quantités de chaque côté, limite après limite, pour mesurer la profondeur : c'est elle qui dit jusqu'où un gros ordre fera bouger le prix.
:::

:::exemple titre="Lire le carnet de l'action Alpha"
Exemple fictif. Pour le carnet d'Alpha ci-dessus, calcule la fourchette, le prix milieu, la fourchette relative (en %, arrondie au centième) et la profondeur cumulée des trois limites affichées de chaque côté.

--- solution ---

- Meilleures limites : $b = 49{,}95$ EUR (le prix le plus élevé du côté acheteur) et $a = 50{,}00$ EUR (le prix le plus bas du côté vendeur). On a bien $b < a$.
- Fourchette : $s = a - b = 50{,}00 - 49{,}95 = 0{,}05$ EUR.
- Prix milieu : $m = \dfrac{50{,}00 + 49{,}95}{2} = \dfrac{99{,}95}{2} = 49{,}975$ EUR.
- Fourchette relative : $\dfrac{s}{m} = \dfrac{0{,}05}{49{,}975} \approx 0{,}0010$, soit environ $0{,}10\,\%$.
- Profondeur cumulée : $300 + 500 + 700 = 1\,500$ titres du côté acheteur et $200 + 400 + 1\,000 = 1\,600$ titres du côté vendeur.

La fourchette vaut ici un seul pas de cotation, 5 centimes : c'est le minimum possible.
:::

Quand plusieurs ordres peuvent servir une même contrepartie, le marché doit décider lequel passe en premier. La règle la plus courante sur les bourses d'actions est simple et publique.

:::definition id=def-priorite titre="Priorité prix-temps"
Le marché sert les ordres selon la priorité prix-temps (price-time priority) :

1. priorité au prix : l'ordre d'achat au prix le plus élevé et l'ordre de vente au prix le plus bas passent en premier ;
2. à prix égal, priorité au temps : l'ordre arrivé le premier dans le carnet passe en premier.
:::

:::point id=P2 type=nombre reponse="0.06" unite="EUR"
Exemple fictif. Le meilleur prix acheteur d'une action est 31,40 EUR et son meilleur prix vendeur est 31,46 EUR. Quelle est la fourchette, en EUR ?
:::

## Types d'ordres et exécution {#S3}

Le type d'ordre fixe la condition de prix. Il en existe trois grandes familles, que l'on retrouve sur presque tous les marchés, avec des noms qui varient selon les plateformes et les courtiers.

:::definition id=def-ordre-marche titre="Ordre au marché"
Un ordre au marché (market order) demande d'acheter ou de vendre une quantité donnée tout de suite, au prix disponible. Un ordre d'achat au marché est servi par les ordres de vente du carnet, en commençant par la meilleure limite vendeuse, puis la suivante, et ainsi de suite jusqu'à ce que la quantité demandée soit atteinte ; un ordre de vente au marché descend de la même façon le côté acheteur. Il est prioritaire sur les autres ordres, mais il ne garantit aucun prix.
:::

:::definition id=def-ordre-limite titre="Ordre à cours limité"
Un ordre à cours limité (limit order) fixe un prix limite $L$. Un ordre d'achat ne s'exécute qu'à un prix inférieur ou égal à $L$ ; un ordre de vente, qu'à un prix supérieur ou égal à $L$. La partie qui ne peut pas s'exécuter immédiatement est inscrite dans le carnet, à la limite $L$, et attend une contrepartie. Cet ordre garantit le prix, mais pas l'exécution.
:::

:::definition id=def-ordre-stop titre="Ordres à seuil et à plage de déclenchement"
Un ordre à seuil de déclenchement (stop order) reste inactif tant que le marché n'a pas atteint un seuil $S$ : pour une vente, tant qu'aucun échange n'a eu lieu à un cours inférieur ou égal à $S$ ; pour un achat, tant qu'aucun échange n'a eu lieu à un cours supérieur ou égal à $S$. Une fois déclenché, il devient un ordre au marché.

Un ordre à plage de déclenchement (stop-limit order) a un seuil $S$ et une limite $L$ : une fois déclenché, il devient un ordre à cours limité à $L$.

L'usage le plus courant est l'ordre de vente à seuil placé sous le cours actuel pour limiter une perte (stop loss).
:::

Euronext propose aussi un ordre « à la meilleure limite », qui ne s'exécute qu'à la meilleure limite du côté opposé et dont le reste devient un ordre à cours limité à ce prix. Quel que soit son nom commercial, pour prévoir l'exécution d'un ordre, tu te poses toujours les mêmes questions : à quels prix accepte-t-il de s'exécuter, et quelles quantités le carnet lui offre-t-il à ces prix ?

:::exemple titre="Un ordre au marché traverse le carnet"
Exemple fictif. Sur le carnet d'Alpha de la section précédente, un investisseur passe un ordre d'achat au marché de 500 titres. Aucun autre ordre n'arrive pendant l'exécution. Détaille les exécutions, calcule le prix moyen payé par titre et décris le carnet après l'ordre.

--- solution ---

1. Meilleure limite vendeuse : 200 titres à 50,00 EUR. L'ordre les prend tous ; il reste $500 - 200 = 300$ titres à acheter.
2. Limite suivante : 400 titres à 50,05 EUR. L'ordre en prend 300 ; il reste 100 titres à 50,05 EUR dans le carnet.
3. Montant payé : $200 \times 50{,}00 + 300 \times 50{,}05 = 10\,000 + 15\,015 = 25\,015$ EUR.
4. Prix moyen d'exécution : $\dfrac{25\,015}{500} = 50{,}03$ EUR.
5. Après l'ordre, le meilleur prix vendeur est 50,05 EUR (100 titres) et le meilleur prix acheteur est toujours 49,95 EUR : la fourchette est passée de 0,05 à 0,10 EUR. L'ordre a consommé de la liquidité.

L'acheteur a payé en moyenne 50,03 EUR, soit 3 centimes de plus que le meilleur prix vendeur affiché avant son ordre, et $50{,}03 - 49{,}975 = 0{,}055$ EUR de plus que le prix milieu. Sur 500 titres, cela représente $500 \times 0{,}055 = 27{,}50$ EUR : un coût réel, qui n'apparaît sur aucune facture.
:::

Pour calculer un prix moyen d'exécution, on ne fait pas la moyenne simple des prix touchés : chaque prix compte autant de fois qu'il y a de titres exécutés à ce prix. Si un ordre est exécuté en $k$ fractions, la fraction numéro $i$ portant sur $q_i$ titres au prix $p_i$, et si $Q = q_1 + q_2 + \dots + q_k$ est la quantité totale exécutée, le prix moyen d'exécution est

$$\bar{p} = \dfrac{q_1 p_1 + q_2 p_2 + \dots + q_k p_k}{Q} = \dfrac{1}{Q} \sum_{i=1}^{k} q_i p_i.$$

Le symbole $\sum$ (la lettre grecque sigma majuscule) abrège une somme : $\displaystyle\sum_{i=1}^{k} q_i p_i$ se lit « somme des $q_i p_i$ pour $i$ allant de $1$ à $k$ » et désigne exactement $q_1 p_1 + q_2 p_2 + \dots + q_k p_k$. La lettre $i$ est un compteur, qui prend successivement les valeurs $1, 2, \dots, k$.

C'est une moyenne pondérée : le numérateur est le montant total échangé, le dénominateur le nombre total de titres. Dans l'exemple, $k = 2$, $q_1 = 200$, $p_1 = 50{,}00$, $q_2 = 300$, $p_2 = 50{,}05$ et $Q = 500$.

:::propriete id=prop-prix-moyen titre="Encadrement du prix moyen d'exécution"
Soit un ordre exécuté en $k$ fractions aux prix $p_1 \leq p_2 \leq \dots \leq p_k$, pour des quantités $q_1, \dots, q_k$ strictement positives, de total $Q$. Alors

$$p_1 \leq \bar{p} \leq p_k,$$

et si au moins deux de ces prix sont différents ($p_1 < p_k$), les deux inégalités sont strictes. En particulier, un ordre d'achat au marché qui touche au moins deux limites est exécuté à un prix moyen strictement supérieur au meilleur prix vendeur affiché avant l'ordre ; un ordre de vente au marché qui touche au moins deux limites, à un prix moyen strictement inférieur au meilleur prix acheteur.
:::

:::demonstration de=prop-prix-moyen
**Idée.** Une moyenne pondérée par des poids positifs ne peut pas sortir de l'intervalle formé par la plus petite et la plus grande des valeurs moyennées. On le vérifie en encadrant chaque terme du numérateur, puis en additionnant.

1. Les prix sont rangés par ordre croissant, donc pour tout $i$ entre $1$ et $k$ : $p_1 \leq p_i \leq p_k$.
2. On multiplie par $q_i > 0$, ce qui conserve le sens des inégalités (multiplier par un nombre positif ne retourne pas une inégalité) : $q_i p_1 \leq q_i p_i \leq q_i p_k$.
3. On additionne ces $k$ encadrements. À gauche, $q_1 p_1 + \dots + q_k p_1 = (q_1 + \dots + q_k)\, p_1 = Q\, p_1$ ; à droite, de même, on obtient $Q\, p_k$. Donc $Q\, p_1 \leq \sum_{i=1}^{k} q_i p_i \leq Q\, p_k$.
4. On divise par $Q > 0$, ce qui conserve le sens des inégalités : $p_1 \leq \bar{p} \leq p_k$.
5. Cas strict. Si $p_1 < p_k$, l'encadrement de l'étape 2 pour $i = k$ donne $q_k p_1 < q_k p_k$, car $q_k > 0$ : une inégalité stricte dans une somme d'inégalités rend la somme stricte, donc $Q\, p_1 < \sum q_i p_i$ et $p_1 < \bar{p}$. De même, pour $i = 1$, $q_1 p_1 < q_1 p_k$ donne $\bar{p} < p_k$.
6. Application. Un achat au marché touche les limites vendeuses dans l'ordre croissant des prix, à partir de $p_1 = a$ ; s'il en touche au moins deux, $p_1 < p_k$ et donc $\bar{p} > a$. Une vente au marché touche les limites acheteuses dans l'ordre décroissant, à partir de $b$, qui est alors le plus grand des prix touchés ; le même raisonnement donne $\bar{p} < b$.
:::

:::exemple titre="Un ordre à cours limité partiellement exécuté"
Exemple fictif. Toujours sur le carnet initial d'Alpha, un investisseur passe un ordre d'achat à cours limité à 50,05 EUR portant sur 800 titres. Que se passe-t-il ?

--- solution ---

1. La limite de 50,05 EUR est supérieure ou égale au meilleur prix vendeur, 50,00 EUR : l'ordre s'exécute immédiatement, contre les ordres de vente dont le prix est inférieur ou égal à 50,05 EUR.
2. Il prend 200 titres à 50,00 EUR, puis 400 titres à 50,05 EUR : $200 + 400 = 600$ titres exécutés, pour $200 \times 50{,}00 + 400 \times 50{,}05 = 10\,000 + 20\,020 = 30\,020$ EUR.
3. La limite vendeuse suivante, 50,10 EUR, dépasse la limite de l'ordre : les $800 - 600 = 200$ titres restants ne s'exécutent pas. Ils sont inscrits dans le carnet, du côté acheteur, à 50,05 EUR.
4. Nouveau carnet : meilleur prix acheteur 50,05 EUR (200 titres, le reste de l'ordre), meilleur prix vendeur 50,10 EUR (1 000 titres). La fourchette vaut de nouveau 0,05 EUR.

Les exécutions ont eu lieu aux prix des ordres qui attendaient déjà dans le carnet, 50,00 EUR puis 50,05 EUR. Un ordre à cours limité fixe le pire prix acceptable, pas le prix payé.
:::

:::exemple titre="Ordre à seuil et ordre à plage après une mauvaise nouvelle"
Exemple fictif. Tu détiens 300 actions Bêta, qui cotent 52 EUR. Tu places un ordre de vente à seuil de déclenchement à 48 EUR. Un soir, la société annonce une forte baisse de ses ventes. Le lendemain, le premier échange de la séance a lieu à 44,80 EUR ; juste après, le côté acheteur du carnet est : 100 titres à 44,70 EUR, 150 titres à 44,60 EUR, 400 titres à 44,50 EUR.

1. Ton ordre est-il déclenché ? Si oui, à quel prix moyen es-tu exécuté ?
2. Même question avec un ordre à plage de déclenchement de seuil 48 EUR et de limite 47 EUR.

--- solution ---

1. Le premier échange a lieu à 44,80 EUR, un cours inférieur ou égal au seuil de 48 EUR : l'ordre est déclenché et devient un ordre de vente au marché de 300 titres. Il descend le côté acheteur : 100 titres à 44,70 EUR, 150 titres à 44,60 EUR, puis les 50 derniers à 44,50 EUR. Montant reçu : $100 \times 44{,}70 + 150 \times 44{,}60 + 50 \times 44{,}50 = 4\,470 + 6\,690 + 2\,225 = 13\,385$ EUR. Prix moyen : $\dfrac{13\,385}{300} \approx 44{,}62$ EUR, bien en dessous du seuil de 48 EUR.
2. L'ordre est déclenché de la même façon, mais il devient un ordre de vente à cours limité à 47 EUR. Aucun acheteur n'offre 47 EUR ou plus : rien ne s'exécute, et l'ordre attend dans le carnet. Tu détiens toujours tes 300 actions, qui ne se vendraient plus qu'à environ 44,70 EUR.

Conclusion : l'ordre à seuil assure l'exécution dès lors qu'il y a des acheteurs en face, mais pas le prix ; l'ordre à plage garantit un prix minimal, mais pas l'exécution. Aucun des deux ne protège contre un cours qui ouvre directement très en dessous du seuil.
:::

:::attention
Un ordre au marché sur un titre peu liquide peut coûter très cher : si le carnet est peu profond, l'ordre traverse de nombreuses limites, et chaque limite supplémentaire éloigne encore le prix moyen du meilleur prix affiché. Sur un titre peu liquide, ou à l'ouverture d'une séance agitée, un ordre à cours limité évite ce genre de surprise, au risque de ne pas être servi. Et un ordre à seuil n'est pas une assurance : il fixe le moment où tu vends, pas le prix auquel tu vends.
:::

Le programme ci-dessous rejoue l'ordre d'achat au marché de 500 titres sur le carnet d'Alpha. Tu n'as pas à savoir l'écrire aujourd'hui : les listes et la boucle `for` sont introduites dans le premier module de Python. Lis-le ligne par ligne. Le côté vendeur est une liste de couples `(prix, quantité)`, rangés de la meilleure limite à la moins bonne. La boucle parcourt les limites dans cet ordre ; à chaque limite, `min(reste, quantite)` est la quantité exécutée, car on ne peut prendre ni plus que ce qui reste à acheter, ni plus que ce qui est offert. Le montant et le reste sont mis à jour après chaque exécution.

:::python
```python
# Exemple fictif : ordre d'achat au marché de 500 titres sur le carnet d'Alpha.
# Côté vendeur : (prix, quantité), de la meilleure limite à la moins bonne.
vendeurs = [(50.00, 200), (50.05, 400), (50.10, 1000)]
a_acheter = 500
reste = a_acheter
montant = 0.0
for prix, quantite in vendeurs:
    executee = min(reste, quantite)
    if executee > 0:
        print(f"{executee} titres à {prix:.2f} EUR")
        montant = montant + executee * prix
        reste = reste - executee
print(f"Montant payé : {montant:.2f} EUR")
print(f"Prix moyen : {montant / (a_acheter - reste):.4f} EUR")
print(f"Titres non exécutés : {reste}")
```
```sortie
200 titres à 50.00 EUR
300 titres à 50.05 EUR
Montant payé : 25015.00 EUR
Prix moyen : 50.0300 EUR
Titres non exécutés : 0
```
:::

Python écrit les nombres décimaux avec un point et refuse les espaces dans un nombre. Si tu remplaces la ligne `a_acheter = 500` par `a_acheter = 2000`, le programme affiche 400 titres non exécutés, car le carnet affiché ne contient que 1 600 titres à vendre, et le prix moyen est calculé sur les 1 600 titres exécutés. Un vrai ordre au marché continuerait alors sur les limites suivantes, invisibles ici, ou resterait en partie non exécuté.

:::point id=P3 type=nombre reponse="20.075" unite="EUR"
Exemple fictif. Un ordre d'achat au marché de 400 titres rencontre le côté vendeur suivant : 100 titres à 20,00 EUR, 300 titres à 20,10 EUR, 500 titres à 20,20 EUR. Quel est le prix moyen d'exécution par titre, en EUR ? Donne la valeur exacte.
:::

## La séance de bourse : fixings et cotation en continu {#S4}

Une séance de bourse ne se déroule pas d'un seul bloc. Sur Euronext comme sur la plupart des bourses d'actions, elle comprend :

1. une pré-ouverture : les ordres s'accumulent dans le carnet, mais aucun échange n'a lieu ; le marché publie en continu le prix d'ouverture qui résulterait des ordres présents ;
2. le fixing d'ouverture : tous les ordres compatibles s'exécutent en même temps, à un prix unique ;
3. la cotation en continu : chaque nouvel ordre est confronté immédiatement au carnet, comme dans les exemples de la section précédente ;
4. une phase de pré-clôture suivie du fixing de clôture, dont le prix est en général retenu comme cours de clôture officiel.

Sur Euronext Paris, la cotation en continu des actions les plus échangées se déroule de 9 h à 17 h 30, heure de Paris, entre le fixing d'ouverture et le fixing de clôture. Ces horaires sont fixés et publiés par l'entreprise de marché et peuvent changer : vérifie-les à la source avant de t'en servir. Les titres peu échangés peuvent n'être cotés que par fixings, à quelques heures fixes de la journée, car un carnet presque vide en continu produirait des prix très erratiques. Enfin, des coupe-circuits (circuit breakers) protègent le marché : si un ordre devait faire varier le cours au-delà d'un seuil fixé autour d'un prix de référence, la cotation est interrompue quelques minutes (Euronext parle de « réservation »), puis reprend par un fixing.

:::definition id=def-fixing titre="Fixing (enchère)"
Un fixing (call auction) est une phase pendant laquelle les ordres s'accumulent dans le carnet sans s'exécuter, puis s'exécutent tous en même temps, à un prix unique. Pour chaque prix candidat $p$, on définit :

- la demande cumulée $D(p)$ : la quantité totale des ordres d'achat prêts à payer $p$, c'est-à-dire les ordres au marché et les ordres limités de limite supérieure ou égale à $p$ ;
- l'offre cumulée $O(p)$ : la quantité totale des ordres de vente prêts à recevoir $p$, c'est-à-dire les ordres au marché et les ordres limités de limite inférieure ou égale à $p$ ;
- le volume échangeable $V(p) = \min\big(D(p), O(p)\big)$, le plus petit des deux nombres, car on ne peut pas échanger plus de titres que ce que l'un des deux côtés accepte.

Le prix de fixing est le prix $p$ qui rend $V(p)$ maximal : c'est le principe du volume maximal. Quand plusieurs prix donnent le même volume maximal, le marché applique des règles de départage publiées (par exemple le plus faible déséquilibre entre offre et demande, puis la proximité d'un prix de référence), que ce chapitre n'utilise pas.
:::

Quand $p$ augmente, des acheteurs renoncent et des vendeurs se présentent : $D(p)$ ne peut que diminuer ou rester stable, et $O(p)$ ne peut qu'augmenter ou rester stable. Le volume maximal se trouve donc près du prix où les deux totaux se croisent. Il suffit de calculer $V(p)$ aux prix où se trouvent des ordres, car entre deux limites consécutives, $D$ et $O$ ne changent pas.

:::methode titre="Trouver le prix d'un fixing"
1. Range les prix limites présents dans le carnet par ordre croissant : ce sont les prix candidats.
2. Pour chaque prix candidat $p$, calcule $D(p)$ en additionnant les ordres au marché à l'achat et les achats de limite $\geq p$, puis $O(p)$ en additionnant les ordres au marché à la vente et les ventes de limite $\leq p$.
3. Calcule $V(p) = \min\big(D(p), O(p)\big)$ et retiens le prix qui le rend maximal.
4. Sers ensuite les ordres par priorité prix-temps : tous les titres échangés le sont au prix de fixing.
:::

:::exemple titre="Le fixing d'ouverture de l'action Gamma"
Exemple fictif. Pendant la pré-ouverture, le carnet de l'action Gamma a reçu uniquement des ordres à cours limité :

- à l'achat : 300 titres à 20,30 EUR, 200 titres à 20,20 EUR, 400 titres à 20,10 EUR ;
- à la vente : 250 titres à 20,00 EUR, 300 titres à 20,10 EUR, 350 titres à 20,20 EUR, 200 titres à 20,30 EUR.

Détermine le prix de fixing, le volume échangé et le carnet après le fixing.

--- solution ---

Les prix candidats sont 20,00 ; 20,10 ; 20,20 et 20,30 EUR. Par exemple, à 20,20 EUR, les acheteurs prêts à payer ce prix sont ceux de limite 20,30 et 20,20 : $D = 300 + 200 = 500$ ; les vendeurs prêts à recevoir ce prix sont ceux de limite 20,00, 20,10 et 20,20 : $O = 250 + 300 + 350 = 900$. En procédant de même à chaque prix :

| Prix (EUR) | Demande cumulée $D(p)$ | Offre cumulée $O(p)$ | Volume $V(p)$ |
|---|---|---|---|
| 20,00 | 900 | 250 | 250 |
| 20,10 | 900 | 550 | 550 |
| 20,20 | 500 | 900 | 500 |
| 20,30 | 300 | 1 100 | 300 |

Le volume est maximal, 550 titres, à 20,10 EUR : c'est le prix de fixing. Les 550 titres offerts à 20,10 EUR ou moins (250 + 300) sont tous vendus. Du côté acheteur, la demande à ce prix est de 900 titres, mais seuls 550 sont disponibles : par priorité de prix, l'ordre à 20,30 EUR reçoit ses 300 titres, celui à 20,20 EUR ses 200 titres, et l'ordre à 20,10 EUR seulement $550 - 300 - 200 = 50$ titres sur 400.

Tous ces échanges se font à 20,10 EUR, y compris pour l'acheteur qui acceptait de payer 20,30 EUR. Après le fixing, le carnet contient 350 titres à l'achat à 20,10 EUR (le reste du dernier ordre) et, à la vente, 350 titres à 20,20 EUR et 200 titres à 20,30 EUR : la cotation en continu commence avec une fourchette de 0,10 EUR.
:::

:::point id=P4 type=nombre reponse="10.1" unite="EUR"
Exemple fictif. Ordres d'un fixing : à l'achat, 400 titres à 10,20 EUR et 300 titres à 10,10 EUR ; à la vente, 200 titres à 10,00 EUR, 300 titres à 10,10 EUR et 500 titres à 10,20 EUR. Quel est le prix de fixing, en EUR ?
:::

:::finance faits="cac40_fin_2025,cac40_var_2025_pct"
Le CAC 40 est l'indice de 40 grandes actions cotées sur Euronext Paris. Le 31 décembre 2025, dernière séance de 2025, il a clôturé à 8 149,50 points, en hausse de 10,42 % sur l'année 2025. C'est un indice de prix : les dividendes versés par les sociétés ne sont pas réinvestis dans son calcul.

Ce niveau de clôture n'est pas le prix moyen de la journée : il est calculé à partir du dernier cours de chacune des 40 actions, qui est en général le prix de son fixing de clôture. Voilà pourquoi le fixing de clôture joue un rôle si important. Les fonds indiciels et les ETF, dont la valeur est calculée sur les cours de clôture, ont intérêt à acheter et à vendre à ce prix-là pour suivre leur indice au plus près ; ils y concentrent une partie de leurs ordres, ce qui rend ce fixing particulièrement liquide. Pour toi, la conséquence pratique est simple : un cours de clôture est un prix d'enchère, pas un prix auquel tu aurais pu traiter à n'importe quel moment de la journée. Ces chiffres décrivent le passé ; ils ne disent rien des variations futures.
:::

## Intermédiaires, règlement-livraison et coûts {#S5}

Entre le moment où tu cliques sur « acheter » et le moment où les titres sont à ton nom, plusieurs institutions interviennent, chacune avec un rôle précis. Les connaître permet de savoir qui garantit quoi, et qui te facture quoi.

:::definition id=def-intermediaires titre="Les intermédiaires d'une transaction"
- Le courtier (broker) : en France, un prestataire de services d'investissement (PSI) agréé, par exemple une banque, une entreprise d'investissement ou un courtier en ligne. Il reçoit ton ordre, le transmet au marché, directement s'il en est membre ou par l'intermédiaire d'un membre, et te facture des frais de courtage (brokerage fees).
- L'entreprise de marché (market operator), qui gère la bourse (exchange) : elle admet les titres à la négociation, tient le carnet d'ordres, apparie les ordres selon ses règles et publie les cours. Exemple : Euronext pour Euronext Paris.
- La chambre de compensation (clearing house), qui agit comme contrepartie centrale (central counterparty, CCP) : après chaque transaction, elle s'interpose entre l'acheteur et le vendeur et devient l'acheteur de chaque vendeur et le vendeur de chaque acheteur. Elle exige de ses membres, les établissements qui compensent les transactions, des dépôts de garantie (margins). Si l'un d'eux fait défaut, ses contreparties sont quand même servies.
- Le dépositaire central de titres (central securities depository, CSD), qui assure le règlement-livraison (settlement) : les titres passent du compte de l'établissement du vendeur à celui de l'établissement de l'acheteur, et l'argent en sens inverse, en même temps (livraison contre paiement, delivery versus payment). En France, il tient les comptes des établissements, pas ceux des investisseurs particuliers.
- Le teneur de compte-conservateur (custodian), souvent ta banque ou ton courtier : il tient ton compte-titres, conserve tes titres et y enregistre les achats, les ventes et les dividendes.
:::

Le règlement-livraison n'est pas instantané. En Europe, il intervient, à la date de rédaction de ce cours, deux jours ouvrés après la négociation (on note J+2) ; certains marchés, dont les États-Unis, règlent déjà en un jour ouvré (J+1), et un passage à J+1 est programmé dans l'Union européenne. Ce délai explique, par exemple, qu'une vente ne rende pas toujours son produit disponible immédiatement sur ton compte. L'ensemble est surveillé par des régulateurs : en France, l'Autorité des marchés financiers (AMF) ; au niveau européen, l'Autorité européenne des marchés financiers (ESMA).

:::point id=P5 type=texte reponse="chambre de compensation|la chambre de compensation|une chambre de compensation|contrepartie centrale|la contrepartie centrale|chambre de compensation contrepartie centrale|clearing house|central counterparty|CCP"
Quel organisme devient l'acheteur de chaque vendeur et le vendeur de chaque acheteur, pour garantir la bonne fin des transactions ? Réponds en quelques mots.
:::

Une transaction a donc trois sortes de coûts. Les coûts explicites sont facturés : frais de courtage et, selon les titres, taxes (en France, une taxe sur les transactions financières s'applique à l'achat de certaines actions). Les coûts implicites ne sont facturés par personne : la fourchette, puisqu'on achète au prix vendeur et qu'on vend au prix acheteur, et l'impact sur le prix (market impact), quand un ordre traverse plusieurs limites. La propriété suivante mesure le coût de la fourchette.

:::propriete id=prop-aller-retour titre="Coût d'un aller-retour immédiat"
On achète $q$ titres au meilleur prix vendeur $a$, puis on les revend aussitôt au meilleur prix acheteur $b$ ; les quantités disponibles à ces deux limites suffisent et le carnet n'a pas changé entre-temps. Hors frais, la perte vaut $q\,s$, où $s = a - b$ est la fourchette. Par rapport à la valeur au prix milieu $m$, chacune des deux transactions coûte $q\,\dfrac{s}{2}$ : on achète à $a = m + \dfrac{s}{2}$ et on vend à $b = m - \dfrac{s}{2}$.
:::

:::demonstration de=prop-aller-retour
**Idée.** On écrit ce que l'on paie et ce que l'on reçoit, puis on exprime $a$ et $b$ à l'aide de $m$ et de $s$.

1. À l'achat, on paie $q\,a$ ; à la vente, on reçoit $q\,b$.
2. La perte est la différence : $q\,a - q\,b = q\,(a - b) = q\,s$, en factorisant par $q$.
3. Par définition, $m = \dfrac{a + b}{2}$ et $s = a - b$. Donc $m + \dfrac{s}{2} = \dfrac{a + b}{2} + \dfrac{a - b}{2} = \dfrac{2a}{2} = a$, et $m - \dfrac{s}{2} = \dfrac{a + b}{2} - \dfrac{a - b}{2} = \dfrac{2b}{2} = b$.
4. L'achat coûte donc $q\,(a - m) = q\,\dfrac{s}{2}$ de plus que la valeur des titres au prix milieu, et la vente rapporte $q\,(m - b) = q\,\dfrac{s}{2}$ de moins. Le total fait bien $q\,\dfrac{s}{2} + q\,\dfrac{s}{2} = q\,s$.
:::

:::finance sans_donnees="exemple fictif : coût d'un aller-retour sur une grande et une petite capitalisation"
Exemple fictif. Tu investis 10 000 EUR dans chacune de deux actions, puis tu revends tout aussitôt, carnets inchangés. Ton courtier facture 0,1 % du montant de chaque transaction.

- Action Delta, très liquide : $b = 99{,}98$ EUR et $a = 100{,}00$ EUR. Tu achètes 100 titres pour $100 \times 100{,}00 = 10\,000$ EUR et tu les revends $100 \times 99{,}98 = 9\,998$ EUR. Coût de la fourchette : $100 \times 0{,}02 = 2$ EUR. Frais : $0{,}001 \times 10\,000 + 0{,}001 \times 9\,998 = 10 + 9{,}998 \approx 20$ EUR. Total : environ 22 EUR, soit $0{,}22\,\%$ du montant investi, dont l'essentiel en frais de courtage.
- Action Epsilon, peu liquide : $b = 9{,}80$ EUR et $a = 10{,}00$ EUR. Tu achètes 1 000 titres pour $10\,000$ EUR et tu les revends $1\,000 \times 9{,}80 = 9\,800$ EUR. Coût de la fourchette : $1\,000 \times 0{,}20 = 200$ EUR. Frais : $10 + 9{,}80 = 19{,}80$ EUR. Total : $219{,}80$ EUR, soit environ $2{,}2\,\%$ du montant investi, dont l'essentiel dû à la fourchette.

Pour un investisseur qui garde ses titres des années, quelques dixièmes de pour cent comptent peu. Pour une stratégie qui achète et revend souvent, ces coûts se répètent à chaque transaction : un chercheur quantitatif qui teste une stratégie sur des données passées sans les déduire surestime systématiquement son rendement. Et si l'ordre est assez gros pour traverser plusieurs limites, il faut ajouter l'impact sur le prix, calculé avec le prix moyen d'exécution de la section *Types d'ordres et exécution*.
:::

:::point id=P6 type=nombre reponse="60" unite="EUR"
Exemple fictif. La fourchette d'une action est de 0,03 EUR et la profondeur aux meilleures limites est suffisante. Tu achètes 2 000 titres au meilleur prix vendeur et tu les revends aussitôt au meilleur prix acheteur, carnet inchangé. Quelle est ta perte hors frais, en EUR ?
:::

## Comme en entretien {#S6}

Devant n'importe quel gain annoncé, pose deux questions : « à quel prix as-tu vraiment acheté ? » et « à qui aurais-tu vraiment vendu ? ».

:::exemple titre="Une stratégie gagnante, avant les coûts"
Exemple fictif. Une stratégie gagne $0{,}25$ % par aller-retour si l'on achète et revend au prix milieu. La fourchette relative vaut $0{,}10$ %. Le courtier prend $0{,}05$ % par ordre. Elle fait $80$ allers-retours par an. Est-elle rentable ?

--- solution ---

1. **Comment y penser.** Un gain mesuré au prix milieu suppose que quelqu'un traite avec toi au milieu. Avec des ordres au marché, ce n'est pas le cas. On retire la fourchette une fois, la commission deux fois.
2. Par aller-retour : $0{,}25 - 0{,}10 - 2 \times 0{,}05 = 0{,}05$ %.
3. Sur l'année, sans réinvestir : $80 \times 0{,}05 = 4$ %, contre $80 \times 0{,}25 = 20$ % sur le papier.
4. **À voix haute.** « Elle reste gagnante, mais les coûts mangent les quatre cinquièmes du gain. Si la fourchette double un jour de panique, elle devient perdante : je le vérifierais avant d'y mettre de l'argent. »
:::

:::exemple titre="Une grosse position dans une petite société"
Exemple fictif. Un fonds détient $6\,000$ titres. Dernier cours : $20$ €. Les acheteurs qui attendent : $2\,000$ titres à $19{,}80$ €, $2\,000$ à $19{,}50$ €, $5\,000$ à $19{,}00$ €. Combien vaut sa position s'il doit sortir aujourd'hui ?

--- solution ---

1. **Comment y penser.** Le dernier cours concerne un seul échange. On descend le côté acheteur jusqu'au dernier titre.
2. $2\,000 \times 19{,}80 + 2\,000 \times 19{,}50 + 2\,000 \times 19{,}00 = 39\,600 + 39\,000 + 38\,000 = 116\,600$ €.
3. À l'écran : $6\,000 \times 20 = 120\,000$ €. L'écart, $3\,400$ €, fait environ $2{,}8$ %.
4. **À voix haute.** « La position affiche cent vingt mille euros et en rapporterait cent seize mille six cents. Si le fonds a du temps, il vend par petits morceaux, en acceptant que le cours bouge entre-temps. »
:::

:::resume
- Marché primaire : l'émetteur vend des titres nouveaux et encaisse l'argent. Marché secondaire : les investisseurs s'échangent des titres existants ; l'émetteur ne reçoit rien. Le secondaire apporte la liquidité et la formation des prix.
- Le carnet d'ordres range les ordres à cours limité en attente : achats du plus cher au moins cher, ventes du moins cher au plus cher. Meilleur prix acheteur $b$, meilleur prix vendeur $a$, fourchette $s = a - b$, prix milieu $m = \dfrac{a + b}{2}$, fourchette relative $\dfrac{s}{m}$, profondeur. Les ordres sont servis par priorité prix-temps.
- Ordre au marché : exécution immédiate, aucun prix garanti. Ordre à cours limité : prix garanti, exécution non garantie. Ordre à seuil : devient un ordre au marché une fois le seuil atteint ; ordre à plage : devient un ordre limité.
- Prix moyen d'exécution : $\bar{p} = \dfrac{1}{Q} \sum q_i p_i$, une moyenne pondérée, toujours comprise entre le premier et le dernier prix touchés, et strictement au-delà du meilleur prix dès que l'ordre touche deux limites.
- Fixing : tous les ordres s'exécutent au même prix, celui qui maximise $V(p) = \min\big(D(p), O(p)\big)$. Un cours de clôture est en général un prix de fixing.
- Courtier, entreprise de marché, chambre de compensation (contrepartie centrale), dépositaire central (règlement-livraison), teneur de compte-conservateur : chacun a un rôle distinct.
- Un aller-retour immédiat coûte $q\,s$ hors frais, plus les frais explicites et l'impact sur le prix.
:::

:::references
- [cfa-programme] couvre : l'organisation des marchés étudiée dans la partie consacrée aux actions (Equity) du niveau I : marchés primaire et secondaire, types d'ordres, marchés dirigés par les ordres ou par les prix, enchères et cotation en continu, compensation et règlement-livraison ; en anglais.
- [bkm-investments] couvre : l'émission des titres, le fonctionnement des marchés secondaires, les types d'ordres (au marché, à cours limité, stop) et la fourchette acheteur-vendeur, dans un manuel de référence ; en anglais, à lire après ce chapitre.
:::

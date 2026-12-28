## Les marchés financiers et leurs titres {#S1}

:::presentation
Une entreprise qui construit une usine, un État qui finance son déficit, un ménage qui veut faire fructifier son épargne : les marchés financiers relient ceux qui ont besoin de capitaux et ceux qui en ont à placer. Ce chapitre présente les trois instruments que tu croiseras chaque semaine dans ton master et dans ta vie d'investisseur, l'action, l'obligation et l'ETF, ainsi que les indices boursiers qui servent à mesurer un marché. Pour chaque instrument, tu apprendras à dire précisément quels droits il donne, quels flux d'argent il produit et quels risques il fait courir. C'est le vocabulaire de base de tout cours de marchés financiers et du niveau I du programme CFA ; les termes anglais sont donnés entre parenthèses, car tu les liras partout.
:::

:::objectifs
- Définir un titre financier et distinguer un titre de propriété d'un titre de créance.
- Décrire une action : droits de l'actionnaire, dividendes, capitalisation boursière, rendement du dividende et risques.
- Décrire une obligation à taux fixe : valeur nominale, coupon, échéance, rendement courant, et expliquer pourquoi son prix baisse quand les taux montent.
- Expliquer ce que mesure un indice boursier, distinguer un indice de prix d'un indice dividendes réinvestis et calculer la variation d'un indice pondéré par la capitalisation.
- Expliquer ce que réplique un ETF, calculer sa valeur liquidative et l'effet de ses frais, et citer ses risques.
:::

Commence par une question simple : d'où vient l'argent qui finance une entreprise ? Une entreprise qui construit une usine dépense aujourd'hui et ne sera payée par ses clients que pendant les années suivantes. De l'autre côté, des ménages épargnent une partie de leurs revenus et cherchent à la placer. Les économistes appellent les premiers des agents à besoin de financement et les seconds des agents à capacité de financement. Deux circuits les relient :

- le **financement intermédié** : une banque collecte l'épargne et prête à l'entreprise ; l'épargnant n'a aucun lien direct avec l'entreprise ;
- le **financement de marché** : l'entreprise, ou l'État, émet des titres que les investisseurs achètent, directement ou par l'intermédiaire de fonds, d'assureurs ou de caisses de retraite, que l'on appelle des investisseurs institutionnels.

Ce chapitre étudie le second circuit.

:::definition id=def-titre-financier titre="Titre financier, émetteur, investisseur"
Un **titre financier** (security) est un contrat négociable qui donne à son détenteur des droits sur des flux d'argent futurs. Celui qui crée le titre et le vend pour se financer est l'**émetteur** (issuer) : une entreprise, un État, une collectivité locale. Celui qui l'achète est l'**investisseur**. « Négociable » signifie que le détenteur peut revendre le titre à un autre investisseur sans demander l'accord de l'émetteur.
:::

Les titres se rangent en deux grandes familles, selon le lien entre l'investisseur et l'émetteur :

- les **titres de propriété** (equity) : l'investisseur devient copropriétaire de l'émetteur ; l'action en est l'exemple type (section *L'action : un titre de propriété*) ;
- les **titres de créance** (debt) : l'investisseur prête de l'argent à l'émetteur ; l'obligation en est l'exemple type (section *L'obligation : un titre de créance*).

Une troisième catégorie regroupe les **fonds d'investissement**, qui détiennent un panier de titres pour le compte de leurs porteurs de parts ; l'ETF, étudié dans la section *Les ETF : répliquer un indice*, en est un. On appelle **classe d'actifs** (asset class) un ensemble de placements aux caractéristiques et aux risques voisins : actions, obligations, placements monétaires, immobilier, matières premières.

Un titre naît sur le **marché primaire**, quand l'émetteur le vend pour la première fois, puis s'échange entre investisseurs sur le **marché secondaire**, la bourse. L'émetteur ne reçoit de l'argent qu'au moment de l'émission ; ensuite, les échanges se font entre investisseurs. Le fonctionnement de ces marchés est l'objet du chapitre C2.

Retiens enfin le principe qui organise toute la finance : à gain moyen attendu égal, un investisseur préfère le placement le moins risqué. Un placement plus risqué ne trouve donc preneur que s'il promet, en moyenne, un gain plus élevé. Ce n'est jamais une garantie : un placement risqué peut perdre beaucoup, et pendant plusieurs années.

:::methode titre="Décrire un instrument financier en trois questions"
1. **Droits** : que peut exiger le détenteur, et auprès de qui ? Vote-t-il ? À quel rang est-il payé si l'émetteur fait faillite ?
2. **Flux** : quels montants reçoit-il, à quelles dates, et ces montants sont-ils fixés par un contrat ou incertains ?
3. **Risques** : qu'est-ce qui peut faire baisser la valeur du titre ou empêcher le paiement des flux ?
:::

## L'action : un titre de propriété {#S2}

:::definition id=def-action titre="Action"
Une **action** (share, stock) est une part du capital d'une société. Son détenteur, l'**actionnaire** (shareholder), est copropriétaire de la société. S'il détient $a$ actions sur les $Q$ actions qui composent le capital, il en possède la fraction $\dfrac{a}{Q}$ : ses droits financiers, et en principe ses droits de vote, sont proportionnels à cette fraction.
:::

**Droits.** Une action ordinaire donne trois sortes de droits.

- Des droits financiers : recevoir les dividendes (dividends) que l'assemblée générale décide de verser ; recevoir sa part de ce qui reste si la société est liquidée, une fois toutes ses dettes payées ; souscrire en priorité aux actions nouvelles lors d'une augmentation de capital (droit préférentiel de souscription, preemptive right), ce qui lui permet de conserver sa fraction du capital.
- Des droits politiques : voter à l'assemblée générale des actionnaires (general meeting), qui approuve les comptes, nomme les administrateurs et décide du dividende. En principe, une action donne une voix. Il existe des exceptions, comme les actions de préférence sans droit de vote, ou le droit de vote double que le droit français attache, sous conditions, aux actions détenues au nominatif depuis au moins deux ans.
- Un droit d'information : consulter les comptes annuels et les documents soumis à l'assemblée.

**Flux.** L'actionnaire reçoit deux sortes de flux. D'une part, les dividendes : leur montant n'est fixé par aucun contrat ; il est décidé chaque année et peut augmenter, baisser ou disparaître. D'autre part, le prix de revente : une action n'a pas d'échéance, la société ne la rembourse jamais. Pour récupérer son argent, l'actionnaire la revend sur le marché secondaire au cours du moment, avec une plus-value (gain) ou une moins-value (perte) par rapport à son prix d'achat.

:::definition id=def-capitalisation titre="Capitalisation boursière"
La **capitalisation boursière** (market capitalization) d'une société cotée est la valeur de marché de l'ensemble de ses actions :
$$K = Q \times P,$$
où $Q$ est le nombre d'actions qui composent le capital et $P$ le cours de bourse, c'est-à-dire le dernier prix auquel une action s'est échangée. $K$ s'exprime dans la devise de cotation, souvent en milliards d'euros pour une grande société.
:::

:::definition id=def-rendement-dividende titre="Dividende par action et rendement du dividende"
Si la société verse un dividende total $D$ et compte $Q$ actions, le **dividende par action** (dividend per share) vaut $\text{DPA} = \dfrac{D}{Q}$. Le **rendement du dividende** (dividend yield) rapporte ce dividende au cours $P$ :
$$y_d = \dfrac{\text{DPA}}{P}.$$
C'est un nombre sans unité, que l'on exprime en pourcentage. Précise toujours quel dividende tu utilises : en général, le dernier dividende annuel versé.
:::

Le rendement du dividende ne dit pas tout ce que gagne l'actionnaire : il ignore la variation du cours. Le rendement total, qui combine les deux, est l'objet du chapitre C3.

:::exemple titre="Capitalisation et rendement du dividende"
Exemple fictif. La société Alpha compte 250 millions d'actions, cotées 48 EUR chacune, et verse cette année un dividende total de 450 millions d'euros. Calcule sa capitalisation boursière en milliards d'euros, son dividende par action et son rendement du dividende en %.

--- solution ---

1. Capitalisation : $K = Q \times P = 250 \times 10^6 \times 48 = 12\,000 \times 10^6$ euros, soit $12$ milliards d'euros.
2. Dividende par action : $\text{DPA} = \dfrac{D}{Q} = \dfrac{450 \times 10^6}{250 \times 10^6} = 1{,}80$ EUR.
3. Rendement du dividende : $y_d = \dfrac{1{,}80}{48} = 0{,}0375$, soit $3{,}75\,\%$.

Contrôle : on obtient le même résultat en divisant le dividende total par la capitalisation, $\dfrac{450}{12\,000} = 0{,}0375$. Ce n'est pas un hasard : $\dfrac{D}{K} = \dfrac{\text{DPA} \times Q}{P \times Q} = \dfrac{\text{DPA}}{P}$, car on simplifie par $Q$.
:::

**Risques.** L'actionnaire est payé en dernier. En cas de faillite, tous les créanciers (salariés, administrations fiscales et sociales, banques, fournisseurs, obligataires) passent avant lui, et il ne reçoit que ce qui reste, souvent rien : on dit qu'il est le créancier résiduel (residual claimant). Le mot « créancier » est ici trompeur : l'actionnaire n'a rien prêté et personne ne lui doit de somme fixée ; il a seulement droit à ce qui reste une fois tous les vrais créanciers payés. En contrepartie, tout le bénéfice qui reste après le paiement des créanciers lui revient, que la société le distribue ou le réinvestisse : son gain n'est pas plafonné.

Dans une société anonyme, l'actionnaire bénéficie de la **responsabilité limitée** (limited liability) : les créanciers de la société ne peuvent rien lui réclamer au-delà de son apport. Sa perte maximale est donc le montant qu'il a investi, soit une variation de $-100\,\%$. Enfin, le cours d'une action varie chaque jour au gré des nouvelles sur la société et sur l'économie ; la section *Les ETF : répliquer un indice* montre des variations réelles d'un panier pourtant très diversifié.

:::attention
Le dividende n'est pas un gain qui s'ajoute gratuitement à la valeur de l'action. Le jour du détachement du dividende (ex-dividend date), le cours baisse, toutes choses égales par ailleurs, d'environ le montant du dividende, car cet argent sort de la société pour aller sur le compte des actionnaires. Méfie-toi aussi d'un rendement du dividende très élevé : il vient souvent d'un cours qui a chuté parce que le marché doute que le dividende sera maintenu.
:::

:::point id=P1 type=nombre reponse="4" unite="%"
Exemple fictif : une action cote 35 EUR et son dernier dividende annuel est de 1,40 EUR par action. Quel est son rendement du dividende, en % ?
:::

## L'obligation : un titre de créance {#S3}

Une entreprise peut aussi se financer en empruntant. Au lieu d'emprunter à une seule banque, elle découpe son emprunt en milliers de titres identiques, les obligations, vendus à de nombreux investisseurs. Les États font de même : l'État français emprunte en émettant des obligations appelées OAT (obligations assimilables du Trésor).

:::definition id=def-obligation titre="Obligation à taux fixe"
Une **obligation** (bond) est un titre de créance : son détenteur, l'**obligataire** (bondholder), a prêté de l'argent à l'émetteur. Une obligation classique à taux fixe est décrite par trois caractéristiques fixées à l'émission :

- sa **valeur nominale** $N$ (face value), le montant sur lequel sont calculés les intérêts et qui est remboursé à la fin ;
- son **taux nominal** $c$ (coupon rate), aussi appelé taux de coupon, écrit sous forme décimale dans les calculs ($4\,\%$ donne $c = 0{,}04$) ;
- son **échéance** (maturity), la date du remboursement.

À chaque date anniversaire jusqu'à l'échéance, l'émetteur verse le **coupon** $C = c \times N$ ; à l'échéance, il verse le dernier coupon et rembourse $N$ en une fois (remboursement in fine, bullet).
:::

Dans ce chapitre, le coupon est versé une fois par an, comme pour la plupart des obligations émises en euros. Une obligation de nominal $N$, de taux nominal $c$ et d'échéance $T$ ans produit donc le flux $C$ chacune des $T - 1$ premières années, puis $C + N$ la dernière année.

:::exemple titre="L'échéancier d'une obligation"
Exemple fictif. Une entreprise émet une obligation de valeur nominale 1 000 EUR, de taux nominal 4 % et d'échéance 5 ans, avec un coupon par an. Écris les flux reçus chaque année par un investisseur qui la conserve jusqu'à l'échéance, puis leur somme.

--- solution ---

Le coupon annuel vaut $C = c \times N = 0{,}04 \times 1\,000 = 40$ EUR.

| Année | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Flux (EUR) | 40 | 40 | 40 | 40 | 1 040 |

La dernière année, l'investisseur reçoit le coupon et le remboursement : $40 + 1\,000 = 1\,040$ EUR. La somme des flux vaut $4 \times 40 + 1\,040 = 1\,200$ EUR.

Cette somme n'est pas la valeur de l'obligation : un euro reçu dans cinq ans vaut moins qu'un euro reçu aujourd'hui, car l'euro d'aujourd'hui peut être placé entre-temps. Comparer des flux reçus à des dates différentes demande l'actualisation, que tu étudieras plus loin dans le cursus.
:::

Après l'émission, l'obligation s'échange sur le marché secondaire. Son prix est coté en pourcentage de la valeur nominale : par exemple, un cours de 97 signifie 97 % du nominal, soit 970 EUR pour un nominal de 1 000 EUR. Une obligation qui cote 100 est dite au pair ; au-dessus de 100, elle cote au-dessus du pair ; en dessous, sous le pair. Le prix coté n'inclut pas la part du prochain coupon acquise depuis le dernier paiement, le coupon couru (accrued interest), que l'acheteur paie en plus ; tu l'étudieras plus tard dans le cursus.

:::definition id=def-rendement-courant titre="Rendement courant"
Le **rendement courant** (current yield) d'une obligation rapporte son coupon annuel à son prix :
$$y_c = \dfrac{C}{P},$$
où $C$ est le coupon annuel et $P$ le prix de l'obligation, exprimés dans la même unité : deux montants en euros, ou deux pourcentages du nominal.
:::

Le rendement courant est une mesure partielle : il ignore l'écart entre le prix payé et le nominal remboursé. Par exemple, une obligation achetée 950 EUR et remboursée 1 000 EUR rapporte aussi 50 EUR à l'échéance. La mesure complète, le taux de rendement actuariel (yield to maturity), demande l'actualisation ; elle viendra plus tard dans le cursus.

:::attention
Ne confonds pas le taux nominal et le rendement. Le taux nominal est fixé une fois pour toutes à l'émission et sert seulement à calculer le coupon. Le rendement obtenu par un acheteur dépend du prix qu'il paie : à coupon égal, plus le prix est bas, plus le rendement est élevé.
:::

:::point id=P2 type=nombre reponse="4.81" tolerance="0.005" unite="%"
Exemple fictif : une obligation de nominal 1 000 EUR et de taux nominal 5 % cote 104 (en % du nominal). Quel est son rendement courant, en %, arrondi au centième ?
:::

Le programme suivant reprend l'obligation de l'échéancier. L'expression `[coupon] * (annees - 1)` construit une liste qui contient quatre fois le coupon ; l'opérateur `+` lui ajoute une liste d'un seul élément, le dernier flux. La fonction `sum` additionne les éléments d'une liste. Recopie-le et change le taux ou l'échéance pour voir l'effet.

:::python
```python
# Obligation fictive : nominal 1 000 EUR, taux nominal 4 %, échéance 5 ans
nominal = 1000
taux_nominal = 0.04
annees = 5

coupon = taux_nominal * nominal
flux = [coupon] * (annees - 1) + [coupon + nominal]
print(f"Coupon annuel : {coupon:.2f} EUR")
print(f"Flux des années 1 à {annees} : {flux}")
print(f"Somme des flux : {sum(flux):.2f} EUR")

prix = 0.95 * nominal   # l'obligation cote 95 % du nominal
rendement_courant = coupon / prix
print(f"Rendement courant : {rendement_courant * 100:.2f} %")
```
```sortie
Coupon annuel : 40.00 EUR
Flux des années 1 à 5 : [40.0, 40.0, 40.0, 40.0, 1040.0]
Somme des flux : 1200.00 EUR
Rendement courant : 4.21 %
```
:::

**Pourquoi le prix d'une obligation baisse quand les taux montent.** Le coupon est fixé à l'émission, mais les taux d'intérêt du marché changent tous les jours. Suppose qu'après l'émission de ton obligation à 3 %, les taux montent et que des obligations neuves de même risque rapportent 5 %. Aucun investisseur n'achètera ton obligation au prix d'une obligation neuve, puisqu'il obtient mieux ailleurs : pour trouver un acheteur, son prix doit baisser jusqu'à ce qu'elle rapporte autant que les obligations neuves. C'est le **risque de taux** (interest rate risk) : le prix d'une obligation à taux fixe varie en sens inverse des taux du marché.

:::exemple titre="Le prix d'une obligation quand le taux exigé monte"
Exemple fictif. Une obligation de nominal 100 EUR et de taux nominal 3 % arrive à échéance dans exactement un an : il ne reste qu'un flux, le dernier coupon et le remboursement, soit 103 EUR versés dans un an. Un investisseur exige un rendement $r$ sur un an pour un placement de même risque. Quel prix maximal $P$ accepte-t-il de payer aujourd'hui si $r = 3\,\%$, puis si $r = 5\,\%$ ? Arrondis au centime.

--- solution ---

**Idée.** Payer $P$ aujourd'hui et recevoir $103$ EUR dans un an rapporte exactement $r$ lorsque $P \times (1 + r) = 103$. On résout cette équation du premier degré : $P = \dfrac{103}{1 + r}$. À un prix plus élevé, le rendement serait inférieur à $r$, et l'investisseur refuserait d'acheter.

1. Si $r = 3\,\%$ : $P = \dfrac{103}{1{,}03} = 100$ EUR. Le taux exigé est égal au taux nominal : l'obligation cote au pair.
2. Si $r = 5\,\%$ : $P = \dfrac{103}{1{,}05} \approx 98{,}10$ EUR. Contrôle : $98{,}10 \times 1{,}05 \approx 103$.

Quand le taux exigé passe de $3\,\%$ à $5\,\%$, le prix baisse d'environ $1{,}90$ EUR, soit près de $2\,\%$. Pour une obligation qui a encore de nombreuses années à courir, la baisse serait bien plus forte, car son coupon trop faible serait subi pendant toutes ces années.
:::

**Droits.** L'obligataire est un créancier : l'émetteur est tenu par contrat de payer les coupons et de rembourser le nominal aux dates prévues ; ne pas le faire est un défaut de paiement (default). L'obligataire ne vote pas à l'assemblée générale des actionnaires et ne profite pas d'une hausse des bénéfices : son coupon reste le même. En cas de faillite, il est payé avant les actionnaires.

**Risques.** Une obligation n'est pas un placement sans risque :

- le **risque de crédit**, ou de défaut (credit risk) : l'émetteur peut ne pas payer. Des agences de notation (rating agencies) évaluent ce risque par une note, et un émetteur jugé plus risqué doit offrir un taux plus élevé pour trouver des prêteurs ;
- le **risque de taux** : si les taux montent, le prix baisse, ce qui fait perdre de l'argent à celui qui revend avant l'échéance ;
- le **risque d'inflation** : les flux sont fixés en euros ; si les prix à la consommation montent plus vite que prévu, ces euros achètent moins de biens ;
- le **risque de liquidité** : certaines obligations s'échangent rarement, et les revendre vite peut obliger à accepter un prix bas.

Une variante utile : l'**obligation zéro-coupon** (zero-coupon bond) ne verse aucun coupon. Elle s'achète sous le pair et rembourse le nominal à l'échéance ; c'est l'écart entre le prix payé et le nominal qui rémunère l'investisseur.

## Les indices boursiers : mesurer un marché {#S4}

:::definition id=def-indice titre="Indice boursier"
Un **indice boursier** (stock market index) est un nombre, calculé et publié par un fournisseur d'indices selon des règles publiques, qui résume l'évolution des cours d'un panier d'actions. On lui donne une valeur ronde à sa date de création, par exemple 100 ou 1 000 points ; ensuite, seules ses variations ont un sens. Un indice qui vaut 5 000 points ne « coûte » pas 5 000 euros.
:::

Le CAC 40 suit 40 grandes sociétés cotées à Paris ; le S&P 500 suit de grandes sociétés cotées aux États-Unis ; le MSCI World couvre les grandes et moyennes capitalisations de nombreux pays développés. Un indice sert à mesurer la tendance d'un marché, à juger un gérant (son indice de référence, ou benchmark, est la performance qu'il cherche à battre) et à servir de base à des produits financiers comme les ETF. Pour lire un indice, pose deux questions.

**Que mesure-t-il : les prix seuls, ou aussi les dividendes ?**

- Un **indice de prix** (price index) suit seulement les cours. Quand une société verse un dividende, son cours baisse et l'indice baisse avec lui : l'argent distribué aux actionnaires disparaît de l'indice. Le CAC 40 et le S&P 500 cités chaque jour dans la presse sont des indices de prix.
- Un **indice dividendes réinvestis** (total return index) suppose que chaque dividende est aussitôt réinvesti dans le panier. Il mesure ce qu'aurait gagné un investisseur qui détient le panier et encaisse les dividendes. La plupart des grands indices sont publiés dans les deux versions.

**Comment pondère-t-il les sociétés ?**

- **Pondération par la capitalisation** (market-cap weighting) : chaque société pèse en proportion de sa capitalisation boursière. C'est le cas du CAC 40 et du S&P 500, qui ne retiennent en outre que la part des actions réellement échangeable en bourse, le flottant (free float) : les actions détenues durablement par un fondateur ou par un État ne comptent pas. Le CAC 40 plafonne aussi le poids de chaque société.
- **Pondération par les prix** (price weighting) : l'indice est proportionnel à la somme des cours ; une action chère pèse plus qu'une action bon marché, quelle que soit la taille de la société. Le Dow Jones Industrial Average, indice historique de 30 grandes sociétés américaines, est calculé ainsi.
- **Équipondération** (equal weighting) : toutes les sociétés pèsent autant.

:::methode titre="Variation d'un indice pondéré par la capitalisation"
Pour un indice de $k$ sociétés dont le nombre d'actions ne change pas pendant la période :

1. Calcule la capitalisation de chaque société en début de période, $K_i = Q_i \times P_i$, où $Q_i$ est le nombre d'actions de la société numéro $i$ et $P_i$ son cours en début de période, puis la somme $S = K_1 + K_2 + \dots + K_k$.
2. Calcule le poids de chaque société : $w_i = \dfrac{K_i}{S}$. Les poids sont positifs et leur somme vaut $1$.
3. Calcule la variation de chaque cours sur la période : $r_i = \dfrac{P_i'}{P_i} - 1$, où $P_i'$ est le cours en fin de période.
4. La variation de l'indice est la moyenne des $r_i$ pondérée par les $w_i$ : $r_{\text{indice}} = w_1 r_1 + w_2 r_2 + \dots + w_k r_k$.
:::

**Pourquoi l'étape 4 est juste.** L'idée : l'indice est proportionnel à la capitalisation totale du panier, donc sa variation est celle de la capitalisation totale, que l'on découpe société par société. Note $I$ et $I'$ les niveaux de l'indice au début et à la fin de la période.

1. L'indice est proportionnel à la capitalisation totale : $\dfrac{I'}{I} = \dfrac{Q_1 P_1' + Q_2 P_2' + \dots + Q_k P_k'}{S}$.
2. On écrit chaque cours final à partir du cours initial : $P_i' = P_i (1 + r_i)$, donc $Q_i P_i' = K_i (1 + r_i)$.
3. On remplace : $\dfrac{I'}{I} = \dfrac{K_1 (1 + r_1) + \dots + K_k (1 + r_k)}{S} = w_1 (1 + r_1) + \dots + w_k (1 + r_k)$, puisque $\dfrac{K_i}{S} = w_i$.
4. On développe : $\dfrac{I'}{I} = (w_1 + \dots + w_k) + (w_1 r_1 + \dots + w_k r_k) = 1 + w_1 r_1 + \dots + w_k r_k$, car la somme des poids vaut $1$.
5. Donc $\dfrac{I'}{I} - 1 = w_1 r_1 + \dots + w_k r_k$.

Les poids sont ceux du début de période : une société qui monte plus que les autres pèsera davantage à la période suivante. Quand le nombre d'actions change (augmentation de capital, entrée ou sortie d'une société), le fournisseur de l'indice ajuste un coefficient, appelé diviseur, pour que ce changement ne crée aucun saut artificiel de l'indice.

:::exemple titre="Trois façons de pondérer le même marché"
Exemple fictif. Un marché compte trois sociétés.

| Société | Nombre d'actions | Cours au début | Cours à la fin |
|---|---|---|---|
| A | 100 millions | 50 EUR | 53 EUR |
| B | 300 millions | 10 EUR | 9,80 EUR |
| C | 40 millions | 50 EUR | 55 EUR |

Calcule la variation sur la période, en %, d'un indice pondéré par la capitalisation, d'un indice pondéré par les prix et d'un indice équipondéré. Arrondis au centième.

--- solution ---

Variations des cours : $r_A = \dfrac{53}{50} - 1 = 6\,\%$, $r_B = \dfrac{9{,}80}{10} - 1 = -2\,\%$ et $r_C = \dfrac{55}{50} - 1 = 10\,\%$.

1. Pondération par la capitalisation. Capitalisations de début, en millions d'euros : $K_A = 100 \times 50 = 5\,000$, $K_B = 300 \times 10 = 3\,000$, $K_C = 40 \times 50 = 2\,000$ ; total $S = 10\,000$. Poids : $0{,}5$, $0{,}3$ et $0{,}2$. Variation, avec les $r_i$ écrits en % : $0{,}5 \times 6 + 0{,}3 \times (-2) + 0{,}2 \times 10 = 3 - 0{,}6 + 2 = 4{,}4$, soit $4{,}40\,\%$. Contrôle par la capitalisation totale de fin : $5\,300 + 2\,940 + 2\,200 = 10\,440$, et $\dfrac{10\,440}{10\,000} - 1 = 4{,}40\,\%$.
2. Pondération par les prix. Somme des cours : $50 + 10 + 50 = 110$ au début, $53 + 9{,}80 + 55 = 117{,}80$ à la fin. Variation : $\dfrac{117{,}80}{110} - 1 \approx 7{,}09\,\%$.
3. Équipondération. Moyenne simple des variations : $\dfrac{6 - 2 + 10}{3} \approx 4{,}67\,\%$.

Le même marché donne trois chiffres différents. Dans l'indice pondéré par les prix, B, dont l'action est la moins chère, pèse moins de $10\,\%$ alors que la société représente $30\,\%$ de la valeur du marché. Un indice est une convention : avant d'en citer la variation, vérifie sa méthode.
:::

:::point id=P3 type=nombre reponse="3" unite="%"
Exemple fictif : un indice pondéré par la capitalisation contient deux sociétés. En début d'année, la première représente 70 % de la capitalisation totale et la seconde 30 %. Sur l'année, le cours de la première monte de 6 % et celui de la seconde baisse de 4 %. Quelle est la variation de l'indice sur l'année, en % ?
:::

Le programme suivant refait le calcul de l'exemple de deux façons : par la capitalisation totale, puis par la moyenne pondérée des variations. Les deux résultats coïncident, comme le prévoit le raisonnement en cinq étapes.

:::python
```python
# Indice fictif de trois sociétés A, B et C
# capitalisation = nombre d'actions (en millions) * cours (en EUR), donc en millions d'EUR
cap_debut = 100 * 50 + 300 * 10 + 40 * 50
cap_fin = 100 * 53 + 300 * 9.8 + 40 * 55

indice_debut = 1000
indice_fin = indice_debut * cap_fin / cap_debut
print(f"Capitalisation totale : {cap_debut:.0f} puis {cap_fin:.0f} millions EUR")
print(f"Indice : {indice_debut} puis {indice_fin:.2f} points")
print(f"Variation de l'indice : {(indice_fin / indice_debut - 1) * 100:.2f} %")

# Même résultat avec la moyenne des variations pondérée par les poids de début
moyenne_ponderee = 0.5 * 6 + 0.3 * (-2) + 0.2 * 10
print(f"Moyenne pondérée des variations : {moyenne_ponderee:.2f} %")
```
```sortie
Capitalisation totale : 10000 puis 10440 millions EUR
Indice : 1000 puis 1044.00 points
Variation de l'indice : 4.40 %
Moyenne pondérée des variations : 4.40 %
```
:::

:::finance faits="cac40_fin_2024,cac40_fin_2025,cac40_var_2025_pct,sp500_var_2025_pct,spy_var_2025_pct"
Le CAC 40 a clôturé à 7 380,74 points le 2024-12-31 et à 8 149,50 points le 2025-12-31 : une variation de 10,42 % sur l'année 2025. C'est un indice de prix : ce chiffre ne compte pas les dividendes versés en 2025 par les sociétés de l'indice, et un investisseur qui détenait le panier et a encaissé ces dividendes a gagné davantage.

Même constat aux États-Unis. Du 2024-12-31 au 2025-12-31, le S&P 500, indice de prix calculé en dollars, a progressé de 16,39 %. Sur la même période, le cours ajusté de SPY, un ETF qui réplique le S&P 500, a progressé de 17,72 %. Ce cours ajusté suppose les dividendes réinvestis : l'écart entre les deux chiffres vient surtout des dividendes, que l'indice de prix ignore, diminués des frais de l'ETF.

Deux leçons. Avant de comparer deux performances, vérifie qu'elles mesurent la même chose : prix seuls ou dividendes réinvestis, même devise, mêmes dates. Et ne compare pas directement 10,42 % et 16,39 % : le premier chiffre est calculé en euros, le second en dollars, et le chapitre C3 montre comment la devise modifie le résultat d'un investisseur. Ces chiffres décrivent le passé ; ils ne disent rien des années à venir.
:::

La différence entre deux pourcentages s'exprime en **points de pourcentage**. Si un taux passe de 3 % à 5 %, il gagne 2 points ; en valeur relative, il augmente de $\dfrac{5 - 3}{3} \approx 66{,}67\,\%$. Confondre les deux est une erreur fréquente dans la presse financière.

:::point id=P4 type=nombre reponse="1.33" unite="points"
En 2025, le S&P 500, indice de prix, a progressé de 16,39 %. SPY, un fonds qui le copie, a progressé de 17,72 %, dividendes réinvestis. De combien de points de pourcentage le second dépasse-t-il le premier ?
:::

Les niveaux de clôture du CAC 40 viennent d'un fichier de données gelées, `cac40_fin_annee.csv`, qui contient une ligne par fin d'année. Le programme suivant est un aperçu de ce que tu apprendras au chapitre C4 du module INFO-101 : il lit ce fichier avec le module `csv` de la bibliothèque standard, puis recalcule la variation de 2025. `csv.DictReader`, une variante du lecteur `csv.reader` que présente ce chapitre INFO-101.C4, lit chaque ligne comme un dictionnaire dont les clés sont les noms de colonnes, `lignes[-1]` désigne la dernière ligne et `float` convertit un texte en nombre. Retiens surtout l'idée : chaque chiffre de marché de ce cursus peut être recalculé à partir des données.

:::python
```python
import csv

# Clôtures de fin d'année du CAC 40 (fichier gelé, colonnes date et CAC40)
with open('cac40_fin_annee.csv', encoding='utf-8', newline='') as fichier:
    lignes = list(csv.DictReader(fichier))

avant_derniere = lignes[-2]   # clôture de fin 2024
derniere = lignes[-1]         # clôture de fin 2025
debut = float(avant_derniere['CAC40'])
fin = float(derniere['CAC40'])
print(f"{avant_derniere['date']} : {debut:.2f} points")
print(f"{derniere['date']} : {fin:.2f} points")
print(f"Variation : {(fin / debut - 1) * 100:.2f} %")
```
```sortie
2024-12-31 : 7380.74 points
2025-12-31 : 8149.50 points
Variation : 10.42 %
```
:::

## Les ETF : répliquer un indice {#S5}

:::definition id=def-etf titre="ETF (fonds indiciel coté)"
Un **ETF** (exchange-traded fund), ou **fonds indiciel coté**, est un fonds d'investissement dont les parts s'achètent et se vendent en bourse pendant toute la séance, comme des actions, et dont l'objectif est de reproduire la performance d'un indice, appelé son indice de référence. Un tel ETF ne cherche pas à battre son indice : c'est un produit de gestion passive (passive management), par opposition à la gestion active, où un gérant choisit les titres pour tenter de faire mieux que l'indice.
:::

La très grande majorité des ETF sont indiciels, et ce cursus n'étudie qu'eux. Il existe aussi des ETF à gestion active, dont le gérant choisit les titres : avant d'acheter un ETF, lis dans sa documentation s'il réplique un indice, et lequel.

:::definition id=def-vl titre="Valeur liquidative"
La **valeur liquidative** (VL ; en anglais net asset value, NAV) d'une part d'un fonds est son actif net divisé par le nombre de parts en circulation :
$$\text{VL} = \dfrac{A - L}{n},$$
où $A$ est la valeur de marché de tout ce que détient le fonds (titres et liquidités), $L$ ce qu'il doit (ses dettes, liabilities, par exemple des frais de gestion à payer) et $n$ le nombre de parts. Elle est calculée au moins une fois par jour de bourse.
:::

**Comment un ETF réplique son indice.**

- **Réplication physique** (physical replication) : le fonds achète les actions de l'indice dans les proportions de l'indice, soit toutes (réplication complète), soit un échantillon représentatif quand l'indice compte des milliers de titres (échantillonnage, sampling).
- **Réplication synthétique** (synthetic replication) : le fonds détient un autre panier de titres et conclut avec une banque un contrat d'échange (swap) : la banque lui verse la performance de l'indice et reçoit en échange celle du panier. Le fonds porte alors un **risque de contrepartie** (counterparty risk) : la banque pourrait ne pas payer. La réglementation européenne des fonds limite ce risque, sans le supprimer.

**Pourquoi le cours reste proche de la VL.** Des établissements financiers agréés, les participants autorisés (authorised participants), peuvent remettre au fonds le panier de titres en échange de parts nouvelles, ou rendre des parts en échange des titres. Si le cours de la part dépasse nettement la VL, ils créent des parts et les vendent en bourse, ce qui fait baisser le cours ; s'il passe nettement en dessous, ils achètent des parts en bourse et les échangent contre les titres, ce qui le fait remonter. L'écart relatif $\dfrac{\text{cours} - \text{VL}}{\text{VL}}$ s'appelle une prime quand il est positif et une décote quand il est négatif.

**Les frais.** Un ETF prélève des **frais courants** (ongoing charges, souvent notés TER pour total expense ratio), exprimés en pourcentage de l'actif par an. Ils ne sont pas facturés à part : ils sont prélevés petit à petit sur l'actif du fonds, donc sur la VL. S'y ajoutent, à chaque achat ou vente, les frais de courtage et l'écart entre prix d'achat et prix de vente, étudiés au chapitre C2. On appelle **écart de suivi** (tracking difference) la différence, sur une période, entre la performance de l'ETF et celle de son indice ; pour un ETF bien géré, il est souvent proche de l'opposé de ses frais courants. La dispersion de cet écart au fil du temps s'appelle l'**erreur de suivi** (tracking error) ; elle se mesure avec l'écart-type, défini au chapitre C3.

:::exemple titre="Valeur liquidative et effet des frais"
Exemple fictif. Un ETF détient des actions valant 598 millions d'euros et 4 millions d'euros de liquidités ; il doit 2 millions d'euros de frais de gestion. Il a 8 millions de parts en circulation.

1. Calcule sa valeur liquidative.
2. Sa part cote 75,06 EUR en bourse. Calcule la prime ou la décote, en %.
3. Son indice de référence, dividendes réinvestis, progresse de 8 % sur l'année, et ses frais courants sont de 0,20 % par an. On suppose que l'ETF réplique exactement l'indice et que les frais sont prélevés en une fois, en fin d'année. Que devient un placement de 10 000 EUR ?

--- solution ---

1. Actif net : $598 + 4 - 2 = 600$ millions d'euros. $\text{VL} = \dfrac{600}{8} = 75$ EUR par part.
2. Écart relatif : $\dfrac{75{,}06 - 75}{75} = \dfrac{0{,}06}{75} = 0{,}0008$, soit une prime de $0{,}08\,\%$ : le cours est très proche de la VL, comme le mécanisme de création et de rachat le prévoit.
3. Avant frais, le placement vaut $10\,000 \times 1{,}08 = 10\,800$ EUR. Les frais prélèvent $0{,}20\,\%$ de cette valeur : $10\,800 \times (1 - 0{,}002) = 10\,800 \times 0{,}998 = 10\,778{,}40$ EUR. Le rendement de l'ETF vaut donc $\dfrac{10\,778{,}40}{10\,000} - 1 = 7{,}784\,\%$, un peu moins que $8 - 0{,}20 = 7{,}80\,\%$, car les frais portent aussi sur le gain de l'année. Les frais ont coûté $21{,}60$ EUR.

Sur un an, l'effet des frais paraît faible. Il se compose pourtant d'année en année : à performance de l'indice identique, des frais de $1\,\%$ par an au lieu de $0{,}20\,\%$ laissent au bout de trente ans un capital inférieur d'environ $21\,\%$, car $\left(\dfrac{0{,}99}{0{,}998}\right)^{30} \approx 0{,}79$. Le chapitre C3 justifie ce calcul.
:::

:::point id=P5 type=nombre reponse="49.94" tolerance="0.005"
Exemple fictif : un ETF détient des titres et des liquidités valant au total 450 millions d'euros ; il doit 0,5 million d'euros de frais. Il a 9 millions de parts en circulation. Quelle est sa valeur liquidative, en euros, arrondie au centime ?
:::

**Les risques d'un ETF.** Un ETF diversifie le risque propre à chaque société : la faillite d'une entreprise de l'indice ne lui coûte que le poids de cette entreprise. Il ne supprime pas le risque de marché : si tout l'indice baisse, l'ETF baisse autant. S'y ajoutent le risque de suivi (l'ETF peut s'écarter de son indice), le risque de contrepartie s'il est synthétique, le risque de liquidité pour les ETF peu échangés et, pour un investisseur en euros, le **risque de change** (currency risk) quand les actions de l'indice sont cotées dans une autre devise.

:::finance faits="spy_cours_2015_12_31,spy_cours_2025_12_31,spy_cagr_2015_2025_pct,spy_2025_min_pct,spy_2025_max_pct,spy_var_2025_pct,spy_var_2025_eur_pct,eurusd_fin_2024,eurusd_fin_2025"
SPY est un ETF coté aux États-Unis qui réplique le S&P 500. Son cours ajusté, qui suppose les dividendes réinvestis, valait 172,32 USD le 2015-12-31 et 680,06 USD le 2025-12-31 : en dix ans, la valeur a été multipliée par près de quatre, ce qui correspond à un taux annuel moyen de 14,72 % (le chapitre C3 explique ce calcul).

Diversifier sur des centaines de sociétés ne protège pas du risque de marché. En 2025, le plus faible rendement journalier de SPY a été de -5,85 %, le 2025-04-04, et le plus fort de +10,50 %, le 2025-04-09 : deux variations de grande ampleur à quelques jours d'intervalle.

Pour un investisseur en euros, le dollar ajoute un risque. Du 2024-12-31 au 2025-12-31, le cours ajusté de SPY a progressé de 17,72 % en dollars, mais de 4,28 % seulement une fois converti en euros. La raison : le cours EUR/USD, c'est-à-dire le nombre de dollars pour un euro, est passé de 1,0406 le 2024-12-31 à 1,1747 le 2025-12-31 ; chaque dollar valait donc moins d'euros à la fin de l'année. Le chapitre C3 montre comment combiner le rendement en dollars et la variation de la devise. Ces chiffres décrivent le passé et ne prédisent rien.
:::

## Synthèse et sources {#S6}

:::resume
| | Action | Obligation à taux fixe | Part d'ETF |
|---|---|---|---|
| Nature | titre de propriété | titre de créance | part d'un fonds qui réplique un indice |
| Droits | dividende décidé par l'assemblée, vote, part de ce qui reste en cas de liquidation | coupons et remboursement fixés par contrat, payés avant les actionnaires | part de l'actif net du fonds |
| Flux | dividendes incertains, prix de revente | coupon $C = c \times N$ chaque année, puis $N$ à l'échéance | performance de l'indice diminuée des frais, prix de revente |
| Échéance | aucune | fixée à l'émission | aucune |
| Risques principaux | perte jusqu'à toute la mise, volatilité du cours, dividende non garanti | défaut, taux, inflation, liquidité | marché, suivi, contrepartie si synthétique, change |

- Capitalisation boursière : $K = Q \times P$. Rendement du dividende : $\dfrac{\text{DPA}}{P}$. Rendement courant d'une obligation : $\dfrac{C}{P}$.
- Le prix d'une obligation à taux fixe varie en sens inverse des taux du marché.
- Un indice de prix ignore les dividendes ; un indice dividendes réinvestis les compte.
- La variation d'un indice pondéré par la capitalisation est la moyenne des variations des cours, pondérée par les capitalisations de début de période.
- $\text{VL} = \dfrac{A - L}{n}$ ; les frais courants d'un ETF sont prélevés sur l'actif du fonds, donc sur sa performance.
:::

:::references
- [openstax-finance] couvre : les caractéristiques des actions et des obligations, leurs flux et une première approche de leur valorisation, ainsi que la performance historique des marchés américains ; en anglais, à lire après ce chapitre.
- [bkm-investments] couvre : les classes d'actifs et les instruments financiers (marché monétaire, obligations, actions), les indices boursiers et leurs modes de pondération, et les fonds d'investissement, dont les ETF ; en anglais, à un niveau plus avancé que ce chapitre.
- [cfa-programme] couvre : au niveau I, les rubriques Equity et Fixed Income, qui traitent de l'organisation des marchés, des indices de marché et des caractéristiques des actions et des titres à revenu fixe ; c'est la référence professionnelle du vocabulaire de ce chapitre, en anglais.
- [vernimmen] couvre : en français, les actions et les obligations du point de vue de l'entreprise qui les émet, et le vocabulaire des marchés financiers utilisé dans ce chapitre.
:::

## Quatre fiches sur un bureau {#S1}

:::mission ref=K01 kp=PORT-201.C5:alpha retour=S6 titre="Laquelle est assez payée ?"
Une caisse de retraite détient déjà deux cents titres. Deux fiches t'attendent sur ton bureau. La directrice ne demande pas laquelle rapporte le plus. Elle demande laquelle paie **assez** pour le risque qu'elle apporte. Tranche au jugé.
--- apres ---
Silcane promet quatre points de plus que Fontelle, et c'est elle qui paie mal. Ce verdict vaut ce que valent le modèle et les prévisions : avec un bêta de $1{,}4$ au lieu de $1{,}6$, Silcane passait du bon côté.
:::

:::predire ref=K02 kp=PORT-201.C5:beta titre="On ajoute un titre nerveux"
Fontelle s'agite bien plus que le marché : $25$ % contre $15$ %. On en glisse un dixième dans un fonds qui copie le marché. Tu sais déjà calculer la suite, mais parie d'abord.
--- apres ---
Un titre plus agité que le fonds, et le fonds se calme. Donc la volatilité d'un titre ne dit pas ce qu'il **apporte** à un portefeuille. Alors, quel nombre le dit ?
:::

:::manipuler modele=vecteurs ax=12 ay=0 ay_min=0 ay_max=20 ay_pas=1 x_min=0 x_max=22 y_min=0 y_max=22 nom_a=action ref=K03 kp=PORT-201.C5:beta titre="L'ombre et la hauteur"
Cette flèche est une action. Sa longueur : sa volatilité totale. Son **ombre** sur l'axe horizontal : la part qui suit le marché. Sa hauteur : sa part propre. L'ombre reste à $12$. Monte la hauteur jusqu'à une longueur de $20$.
--- apres ---
Parmi deux cents titres, les hauteurs se compensent : chacune part de son côté. Les ombres, elles, s'additionnent. Ce qu'une action apporte à un gros portefeuille, c'est donc son **ombre** : corrélation × volatilité, ici $0{,}6 \times 20 = 12$.
:::

:::carte ref=K04 kp=PORT-201.C5:beta lire=def-beta titre="L'ombre, comparée au marché"
Douze points, est-ce beaucoup ? Tout dépend de l'agitation du marché. On divise donc l'ombre par $\sigma_m$, la volatilité du marché. C'est le **bêta** (*beta*) :
$$\beta = \frac{\rho\,\sigma}{\sigma_m}$$
$\sigma$ est la volatilité de l'action, $\rho$ sa corrélation avec le marché.
--- apres ---
Bêta $1$ : le titre charge autant que le marché. Bêta $2$ : deux fois plus. Et le bêta d'un mélange est la moyenne des bêtas, selon les poids : les ombres s'additionnent.
:::

:::carte ref=K05 kp=PORT-201.C5:beta titre="À toi : quatre fiches, un classement"
Voici les quatre sociétés du bureau. Tu vas les revoir jusqu'à la fin. L'ordre des volatilités est un piège.
--- apres ---
Par volatilité, Ombrel arrivait deuxième. Par bêta, elle est dernière, et même négative : quand le marché tombe, elle a plutôt tendance à monter.
:::

:::estompe ref=K06 kp=PORT-201.C5:beta montrer=1 titre="Un nombre que tu connaissais déjà"
Tu as déjà croisé un $\beta$ : la sensibilité d'un titre au marché. Est-ce le même que cette ombre divisée ? On le vérifie sur Toile.
--- etape but="Développer la covariance" ---
$\mathrm{Cov}(a + \beta R_m + e,\, R_m) = 0 + \beta\,\sigma_m^2 + \mathrm{Cov}(e, R_m)$. Un nombre fixe ne varie avec rien, et $\mathrm{Cov}(R_m, R_m)$ est la variance du marché.
--- etape but="Se débarrasser du dernier terme" ---
$\mathrm{Cov}(e, R_m) = 0$ : la part propre est, par définition, sans lien avec le marché.
--- etape but="Isoler le bêta" ---
$\beta = \dfrac{0{,}018}{0{,}15^2} = 0{,}8$, comme $\dfrac{0{,}5 \times 24}{15}$. Les deux bêtas n'en font qu'un.
:::

:::piege ref=K07 kp=PORT-201.C5:beta confiance=oui titre="Le marché déçoit de dix points"
La directrice veut savoir ce que Toile va faire. Tu connais son bêta. Tu connais aussi l'autre moitié de l'histoire.
--- apres ---
Un bêta parle d'une **moyenne**. Sur cent sociétés comme Toile, la moyenne serait proche de huit points de moins. Sur une seule, sa part propre peut tout recouvrir.
:::

## Le prix du risque {#S2}

:::predire ref=K08 kp=PORT-201.C5:requis titre="Fabrique le jumeau de Toile"
Combien Toile doit-elle rapporter pour mériter sa place ? Difficile à dire de tête. Mais tu peux fabriquer son **jumeau** : un placement tout simple, qui porte exactement le même risque de marché.
--- apres ---
Si Toile promet moins de $7$ %, son jumeau fait mieux avec le même bêta. Il fixe donc la barre. Toile s'agite pourtant deux fois plus que lui. Faut-il payer cette différence ? Garde l'objection : elle revient bientôt.
:::

:::carte ref=K09 kp=PORT-201.C5:requis lire=def-requis figure=droite-titres titre="Un jumeau pour chaque bêta"
Tous les jumeaux sont sur une même droite. Le **MEDAF**, modèle d'évaluation des actifs financiers (*CAPM*), exige que chaque titre y soit aussi :
$$E(R) = r_f + \beta\,(E(R_m) - r_f)$$
$r_f$ est le taux sans risque. $E(R_m) - r_f$ est la **prime de marché** (*market premium*).
--- apres ---
On part du taux sans risque, puis on paie la prime autant de fois que l'indique le bêta. Rien d'autre n'entre dans la formule : ni la volatilité totale, ni la réputation.
:::

:::manipuler modele=fonction famille=affine m=5 p=3 x=0 x_min=-0.5 x_max=2 x_pas=0.1 niveau=10.5 sans=racines nom_x="bêta" nom_y="rendement requis en %" masquer=antecedent ref=K10 kp=PORT-201.C5:requis titre="Jusqu'où peut-elle s'agiter ?"
La ligne horizontale est une promesse : $10{,}5$ % par an. Fais avancer le bêta et regarde monter ce que l'on exige. Où la promesse cesse-t-elle de suffire ?
--- apres ---
À gauche de ce point, la promesse dépasse le requis. À droite, elle ne suffit plus. Une même promesse est généreuse ou chiche selon le bêta de celui qui la fait.
:::

:::exemple ref=K11 kp=PORT-201.C5:requis pourquoi_apres=2 titre="Silcane passe à la barre"
Exemple fictif. Bêta $1{,}6$, promesse $10{,}5$ %. Taux sans risque $3$ %, marché attendu à $8$ %.
--- etape but="La prime : ce que le marché ajoute au sans-risque" ---
$8 - 3 = 5$ points.
--- etape but="Le supplément de Silcane" ---
$1{,}6 \times 5 = 8$ points.
--- etape but="Le rendement requis" ---
$3 + 8 = 11$ %.
--- etape but="La comparaison" ---
$10{,}5 - 11 = -0{,}5$ point. Silcane promet beaucoup, et pas assez.
:::

:::estompe ref=K12 kp=PORT-201.C5:requis montrer=1 titre="Les taux montent d'un point"
Une banque centrale relève ses taux. Le réflexe : « tout devient plus exigeant ». Regarde ce qui arrive à Silcane.
--- etape but="La nouvelle prime de marché" ---
$8 - 4 = 4$ points, au lieu de $5$.
--- etape but="Le requis de Silcane" ---
$4 + 1{,}6 \times 4 = 10{,}4$ % : il **baisse**. Son jumeau est fait d'argent emprunté, et l'emprunt coûte plus cher.
--- etape but="La promesse, face au nouveau requis" ---
$10{,}5 - 10{,}4 = 0{,}1$ point.
--- etape but="Fontelle, de l'autre côté du marché" ---
$4 + 0{,}5 \times 4 = 6$ %, contre $5{,}5$ avant. Son jumeau prête la moitié de son argent : il en profite.
:::

:::piege ref=K13 kp=PORT-201.C5:requis confiance=oui titre="La mine d'or qui a le droit de décevoir"
Ombrel s'agite deux fois plus que le marché, et elle va plutôt en sens inverse. Suis la formule jusqu'au bout, même si le résultat te gêne.
--- apres ---
Une assurance coûte de l'argent en moyenne, et on la paie quand même. Ombrel soutient le portefeuille quand le reste tombe : on accepte qu'elle rapporte moins qu'un placement sans risque.
:::

:::pont ref=K14 kp=PORT-201.C5:requis domaine=pro titre="Douze salles de cinéma"
Change de fauteuil : te voilà à la direction de Toile, avec un projet et l'argent des actionnaires. Le même nombre sert maintenant à dire oui ou non.
--- apres ---
Les entreprises appellent ce rendement requis le **coût des capitaux propres** (*cost of equity*). Un projet peut gagner de l'argent et rester une mauvaise idée : il en gagne moins que son jumeau.
:::

:::recap refs=P1,P2 kp=PORT-201.C5:requis titre="Sans regarder"
:::

## Pourquoi seul le bêta est payé {#S3}

:::predire ref=K15 kp=PORT-201.C5:preuve titre="Deux acheteurs, une seule action"
Retour à l'objection. Une action très agitée devrait rapporter plus, non ? Regarde qui vient l'acheter.
--- apres ---
Dans une vente, celui qui accepte le prix le plus haut fixe le cours. Ici, c'est celui qui a déjà deux cents titres. L'autre porte tout le risque, au même prix. Reste à trouver ce prix exact.
:::

:::estompe ref=K16 kp=PORT-201.C5:preuve montrer=1 titre="Une petite dose de Silcane"
Imagine un cours où Silcane promet $12$ %. Tu détiens le marché, et tu en ajoutes une dose minuscule, à crédit. Cela vaut-il le coup ?
--- etape but="Ce que la dose ajoute au risque" ---
Seulement son ombre : $1$ % de $24$, soit $0{,}24$ point. À une dose si petite, la part propre se noie.
--- etape but="Ce que la dose rapporte" ---
$0{,}01 \times (12 - 3) = 0{,}09$ point.
--- etape but="Le prix payé pour chaque point de risque" ---
$0{,}09 / 0{,}24 = 0{,}375$, mieux que le marché ($5 / 15 \approx 0{,}333$). On achète, donc le cours monte et la promesse fond.
--- etape but="Le moment où plus personne n'achète" ---
$(R - 3) / 24 = 5 / 15$, donc $R = 3 + 8 = 11$ %. C'est le requis trouvé avec le jumeau.
:::

:::carte ref=K17 kp=PORT-201.C5:preuve lire=prop-medaf titre="Le raisonnement en cinq phrases"
Ce que tu viens de faire vaut pour chaque titre $i$ :
$$E(R_i) - r_f = \beta_i\,(E(R_m) - r_f)$$
À trois conditions : mêmes prévisions pour tous, un seul taux pour prêter et emprunter, ni frais ni impôts. Voici l'esquisse de la preuve, mélangée.
--- apres ---
Tout repose sur la première phrase. Si les investisseurs ne font pas le même calcul, le panier commun disparaît, et la formule avec lui.
:::

:::piege ref=K18 kp=PORT-201.C5:preuve titre="Tout son argent chez son employeur"
Elle connaît bien Silcane, elle y travaille, elle y a mis toutes ses économies. Elle porte donc plus de risque que la caisse de retraite. Est-elle mieux payée ?
--- apres ---
Un risque que l'on peut effacer gratuitement ne rapporte rien. Et si Silcane va mal, elle peut perdre son salaire et son épargne la même semaine.
:::

:::classer ref=K19 kp=PORT-201.C5:preuve titre="Supposé, déduit, observé"
Un recruteur adore demander : « et vous y croyez, à ce modèle ? » Réponds en triant : ce que l'on suppose, ce que l'on en déduit, ce que l'on observe vraiment.
--- apres ---
Une réponse honnête : le modèle donne le bon **réflexe**, seul le risque commun se paie. Ses chiffres exacts tiennent mal : la droite observée est plus plate que prévu.
:::

:::recap refs=P3,K04 kp=PORT-201.C5:preuve titre="Sans regarder"
:::

## Juger un gérant {#S4}

:::predire ref=K20 kp=PORT-201.C5:alpha titre="Il a battu le marché. Et alors ?"
Un gérant entre avec un grand sourire et un beau chiffre : un point de mieux que le marché. Tu as déjà de quoi lui répondre.
--- apres ---
Son jumeau, un peu de marché acheté à crédit, faisait $10$ % sans gérant. Battre le marché en prenant plus de risque ne prouve pas grand-chose. Il faut comparer chacun à **son** jumeau.
:::

:::carte ref=K21 kp=PORT-201.C5:alpha lire=def-alpha titre="Ce qui reste au gérant"
Reprends la formule avec les rendements **réels** de l'année. Ce qui dépasse est l'**alpha** (*Jensen's alpha*), et des gérants sont payés dessus :
$$\alpha = R - (r_f + \beta\,(R_m - r_f))$$
$R$ est le rendement du fonds, $R_m$ celui du marché.
--- apres ---
Un alpha positif : mieux que le jumeau. Un alpha négatif : on aurait gagné plus sans payer personne.
:::

:::estompe ref=K22 kp=PORT-201.C5:alpha montrer=1 titre="Une bonne année, à −3,5 %"
Le marché plonge, le fonds aussi. Le client est furieux. A-t-il raison ?
--- etape but="Le marché, compté depuis le sans-risque" ---
$-12 - 2 = -14$ points.
--- etape but="Ce que faisait le jumeau" ---
$2 + 0{,}5 \times (-14) = -5$ %.
--- etape but="Le fonds, comparé à son jumeau" ---
$-3{,}5 - (-5) = 1{,}5$ point d'alpha. Il a perdu, et il a bien travaillé, ou bien il a eu de la chance.
:::

:::piege ref=K23 kp=PORT-201.C5:alpha confiance=oui titre="Une vraie mauvaise année"
Le chiffre de l'indice est réel, le fonds est inventé. Il a perdu plus que l'indice. Son gérant ose pourtant parler d'une bonne année.
--- apres ---
La prime de marché attendue était positive, celle de 2022 a été très négative. Une moyenne espérée n'est pas une promesse. Et l'alpha se calcule avec ce qui est arrivé, pas avec ce que l'on espérait.
:::

:::pont ref=K24 kp=PORT-201.C5:alpha domaine=pro titre="Quel lycée fait progresser ?"
Un lycée qui choisit ses élèves affiche de beaux résultats. En France, le ministère publie donc aussi une « valeur ajoutée » : les reçus, comparés à ce que l'on attendait de ces élèves-là. Tu connais ce calcul.
--- apres ---
Hôpitaux, commerciaux, entraîneurs : on juge mieux quelqu'un en demandant ce que le même point de départ aurait donné sans lui. L'alpha est cette question, posée à un gérant.
:::

:::recap refs=P4,K09 kp=PORT-201.C5:alpha titre="Sans regarder"
:::

## Un bêta se mesure {#S5}

:::predire ref=K25 kp=PORT-201.C5:regression figure=nuage titre="Laquelle passe le mieux ?"
Jusqu'ici, on te donnait le bêta. Dans la vie, on te donne des mois. Chaque point est un mois, et le bêta est la pente de la droite qui les suit au plus près. Encore faut-il choisir la droite.
--- apres ---
Trois droites très différentes, trois fois zéro. Un écart vers le haut efface un écart vers le bas. Il faut les empêcher de se compenser : on les met au **carré**.
:::

:::manipuler modele=fonction famille=trinome a=40 b=-120 c=100 x=0 x_min=0 x_max=3 x_pas=0.1 sans=racines,delta masquer=sommet nom_x="pente essayée" nom_y="somme des carrés" ref=K26 kp=PORT-201.C5:regression titre="Descends au fond de la vallée"
Mêmes cinq mois, mais les écarts sont maintenant au carré. Chaque pente essayée donne une somme. Fais glisser la pente jusqu'à la somme la plus basse.
--- apres ---
C'est la droite des **moindres carrés**. Une parabole n'a qu'un creux : il y a une seule meilleure pente. Et tu peux la trouver sans curseur, avec deux additions.
:::

:::carte ref=K27 kp=PORT-201.C5:regression lire=def-regression titre="La pente, en deux additions"
$$\hat\beta = \frac{\sum (x - \bar x)(y - \bar y)}{\sum (x - \bar x)^2}$$
$x$ est l'excédent du marché, $y$ celui de l'action ; une barre désigne la moyenne. En haut, les produits des écarts. En bas, les carrés du marché. C'est la covariance divisée par la variance : le bêta du début.
--- apres ---
Le chapeau de $\hat\beta$ veut dire « estimé ». Le mois à zéro ne pèse rien, les mois extrêmes pèsent lourd : une seule journée noire peut déplacer un bêta.
:::

:::piege ref=K28 kp=PORT-201.C5:regression titre="Deux colonnes échangées"
L'erreur la plus courante au tableur. Rien ne clignote, aucun message : juste un nombre faux, et crédible.
--- apres ---
Échanger les colonnes, c'est poser une autre question : combien le marché bouge-t-il quand l'action bouge ? Les deux pentes ne sont l'inverse l'une de l'autre que si tous les points sont alignés.
:::

:::fichier nom=beta-60-mois.csv corrige=beta-60-mois-corrige.xlsx ref=K29 kp=PORT-201.C5:regression titre="Soixante mois, trois formules"
Sur ordinateur, vingt minutes. Ajoute deux colonnes d'excédents, puis demande la droite.

1. `PENTE` : l'action d'abord, le marché ensuite.
2. `ORDONNEE.ORIGINE` : mêmes colonnes, même ordre.
3. `DROITEREG`, dans `INDEX`, pour savoir à combien près.
--- apres ---
Ces mois ont été fabriqués avec un bêta de $1{,}25$ et un alpha de $0{,}10$. Le tableur retrouve presque le bêta, et double l'alpha. Pourquoi l'un et pas l'autre ?
:::

:::predire ref=K30 kp=PORT-201.C5:incertitude titre="« Elle amplifie le marché »"
Ton collègue a tracé sa droite et rédige déjà sa conclusion. Le tableur a pourtant écrit un second nombre, juste à côté du premier.
--- apres ---
Un autre lot de soixante mois aurait donné un autre bêta. L'erreur type dit de combien il changerait, en gros. Reste à savoir jusqu'où s'éloigner.
:::

:::carte ref=K31 kp=PORT-201.C5:incertitude lire=def-erreur-type figure=intervalle titre="Deux pas de chaque côté"
L'**erreur type** (*standard error*) dit de combien une estimation change, en gros, d'un lot de mois à l'autre. Règle d'usage : le vrai bêta est plausible jusqu'à **deux** erreurs types de chaque côté. Cette fourchette le contient environ dix-neuf fois sur vingt, si les mois se ressemblent.
--- apres ---
Ne donne plus un bêta sans sa fourchette. Celle d'un alpha est bien plus large. Dans le fichier, son erreur type vaut $0{,}64$ point par mois, six fois le vrai alpha : le tableur pouvait le doubler sans rougir.
:::

:::recap refs=P5,P6,K21 kp=PORT-201.C5:incertitude titre="Sans regarder"
:::

## Comme en entretien {#S6}

:::carte ref=K32 kp=PORT-201.C5:beta titre="À toi : la nerveuse et la suiveuse"
« Deux actions. Laquelle doit rapporter le plus ? » Le recruteur donne quatre nombres et attend. Beaucoup répondent en trois secondes, et se trompent.
:::

:::carte ref=K33 kp=PORT-201.C5:requis titre="À toi : le portefeuille d'un client"
Tu retrouves deux vieilles connaissances, et un peu d'argent à l'abri. On te demande un seul nombre pour tout le portefeuille.
:::

:::carte ref=K34 kp=PORT-201.C5:incertitude titre="À toi : combien d'années pour y croire ?"
« Notre gérant fait un point et demi d'alpha par an depuis cinq ans. Vous investissez ? » La bonne réponse commence par une division.
:::

:::carte ref=K35 kp=PORT-201.C5:regression titre="À toi : l'alpha venu de nulle part"
Une plaquette vante un alpha. Tu découvres que la droite a été tracée sur des rendements bruts. De combien l'alpha est-il faux, et dans quel sens ?
:::

:::carte ref=K36 kp=PORT-201.C5:preuve titre="À toi : l'un se moyenne, l'autre pas"
Dernière question, sans piège de calcul. On vérifie que tu sais **pourquoi**, pas seulement combien.
:::

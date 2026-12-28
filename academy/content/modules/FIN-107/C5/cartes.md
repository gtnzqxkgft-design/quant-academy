## Deux prêts sur cent {#S1}

:::mission ref=K01 kp=FIN-107.C5:taux retour=S6 titre="« Alignez-vous, et je signe ce soir »"
Trois dixièmes de point. Vu d'ici, ce n'est rien, et ton directeur commercial attend dans le couloir. Réponds au jugé et indique ta confiance.
--- apres ---
Un taux est une addition : l'argent emprunté, la gestion, les actionnaires, le risque. Trois dixièmes de point avaient l'air de rien ; c'était plus de la moitié du prix du risque.
:::

:::predire ref=K02 kp=FIN-107.C5:perte-attendue confiance=oui titre="Avant midi"
Avant Verrelune, une ville. Ta banque y a prêté à cent commerces : boulangers, libraires, restaurants. Ce matin, deux noms passent en rouge.
--- apres ---
Un **défaut** : le client cesse de rembourser comme promis. On dit ici que son prêt **tombe**. Tombé ne veut pas dire perdu : entre les deux, il y a un four, une machine à café, un bail à revendre.
:::

:::carte ref=K03 kp=FIN-107.C5:perte-attendue lire=def-perte-attendue figure=cent-boutiques titre="Deux tris, l'un après l'autre"
Premier tri : quels prêts tombent ? Second tri, **sur ceux-là seulement** : quelle part ne revient pas ? La **perte attendue** (*expected loss*) multiplie les deux, puis le montant prêté. C'est ce que les défauts coûtent par an, **en moyenne**.
:::

:::exemple ref=K04 kp=FIN-107.C5:perte-attendue pourquoi_apres=2 titre="La ville entière : 5 M€"
Exemple fictif. Cent commerces, $50$ k€ chacun : $5$ M€ prêtés. Dans l'année, $2$ % font défaut, et la banque perd $40$ % de ce que ceux-là lui devaient.
--- etape but="Le montant qui tombe" ---
$5\,000\,000 \times 2$ % $= 100\,000$ €. En moyenne, deux euros prêtés sur cent.
--- etape but="Ce qui n'en revient pas" ---
$100\,000 \times 40$ % $= 40\,000$ €. Les autres $60\,000$ reviennent par la vente du matériel.
--- etape but="Le rapporter à tout ce qui est prêté" ---
$40\,000 / 5\,000\,000 = 0{,}80$ % par an. C'est ce nombre-là qui entrera dans un taux.
:::

:::estompe ref=K05 kp=FIN-107.C5:perte-attendue montrer=1 parties=b,c titre="Trois cavistes"
Autre rue, autres nombres. Le premier tri est fait ; il te reste le second.
--- etape but="Le montant qui tombe, en moyenne" ---
$300 \times 4$ % $= 12$ k€.
--- etape but="Ce qui n'en revient pas" ---
$12 \times 25$ % $= 3$ k€.
--- etape but="En % du prêt" ---
$3 / 300 = 1{,}0$ %.
:::

:::piege ref=K06 kp=FIN-107.C5:perte-attendue confiance=oui titre="Le logiciel attend ta validation"
Le stagiaire a multiplié trois nombres, comme prévu. Aucune faute de calcul. Relis quand même la fiche, mot par mot.
--- apres ---
« On récupère beaucoup » et « on perd peu » décrivent le même fait, vu des deux bouts. Avant de multiplier, demande-toi lequel des deux est écrit sur la fiche.
:::

## Trois nombres multipliés {#S2}

:::predire ref=K07 kp=FIN-107.C5:part-perdue confiance=oui titre="Le four et les étagères"
Deux commerces, le même montant demandé. L'un ferme souvent. L'autre tient bon, mais ne laisse presque rien derrière lui.
--- apres ---
Fréquent et léger, contre rare et lourd. Aucun des deux pourcentages ne classe les prêts à lui seul : c'est leur **produit** qui décide.
:::

:::carte ref=K08 kp=FIN-107.C5:part-perdue lire=def-part-perdue titre="Tombe-t-il ? Et s'il tombe ?"
**Probabilité de défaut** (*probability of default*, PD) : sur cent clients comme lui, combien font défaut dans l'année. **Part perdue** (*loss given default*, LGD) : après un défaut, ce qui manque, divisé par ce qu'il devait. La part récupérée du chapitre sur les rangs en est le complément à $100$ %.
:::

:::carte ref=K09 kp=FIN-107.C5:part-perdue titre="Du moins cher au plus cher"
Quatre devantures de la même rue. La fréquence des défauts te souffle un ordre, la part perdue en souffle un autre. À toi de trancher, de tête.
--- apres ---
Le restaurant fait défaut deux fois plus souvent que le bar à jus, et coûte moins cher : son matériel se revend. Voilà pourquoi un analyste crédit demande à visiter la cuisine.
:::

:::pont ref=K10 kp=FIN-107.C5:part-perdue domaine=ia titre="D'où sort ce 2 % ?"
Depuis le début, on te donne des probabilités toutes faites. Quelqu'un les a trouvées quelque part : aux archives.
--- apres ---
Cette division est déjà un modèle. Un programme peut faire mieux avec l'âge du commerce, son secteur, ses retards : il apprend sur d'anciens prêts à noter les nouveaux. Il en garde aussi les trous : une crise absente des archives, il ne la voit pas venir.
:::

:::carte ref=K11 kp=FIN-107.C5:perte-attendue titre="À toi : trois nombres, un montant"
Le directeur passe la tête par la porte : « Cette rue-là, elle nous coûte combien par an ? » Avant de calculer, lance un ordre de grandeur à voix haute : plutôt cent euros, mille, dix mille, cent mille ?
:::

:::recap refs=K06,K08 kp=FIN-107.C5:part-perdue titre="Ce qui revient, ce qui manque"
:::

## Une moyenne qui n'arrive jamais {#S3}

:::predire ref=K12 kp=FIN-107.C5:moyenne confiance=oui titre="Un seul client"
Oublie les cent boutiques. Une seule chaîne de boulangeries reçoit les $5$ M€. Mêmes pourcentages, même montant, donc même perte attendue. Cherche l'année où cette somme sortira de la caisse.
--- apres ---
Cette année-là n'existe pas. Le calcul est juste, et aucune année ne lui ressemble. Une moyenne parle d'un grand nombre de prêts ou d'années, pas de ce client-là l'an prochain.
:::

:::manipuler modele=frequence famille=pari ref=K13 kp=FIN-107.C5:moyenne titre="Cent prêts sans un accroc" valeurs=1,-40 probas=0.98,0.02 graine=2 n=0 n_min=0 n_max=2000 n_pas=50 unite_x=k€ masquer=esperance experience="des prêts identiques"
Lance $100$ prêts : que crois-tu gagner sur chacun ? Va à $2\,000$, puis calcule le gain moyen que vise la courbe (à l'écran, « espérance »).
--- apres ---
Après cent prêts, aucun défaut : le métier semblait rapporter $1$ k€ par prêt. Le risque était déjà là, il n'était pas encore passé. Après quelques belles années, il devient tentant de trop prêter.
:::

:::carte ref=K14 kp=FIN-107.C5:moyenne lire=def-moyenne figure=dix-annees titre="La ligne pointillée et les vraies années"
La perte attendue est la hauteur **moyenne** des bâtons. Les vraies années tombent souvent au-dessus ou au-dessous. Une moyenne se prévoit, donc elle peut se faire payer d'avance. Mais ce qui dépasse, une mauvaise année ? Quelqu'un devra l'encaisser. Garde la question.
--- apres ---
Ce dépassement a un nom : la **perte inattendue** (*unexpected loss*). Personne ne peut dire en quelle année il arrivera, seulement qu'il faut de quoi y survivre.
:::

:::piege ref=K15 kp=FIN-107.C5:moyenne confiance=oui titre="Trois ans sans un nuage"
Dix librairies, aucun retard, et un directeur commercial qui a préparé un graphique : une ligne plate, à zéro.
--- apres ---
Peu de prêts et peu d'années ne disent presque rien d'un risque rare. Il se mesure sur des milliers de dossiers, y compris ceux des mauvaises années.
:::

:::recap refs=K11,K14 kp=FIN-107.C5:moyenne titre="L'année moyenne, puis l'année noire"
:::

## De quoi est fait un taux {#S4}

:::pont ref=K16 kp=FIN-107.C5:taux domaine=pro titre="Qui paie le pain jeté ?"
Un boulanger sait que des baguettes finiront à la poubelle. Il ne sait pas lesquelles. Il fixe pourtant son prix à l'aube.
--- apres ---
Les baguettes vendues paient les invendues. Un prêt, c'est pareil : ceux qui remboursent paient, dans leur taux, la perte laissée par les autres. Voilà un premier morceau de ce taux. Il y en a d'autres.
:::

:::predire ref=K17 kp=FIN-107.C5:taux confiance=oui titre="Le risque est payé. Et toi ?"
La ville encore : $5$ M€ prêtés. Le stagiaire propose un taux : ce que coûte l'argent, plus la perte attendue. Fais les comptes de la banque un soir de 31 décembre.
--- apres ---
Pas un euro pour l'agence, ni pour ton salaire. Et si trois boutiques tombent au lieu de deux, la banque perd. Il manque deux morceaux à ce taux.
:::

:::classer ref=K18 kp=FIN-107.C5:taux titre="Qui reçoit quoi ?"
Un taux se construit comme un immeuble : quatre dépenses, une par **étage**. Personne ne t'a donné le plan. Devine quand même qui habite où.
--- apres ---
Les trois premières se voient dans une année ordinaire. La quatrième se paie tous les ans, pour une année qui n'arrivera peut-être pas.
:::

:::carte ref=K19 kp=FIN-107.C5:taux lire=def-etages figure=quatre-etages titre="Le dernier étage : ceux qui perdent en premier"
Une année, dix boutiques tombent au lieu de deux. Les déposants, eux, veulent retrouver tout leur argent : ce sont les **actionnaires** qui encaissent. Leur argent finance une petite part de chaque prêt, et il disparaît en premier. Pour ce risque, ils veulent un supplément.
:::

:::exemple ref=K20 kp=FIN-107.C5:taux pourquoi_apres=3 titre="Le taux de la librairie"
Exemple fictif, en % du prêt et par an. La librairie : $1$ % de défaut, $60$ % de part perdue. Simplification : la part perdue compte aussi les intérêts non versés.
--- etape but="Ce que l'on paie même si tout va bien" ---
Argent emprunté $2{,}9$, gestion $0{,}5$ : $3{,}4$ %.
--- etape but="Ce que coûtent les défauts, en moyenne" ---
$1$ % $\times\ 60$ % $= 0{,}6$ %.
--- etape but="Ce qu'exigent ceux qui encaissent le reste" ---
Ils apportent $6$ % du prêt et veulent $10$ % de plus que les prêteurs de la banque : $6$ % $\times\ 10$ % $= 0{,}6$ %.
--- etape but="Empiler" ---
$3{,}4 + 0{,}6 + 0{,}6 = 4{,}6$ %.
:::

:::estompe ref=K21 kp=FIN-107.C5:taux montrer=1 parties=b,c titre="Le restaurant de la place"
La perte attendue est faite. À toi d'empiler, puis de répondre au client.
--- etape but="Perte attendue" ---
$3$ % $\times\ 40$ % $= 1{,}2$ %.
--- etape but="Le taux qui couvre juste les coûts" ---
$2{,}9 + 0{,}7 + 0{,}6 + 1{,}2 = 5{,}4$ %.
--- etape but="S'aligner à 5,0 % ?" ---
Il manque $0{,}4$ % de $250$ k€ : $1$ k€ la première année.
:::

:::piege ref=K22 kp=FIN-107.C5:taux confiance=oui titre="Trop cher, le client s'en va"
Même addition que toi, à un étage près. Le client a lu le taux, s'est levé, et a traversé la rue.
--- apres ---
Compter le risque trop fort coûte aussi : tu perds de bons clients, sans voir pourquoi. Ce qui entre dans le taux, c'est la **perte attendue**, pas la probabilité de défaut.
:::

:::manipuler modele=fonction famille=affine ref=K23 kp=FIN-107.C5:taux titre="Jusqu'où accepter de perdre ?" m=0.025 p=3.8 niveau=5.3 x=0 x_min=0 x_max=100 x_pas=5 nom_x="part perdue" nom_y="taux à demander" unite_x=% unite_y=% sans=racines,formule masquer=antecedent
La ligne pointillée, marquée « niveau », est le taux du marché : au-dessus, le client part. Augmente la part perdue et regarde le taux que tu devrais demander.
--- apres ---
Au-delà, ton risque n'est plus payé en entier. Pour garder ce client sans monter le taux, tu peux demander une garantie : elle ramène la part perdue vers la gauche.
:::

:::travail duree=15 titre="Dire non à une libraire"
La libraire veut $4{,}2$ % au lieu de $4{,}6$ %, pour $100$ k€ (exemple fictif). Enregistre l'appel : tu refuses, et elle comprend pourquoi. Elle ne connaît aucun mot de ton métier.
--- grille ---
- L'enregistrement dure moins de 90 secondes.
- Les quatre étages y sont, sans les mots « perte attendue » ni aucun sigle.
- L'écart est dit en euros : $400$ € par an sur $100$ k€.
- Une phrase propose autre chose que baisser le taux, par exemple une garantie.
- Aucune phrase ne laisse croire qu'on la soupçonne, elle, de ne pas payer.
--- apres ---
Réécoute le moment où tu parles du risque. « En moyenne, sur cent commerces comme le vôtre » passe mieux que « votre risque ». Et c'est plus exact.
:::

:::recap refs=K24,K19 kp=FIN-107.C5:taux titre="Quatre étages, sans le plan"
:::

## Quand le taux fabrique le défaut {#S5}

:::predire ref=K25 kp=FIN-107.C5:trop-risque confiance=oui titre="« À ce prix, le risque est payé »"
Un restaurant de plage, un client sur cinq qui tombe dans l'année. Le stagiaire a retenu la leçon : il empile les étages, sans erreur de calcul.
--- apres ---
Il a calculé un taux avec une probabilité de défaut, puis ce taux a changé cette probabilité. Voyons comment, avec les comptes du restaurant.
:::

:::estompe ref=K26 kp=FIN-107.C5:trop-risque montrer=1 parties=b,c titre="Le même restaurant, deux taux"
Rappel du premier chapitre : **le dû**, ce sont les intérêts plus le capital à rendre dans l'année. On le compare à **l'argent disponible**.
--- etape but="Le dû, à 5 %" ---
$200 \times 5$ % $= 10$ d'intérêts, plus $20$ de capital : $30$ k€. Il en a $40$.
--- etape but="Le dû, à 15,8 %" ---
$31{,}6 + 20 = 51{,}6$ k€.
--- etape but="Ce qui manque" ---
$51{,}6 - 40 = 11{,}6$ k€.
:::

:::carte ref=K27 kp=FIN-107.C5:trop-risque titre="Le cercle"
La banque voulait se protéger d'un mauvais payeur. Elle l'a peut-être fabriqué. Retrouve par quel chemin.
--- apres ---
Et si la banque répond en montant encore le taux, tout recommence. À partir d'un certain risque, aucun taux ne suffit : il faut changer le prêt (une garantie, un montant plus petit, une durée plus longue), ou dire non.
:::

:::predire ref=K28 kp=FIN-107.C5:trop-risque confiance=oui titre="Qui reste dans la file ?"
Deuxième effet, plus discret. Au guichet, des clients solides et des clients fragiles. De ta chaise, impossible de les distinguer.
--- apres ---
Cela s'appelle l'**antisélection** (*adverse selection*) : un prix unique et trop haut fait fuir ceux que tu voulais garder.
:::

:::carte ref=K29 kp=FIN-107.C5:trop-risque lire=def-trop-risque figure=qui-reste titre="Les bons partent d'abord"
Le taux n'est pas une simple étiquette de prix. Plus haut, il **pèse** sur celui qui reste et il **choisit** qui reste. Dans les deux cas, la probabilité de défaut monte. Passé un certain point, un taux plus haut peut faire perdre davantage.
:::

:::recap refs=K22,K29 kp=FIN-107.C5:trop-risque titre="Le bon prix, et ceux qui le paient"
:::

## Comme en entretien {#S6}

:::carte ref=K30 kp=FIN-107.C5:taux titre="Ce qu'une marge avoue"
Le recruteur donne deux nombres et demande le troisième. Il veut surtout t'entendre dire ce que ta réponse signifie.
:::

:::carte ref=K31 kp=FIN-107.C5:perte-attendue titre="Deux pour cent, cinq années de suite"
La réponse rapide est presque bonne. Celle qu'on attend tient compte d'un détail : combien de clients reste-t-il au début de chaque année ?
:::

:::carte ref=K32 kp=FIN-107.C5:moyenne titre="Un géant, ou cent boutiques"
Deux portefeuilles, le même chiffre de perte attendue. On te demande lequel t'empêcherait de dormir.
:::

:::carte ref=K33 kp=FIN-107.C5:perte-attendue titre="Deux ans de plus"
Un client demande de rembourser plus lentement. Le dû de chaque année baisse, tout le monde sourit. Cherche ce qui monte.
:::

:::piege ref=K34 kp=FIN-107.C5:taux confiance=oui titre="Le kiosque se fâche"
« Vous me faites payer près de trois points de plus qu'au supermarché d'en face. Vous me prenez pour un mauvais payeur ? » Fais deux divisions avant de répondre.
:::
